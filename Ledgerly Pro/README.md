# Ledgerly Pro — update files

The Ledgerly Pro apps (phone/tablet and Windows PC) read their updates from this folder:

- `latest.json` — the newest phone and PC versions, their files, sizes and SHA-256 checksums
- `Ledgerly-1.0.N.apk` — the newest phone/tablet app (open it on the phone to install)
- `Ledgerly-1.0.X-to-1.0.N.delta` — small patches, so the app only downloads what changed
- `Ledgerly-PC-1.0.N.msi` — the newest Windows installer
- `CHANGELOG.md` — what's new in every version

Only the newest version is kept here; every new Ledgerly Pro release replaces these files.
