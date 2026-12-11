#!/usr/bin/env python3
"""
Relay Vault Pro - home relay for a NAS (Synology, QNAP, Unraid, TrueNAS or any always-on Linux box).

Two jobs:
 1. Wake relay (port 47820): the phone asks it to wake the PC; it sends the Wake-on-LAN "magic packet"
    on the home network, where the PC's network card is listening.
 2. Connection relay (port 47830): lets the phone reach the PC from anywhere (4G/5G, any Wi-Fi) without
    other apps. The PC keeps a connection open to the relay; when the phone connects, the relay joins the
    two. Everything stays encrypted end-to-end between phone and PC - the relay only passes bytes along
    and cannot read them. Only port 47830 (TCP) has to be forwarded in the router to this NAS.

Uses only Python's standard library. Settings come from environment variables:
  RV_TOKEN        relay key the phone and PC must send (required; copy it from the phone app)
  RV_PORT         wake relay port (default 47820, home network / Tailscale only)
  RV_RELAY_PORT   connection relay port (default 47830, forward this one in the router)
"""
import asyncio, hashlib, hmac, json, os, re, socket, sys, ipaddress, secrets, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TOKEN = (os.environ.get("RV_TOKEN") or os.environ.get("PV_TOKEN", "")).strip()   # PV_* = names before the rename
SIGNED_ONLY = os.environ.get("RV_SIGNED_ONLY", "") == "1"   # refuse the old plain-key requests
SEEN, SEEN_LOCK = {}, threading.Lock()
PORT = int(os.environ.get("RV_PORT") or os.environ.get("PV_PORT", "47820"))
RELAY_PORT = int(os.environ.get("RV_RELAY_PORT") or os.environ.get("PV_RELAY_PORT", "47830"))
MAC_RE = re.compile(r"^([0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}$")


def broadcasts():
    """Broadcast addresses of this machine's networks, plus the global one."""
    out = {"255.255.255.255"}
    try:
        import fcntl, struct, array
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        names = os.listdir("/sys/class/net")
        for n in names:
            if n == "lo" or n.startswith(("tailscale", "docker", "veth")):
                continue
            try:
                ip = socket.inet_ntoa(fcntl.ioctl(s.fileno(), 0x8915, struct.pack("256s", n[:15].encode()))[20:24])
                mask = socket.inet_ntoa(fcntl.ioctl(s.fileno(), 0x891B, struct.pack("256s", n[:15].encode()))[20:24])
                net = ipaddress.IPv4Network(f"{ip}/{mask}", strict=False)
                out.add(str(net.broadcast_address))
            except OSError:
                pass
    except Exception:
        pass
    return out


def wake(mac, extra=None):
    raw = bytes.fromhex(mac.replace(":", "").replace("-", ""))
    packet = b"\xff" * 6 + raw * 16
    targets = broadcasts()
    if extra:
        targets.add(extra)
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    for addr in targets:
        for port in (9, 7):
            try:
                for _ in range(3):
                    s.sendto(packet, (addr, port))
            except OSError:
                pass
    return sorted(targets)


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _authorized(self, body=b""):
        """Signed requests: HMAC-SHA256 of method, path, time and body with the relay key, at most 2 minutes old,
        each used once (so a recorded request can't be replayed). Phone apps from before signing send the plain key;
        that still works unless RV_SIGNED_ONLY=1."""
        ts, sig = self.headers.get("X-RV-Time", ""), self.headers.get("X-RV-Sig", "")
        if ts and sig:
            try:
                t = int(ts)
            except ValueError:
                return False
            if abs(time.time() - t) > 120:
                return False
            msg = f"{self.command}\n{self.path}\n{ts}\n".encode() + body
            good = hmac.new(TOKEN.encode(), msg, hashlib.sha256).hexdigest()
            if not hmac.compare_digest(good, sig):
                return False
            with SEEN_LOCK:
                now = time.time()
                for k in [k for k, v in SEEN.items() if now - v > 300]:
                    del SEEN[k]
                if sig in SEEN:
                    return False
                SEEN[sig] = now
            return True
        if SIGNED_ONLY:
            return False
        return hmac.compare_digest(self.headers.get("X-PV-Token", "").encode(), TOKEN.encode())

    def do_GET(self):
        if self.path.startswith("/ping"):
            ok = self._authorized()
            self._send(200 if ok else 401, {"ok": ok, "relay": "Relay Vault Pro wake relay"})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        if not self.path.startswith("/wake"):
            return self._send(404, {"error": "not found"})
        raw = self.rfile.read(min(int(self.headers.get("Content-Length", "0") or 0), 65536))
        if not self._authorized(raw):
            return self._send(401, {"error": "wrong relay key"})
        try:
            data = json.loads(raw or b"{}")
        except ValueError:
            return self._send(400, {"error": "bad request"})
        macs = [m for m in data.get("macs", []) if isinstance(m, str) and MAC_RE.match(m)]
        if not macs:
            return self._send(400, {"error": "no network card address"})
        extra = data.get("broadcast")
        sent = []
        for m in macs:
            sent = wake(m, extra if isinstance(extra, str) else None)
        self._send(200, {"ok": True, "sent_to": sent, "macs": macs})

    def log_message(self, fmt, *args):
        sys.stderr.write("wake relay: " + (fmt % args) + "\n")


# ---------------------------------------------------------------------------------------------
# Connection relay
#   PC control link :  "PVP-PC <pc-id> <key>\n"            -> relay answers "OK\n", then sends "OPEN <conn>\n" per phone
#   PC data link    :  "PVP-DATA <pc-id> <conn> <key>\n"   -> joined with the waiting phone
#   phone           :  "PVP-PHONE <pc-id> <key>\n"          -> relay answers "OK\n" once the PC has joined, then raw bytes
# ---------------------------------------------------------------------------------------------
pcs = {}        # pc id -> control writer
waiting = {}    # conn id -> (phone reader, phone writer, future)


def key_ok(k):
    return hmac.compare_digest(k.encode(), TOKEN.encode())


async def pipe(r, w):
    try:
        while True:
            data = await r.read(256 * 1024)
            if not data:
                break
            w.write(data)
            await w.drain()
    except Exception:
        pass
    finally:
        try:
            w.close()
        except Exception:
            pass


async def handle(reader, writer):
    try:
        line = (await asyncio.wait_for(reader.readline(), 15)).decode(errors="replace").strip().split()
    except Exception:
        writer.close(); return
    if len(line) < 3:
        writer.close(); return
    kind = line[0]
    if kind == "PVP-PC" and key_ok(line[2]):
        pc = line[1]
        old = pcs.get(pc)
        pcs[pc] = writer
        if old is not None and old is not writer:
            try: old.close()
            except Exception: pass
        writer.write(b"OK\n"); await writer.drain()
        try:
            while True:
                l = await reader.readline()          # PING lines keep the link alive
                if not l:
                    break
        finally:
            if pcs.get(pc) is writer:
                del pcs[pc]
        return
    if kind == "PVP-PHONE" and key_ok(line[2]):
        pc = line[1]
        ctl = pcs.get(pc)
        if ctl is None:
            writer.write(b"NOPC\n"); await writer.drain(); writer.close(); return
        conn = secrets.token_hex(8)
        fut = asyncio.get_running_loop().create_future()
        waiting[conn] = fut
        try:
            ctl.write(f"OPEN {conn}\n".encode()); await ctl.drain()
            pr, pw = await asyncio.wait_for(fut, 15)
        except Exception:
            waiting.pop(conn, None)
            writer.write(b"NOPC\n"); await writer.drain(); writer.close(); return
        writer.write(b"OK\n"); await writer.drain()
        await asyncio.gather(pipe(reader, pw), pipe(pr, writer))
        return
    if kind == "PVP-DATA" and len(line) >= 4 and key_ok(line[3]):
        fut = waiting.pop(line[2], None)
        if fut is None or fut.done():
            writer.close(); return
        fut.set_result((reader, writer))
        return          # the phone side runs the two pipes
    writer.close()


def run_connection_relay():
    async def main():
        srv = await asyncio.start_server(handle, "0.0.0.0", RELAY_PORT)
        print(f"Relay Vault Pro connection relay listening on port {RELAY_PORT}", flush=True)
        async with srv:
            await srv.serve_forever()
    asyncio.run(main())


if __name__ == "__main__":
    if len(TOKEN) < 12:
        sys.exit("Set RV_TOKEN to a secret of at least 12 characters (the same key you enter in the phone app).")
    threading.Thread(target=run_connection_relay, daemon=True).start()
    print(f"Relay Vault Pro wake relay listening on port {PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
