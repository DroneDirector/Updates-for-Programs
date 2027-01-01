# Relay Vault Pro – changelog

## 1.0.161 (2027-01-01)
- **Back returns to where you came from**, everywhere in the app. Go from Tools to Performance, and Back takes you to Tools again, with the same tool open and the list at the same spot. It leaves the PC only when there is nowhere left to go back to.
- The arrow at the top and the phone's own Back now always do the same thing.
- **Home button**: next to the Back arrow on every screen, it goes straight to the start screen. On the remote screen it's in the toolbar, and it asks first if you're recording.
- **Folders**: in File Explorer, Files and Storage, Back returns to the folder you came from. The Up button still goes one folder up.
- Opening the remote screen with your voice no longer loses your place in the app.

## 1.0.160 (2027-01-01)
- **Hidden devices in Settings**: if you hid this phone or tablet from the first screen, it's listed there and **Show again** brings it back. Nothing is unpaired when you hide it, and the button at the bottom of the first screen is now called **Show this phone again**.
- **Hide any tool**, Claude and Codex included. You bring it back in **Choose tools**, and it keeps its lock, favourite star and place.
- **The same menu on every gear**: Add to favourites, Move, Add to home screen, Hide and Add lock, plus the tool's own shortcuts.
- **Hold a tool to move it**: drag it where you want it, or choose **Move** in its gear. Holding no longer locks a tool; locks are added and removed in the gear only. **Back to the usual order** is in Choose tools.
- **Add to home screen**: open a tool straight from your phone's home screen. If the tool is locked, it still asks for your PIN, pattern or fingerprint.
- **Undo**: after hiding a tool or a device you can take it back right away.
- **Choose your alerts**: Settings → Notifications → PC alerts has a drop-down with a switch for each kind: processor too hot, graphics card too hot, disk nearly full, disk problem, a program crashed, and other alerts.
- Alerts no longer repeat because a number changed: "CPU is hot: 91 °C" and "92 °C" count as the same alert for 30 minutes.
- **Settings backup** now restarts the app fully after a restore, so restored settings, tool order, locks and favourites show right away.
- Remote screen: several causes that could leave smooth video black are fixed, and a video problem on the device is now written to the app's log.

## 1.0.159 (2027-01-01)
- **Feature level starts at Normal** until you choose one yourself. The app remembers your choice, and if you already picked a level you keep it.
- **Silent means silent**: when the phone is on silent or vibrate, the app makes no sound, even if Interface sounds are on. That covers taps, switches, spoken answers, and videos and music opened from the PC. The one exception is the PC's sound on the remote screen, while the Sound (speaker) button is on.
- The taglines under Basic and Normal have capital letters on every word, like High.
- **Lock any tool yourself**: hold a tool in Tools, or tap its new gear and choose **Add lock**. The app asks if you're sure, and from then on the tool needs your PIN, pattern or fingerprint each time you open it. Hold it again, or use **Remove lock**, to take the lock off.
- **A gear on every tool**: it opens shortcuts for that tool, such as Lock the PC, Play / pause, the matching Windows settings or a related tool. You can also add the tool to your favourites or hide it there.
- **Search on the Tools page**: type a word to find any tool, also hidden ones.
- **The phone's Back button goes back one step**: from a tool to Tools, and in File Explorer up one folder.
- **The app remembers where you were**: Tools stays at the same spot when you close a tool, and leaving the remote screen brings you back to the tool you had open.
- **Hide on the remote screen hides everything**, including the keys bar and the Left Click and Right Click buttons.
- **Leaving the remote screen during a recording asks first.** What you recorded up to then is saved.
- **Sharing with more than one PC**: the app asks which PC the files or link should go to.
- **Clearer messages when something goes wrong**, in plain words. A failed action no longer shows "Done".
- **The Vibration switch now works everywhere**, including the panic button and Mouse & keyboard.

## 1.0.158 (2027-01-01)
- **Hide scroll button on the remote screen**: the Scroll button in the toolbar is now called **Hide scroll**. It hides both scroll wheels, the one on the right edge and the one at the bottom. Tap it again (**Show scroll**) to bring them back. The app remembers your choice.
- The button is there in every control mode. It replaces the old one-finger scroll mode; scrolling with two fingers works as before.

## 1.0.157 (2027-01-01)
- **Director mode when you record the remote screen**: all of the app's buttons, bars and scroll wheels hide, and only a small control stays in the top right corner with **Pause**, **Continue** and **Stop**. Pauses are left out of the video. Stop saves the recording and brings everything back. The control is never in the video.
- **Steady recording quality** (new, and the default): when you press record, the app tests your Wi-Fi for about a second and picks the highest quality it can carry without glitches, up to 150 Mbit/s. The other qualities and Custom are still there.
- **No skipped pictures while recording**: if the Wi-Fi is slow for a moment, the PC keeps the video in memory and sends it a little later. The picture you watch may lag for a moment, but the recording stays complete. The control tells you if the Wi-Fi is behind or if anything was lost.
- **Fewer blocky moments**: recordings use a better encoder setting with more room for fast scenes. The video is saved on the phone or tablet exactly as it arrives.
- A recording carries on by itself after a short connection loss, and it is stopped and saved in good time when the storage is almost full.
- **The scroll wheels hide with the toolbar**, also when you are not recording.
- Needs this version on both the PC and the phone/tablet. With an older PC app the recording control works, but not the Wi-Fi test and the steadier video.

## 1.0.156 (2027-01-01)
- **2nd monitor has a menu now**, with the same choices as Windows: PC screen only, Duplicate, Extend and Second screen only.
- **Duplicate in the tablet's shape**, also on an ultra-wide monitor:
  - **Window in front** or **Choose a window**: the window (a browser, File Explorer, a game in a window) is resized to the tablet's proportions and only that window is shown. Screenshots contain just that window. Turn the tablet and it is resized again.
  - **Whole screen in tablet shape**: gives the PC's monitor a resolution in the tablet's proportions, for full-screen games.
- **Second screen only**: the PC's own monitor turns off and everything moves to the tablet.
- Window sizes, resolution and monitors go back to how they were when you choose PC screen only, leave the remote screen, lose the connection or close the PC app. After a lost connection the app asks for your choice again.
- Needs this version on both the PC and the phone/tablet. With an older PC app only Extend is available.

## 1.0.155 (2026-12-31)
- **Touchpad shortcut on the home screen**: every PC that is online has a Touchpad button next to Tools. It opens Mouse & keyboard from the tools, so you can control the PC's mouse right away.
- **PC mouse widget** for the phone's home screen: buttons to move the pointer, click, double-click, right-click, middle-click and scroll, with three step sizes, plus a button that opens the full touchpad. Add it from Tools → Widgets or by holding the home screen. When App lock is on, the widget opens the app and asks for your lock first.

## 1.0.154 (2026-12-31)
- **Task manager on this phone/tablet, two new switches**:
  - **Show system processes**: turn it off and everything that belongs to Android itself disappears from the list and from "Biggest memory users".
  - **Only apps I can uninstall to free memory**: shows only apps that use a lot of memory and can go: the ones you installed yourself and a few preinstalled ones that are safe to remove. Biggest first. Your keyboard, home screen, phone, messages, browser, accessibility and device admin apps are left out. Turn it off for the whole list. Exact memory per app needs Phone access.
- **Uninstall from the task manager**: tap any app you installed yourself to uninstall it. With Phone access, a fixed list of preinstalled apps that nothing depends on (such as Facebook, Netflix or Samsung TV Plus) can be uninstalled too. Everything else that came with the device gets no Uninstall button.
- **Lock task manager** (Settings → Security, off by default): asks for your PIN, pattern or fingerprint every time you open the processes of a PC or of this phone/tablet.
- **Tools shortcut on the home screen**: every PC that is online has a Tools button that opens its tools directly. Protected tools still ask for your lock.
- The process list on this phone/tablet is no longer cut off at 400 processes.

## 1.0.153 (2026-12-31)
- No new features. This version only checks that updates from the home Synology work.

## 1.0.150 (2026-12-31)
- **Updates from your Synology**: at home, the app also checks the Synology (Gitea) for new versions, so a version built and published there is offered even before it reaches GitHub.
- Phone access: pairing now runs as a background job, so the app can no longer freeze while pairing.
- Error reports: "couldn't connect from away" is sent at most once an hour per PC (it flooded the reports while a PC was simply off).
- Remote screen: smooth video gets one more try before switching to pictures.
- Updates: when the installed version is newer than the newest published one, the app now says so instead of only showing the older published number.
- **Fixed alert spam**: the PC sent its alerts empty (no time, no text), so the phone showed the same blank "PC: alert" again and again. The PC now sends them properly, and the phone never shows an empty alert, shows each alert only once, doesn't repeat the same text within 30 minutes, shows at most 3 per check (the rest as one "N more alerts"), and replaces instead of stacking.
- Every notification has **Turn off …** (that kind) and **Pause all 8 h** buttons. Turning a kind or everything off in Settings → Notifications also removes the ones already showing.
- The notification switches now also cover the background alert check that ran before.
- **Phone access on tablets**: fixed "Turn on Wireless debugging first" after a successful pairing on devices that don't announce Wireless debugging to apps (seen on a Galaxy Tab A11+). Start now also tries the port used last time and searches the device's own ports for Wireless debugging. As a last resort the port can be typed in (Phone access → Port).
- **Back to top** button in the lower right corner of the process lists (PC and this phone/tablet), shown once you scroll down.
- **Notification control** (Settings → Notifications): one switch turns every notification from the app off; pause all for 1 hour, 8 hours or until 08:00; and a switch per kind: PC online/offline, PC alerts, finished work, notifications from the PC, new device paired, morning report and planned wake-ups.
- Each kind now has its own Android channel, so sound, vibration and pop-up can be set per kind ("Sound, vibration, pop-up…").
- Shortcuts to hide the always-on background notes (watching, walk-away lock) in Android's settings.
- Long notification texts can now be expanded.
- Alerts can be turned off on their own while other notifications keep coming ("All but alerts" button), and **Quiet** keeps notifications in the list without sound, vibration or pop-up.
- The PC / This phone switch now shows each full name as separate buttons; when they don't fit, the row slides sideways with fading edges and moving arrows. Long PC names in the title bar slide so the whole name can be read.
- **Remote screen zoom tool**: the + and − buttons are now one Zoom button. While it's on, pinch and drag to zoom and move freely — touches don't reach the PC. Turn it off and the zoom stays, so you can click in the zoomed view. A **Reset zoom** button in the middle at the bottom returns to the normal size.
- **This phone/tablet on the home screen**: always shown next to your PCs, also before any PC is added. Tap it to see its processes and memory without connecting to a PC. Hide it from its ⋮ menu; "Add this tablet" brings it back.
- **Pause process tracking** to save battery: the pause button next to the PC / This tablet switch, the device card's menu, or Settings → Task manager. Stops reading processes on both the PC and this device; turn it back on and it continues at once, no new pairing. Home screen checks slow down to once a minute while paused.
- **Phone access, built in** (Settings → Phone access, or the card in Processes → This tablet): gives Relay Vault Pro developer-level rights on your phone or tablet, without Shizuku or any other app. Start it:
  - **via Wireless debugging**: tap Pairing, type the code from Settings into the notification (you can stay in Settings), then Start. After a restart only Start is needed;
  - **from your PC**: with the phone on USB debugging or adb over Wi-Fi, "Start from my PC" lets the Relay Vault Pro app on the PC start it (needs Android's adb tool on the PC). "View command" shows the command to run yourself;
  - **with root**: Start, and optionally start on boot.
- With Phone access, **This tablet** in Processes shows every process with live CPU and real memory use, and End task works for any app.
- The Shizuku library is gone from the app.
- **Processes on this tablet or phone**: the Processes tab has a switch between your PC and this device. Opening the remote screen switches it back to the PC by itself.
  - Without Phone access: after allowing Usage access, the apps that are open, running in the background or used today, with time used. Stop ends background apps.
  - **Biggest memory users**: which apps take the memory, all their processes added up, with a bar for each.
  - **End background apps** in one tap, plus the device's memory, battery (with temperature) and storage at the top. Tap an app for its size (app, data, cache), Open, App info and End task.
- The Windows app is updated together with the phone app: it has the alert fix, "Start from my PC" for Phone access, and the walk-away changes.

## 1.0.141 (2026-12-25)
- Fixed: the PC's sound on the remote screen could stay silent:
  - after you switched the PC to other speakers, a headset or a TV (the sound now follows to the new output, also when a Bluetooth headset turns off);
  - with "Sign-in and lock screen from the phone" turned on (the sound is now always taken from your own Windows account, not from the sign-in helper);
  - when the PC was already capturing sound for a recording, so the phone's speaker didn't start.

## 1.0.140 (2026-12-23)
- **Walk-away lock** (on/off in Settings → Automations): your PC locks by itself when you walk away with your phone. The phone sends a small Bluetooth signal that changes every minute, and only your paired PCs recognise it. Choose how far (about 2, 5 or 10 m) and how long to wait (8 s to 1 min). Needs Bluetooth on the PC.
- **Wake when you get home** (on/off in Settings → Automations): when your phone joins the Wi-Fi where your PC is, the PC wakes up, so it's ready when you sit down. At most once per half hour, and only when arriving.
- **Voice commands**: tap the microphone on the Home screen and say "shut down the PC", "open Spotify", "volume 30", "how hot is it", "how's my PC", "lock", "wake" or "run routine Gaming". The answer is spoken back.
- **NFC tags**: write an action (wake, lock, sleep, screen off, restart, shut down, remote screen) on a cheap NFC sticker in Settings → Automations. Tapping your phone on it does that action.
- **App icon shortcuts**: long-press the Relay Vault Pro icon for Remote screen, Wake PC, Lock PC and Voice command, or drag them onto your home screen.
- **Watch app (Wear OS)**: wake, lock, sleep, screen off, status, temperature and media controls from your wrist. It talks to your PC through your phone. It's published as a separate file (RelayVaultWatch) in its own release.

## 1.0.139 (2026-12-23)
- **Update from the lock screen**: when a new version is ready, the PIN / pattern / fingerprint screen shows it with an Update now button, so you can update without unlocking first (with a percentage while it downloads).

## 1.0.138 (2026-12-23)
- Fixed: the app could crash on start (and Android suggested clearing the cache, which didn't help) when the same PC had ended up in the list twice. Doubles are now removed automatically, and widgets starting at the same moment can't create them anymore.

## 1.0.137 (2026-12-14)
- **3D viewer in the File Explorer**: tap an OBJ, FBX, 3DS, glTF/GLB, STL, DAE, PLY or 3MF file to see it in 3D, with its textures, materials and animations. Turn it with one finger, zoom with two, and use the buttons for reset, auto-rotate, wireframe, textures on/off, grid and a light background.
- When you open a 3D file you choose: **stream it from the PC** (opens right away), or **download it to this phone first** (the model and its textures are saved in Relay Vault Pro, with percentages) and then open that copy. Textures are found next to the model even when the model remembers a path from another PC.
- **3D models on this phone**: the new cube button in the File Explorer lists the downloaded models. Open them any time, also offline, or remove them.

## 1.0.136 (2026-12-14)
- Fixed: the app could close when you opened the remote screen, before the PC had sent its screen size.

## 1.0.135 (2026-12-14)
- Better crash reports: if the app closes unexpectedly, the reason is reported straight away, including crashes deep inside Android, so problems can be found and fixed faster.

## 1.0.134 (2026-12-13)
- **Win touch**: a third control mode where your fingers work like a real Windows touchscreen. Pinch-zoom inside apps, swipe photos and use Windows touch gestures (needs Windows 10 October 2018 update or newer).
- **Pen with pressure**: a stylus on the tablet works as a Windows pen with pressure, the eraser end and the barrel button. Palm rejection ignores your hand while you draw (Settings).
- **Zoom spots**: the new Spots button jumps to the left, middle or right third of a wide screen, the whole screen, or views you saved yourself.
- **Tablet as a second monitor**: the 2nd monitor button adds a virtual monitor to the PC and shows it full screen on the tablet. The first time, the PC installs Parsec's free virtual display driver. The monitor is removed again when you stop it or close the remote screen.
- **Guest access**: under Paired devices, create a one-time code that gives a friend 30 minutes to 1 day of access, view only or full control. Guests can only use the remote screen, and you can stop their access at any time.
- **Your phone's notifications on the PC**: they pop up in the corner of the PC screen. Turn it on in Settings → Language, notifications & safety, and choose which apps.
- **Danish and Faroese**: choose the language in Settings → Language, notifications & safety. Most of the app is translated; the rest stays in English for now.
- **Fingerprint for risky actions**: shut down, restart, sleep, sign out, ending tasks and the panic button can ask for your fingerprint or face first. One OK covers 30 seconds.
- **"Connected" sign on the PC**: while a phone has the remote screen open, a small bar at the top of the PC screen shows who is connected, with a Disconnect button. It never shows on the phone, and you can turn it off on the PC.
- **Gesture guide**: a short guide to the gestures, scroll wheels and pen the first time you open the remote screen. You can show it again from Settings.

## 1.0.133 (2026-12-13)
- **Sideways scroll wheel**: a new scroll wheel along the bottom of the remote screen scrolls left and right, just like the one on the right edge scrolls up and down. Drag it, or tap the arrows for one step. It works in any PC window, game or page that supports sideways scrolling, not only in browsers. You can turn it off in Settings.
- The Mouse & keyboard tool also has a sideways scroll strip under the trackpad.

## 1.0.132 (2026-12-11)
- **Stronger security**:
  - The keys that let this phone into your PCs are now encrypted with a key in Android's hardware-backed Keystore (the phone's secure chip where it has one). It can't be copied off the phone.
  - The PC's identity key is now protected by Windows' own data protection (DPAPI) instead of a password file. Your pairing stays the same.
  - The phone app is now obfuscated, which makes it much harder to take apart.
  - The phone app no longer allows unencrypted web connections at all.
  - Wake requests to your home relay are signed and can't be replayed, and the relay key is never sent over the network. Restart your home relay's container to get the new relay script; the app tells you if it's still the old one.

## 1.0.131 (2026-12-11)
- **License & agreement** moved in Settings to just above About.
- The agreement no longer has the money limit (amount paid / 100 euros) in “Limits on responsibility”.

## 1.0.130 (2026-12-11)
- **License & Agreement**: read it any time in Settings → License & agreement. It opens as a pop-up over a blurred background, with a contents list, a reading progress bar and a close button (top left).
- On first start (and once after this update) you tick “I agree to the License & Agreement” before choosing your feature level, or tap “I agree” at the end of the agreement. The PC installer shows it too.
- Basic is now described as “Simple but powerful”, and High as “Ultra Powerhouse”.
- The three feature level boxes are now exactly the same size side by side (tablets, and phones turned sideways); the chosen one shows with its colour and border.

## 1.0.126 (2026-12-11)
- **Choose tools in Basic and Normal** lists every other tool too, switched off, under “More tools you can add”: turn on the ones you want. High always has every tool, also new ones from updates. Changing the feature level puts the tools back to that level's own set (tools added by hand, hidden tools and favourites from outside it are cleared).
- Tool counts are now worked out from the real list everywhere (Choose tools, the Tools bar, the feature level cards and Settings), so tools added in later updates are counted by themselves. App tiles like Claude are counted separately (“+1 app”).

## 1.0.124 (2026-12-11)
- **Choose tools** shows how many tools are available in your level and how many are shown (e.g. 40 / 46), plus favourites and hidden counts.

## 1.0.123 (2026-12-11)
- **Feature level: Basic, Normal or High.** Chosen on first start (full screen, right after the splash), and any time later in Settings → Feature level (the app restarts). Processes, Performance graphs, the remote screen and Settings are the same in every level.
  - **Basic**: 16 tools, an easy remote screen (Keyboard, Screenshot, Sound, Privacy, zoom), a short PC menu, and the PC status + slider widgets.
  - **Normal**: 46 tools; the remote screen adds Record, Keys, Sources, Mic and Quality; the full PC menu and all widgets.
  - **High**: everything (all 64 tools, plus PNG, laser pointer and gamepad in the remote screen).
  - Favourites always stay visible, whatever the level.

## 1.0.122 (2026-12-11)
- **New start screen** on the phone and the PC: “RELAY VAULT PRO”, and the animation now shows the relay — the vault hub between a phone and a PC, data passing through it both ways, relay waves rippling out.
- Screenshots, recordings and downloads from the PC now go to the **Relay Vault** folder on the phone.

## 1.0.121 (2026-12-11)
- **Tools**: favourites now have their own section right under Choose tools, with a “Favourites” heading and a thin divider above and below; other apps and tools come after.

## 1.0.120 (2026-12-11)
- **Choose tools** sits right under the panic button; the Claude tile is now among the tools below it.

## 1.0.119 (2026-12-11)
- **Relay Vault Pro inside too**: the PC program is now RelayVaultPro.exe, with new names for its folders, start-with-Windows tasks, sign-in service, firewall rules and update files. Everything moves over by itself: settings, pairing, saved scans, macros and usage stay. Home relays set up before keep working.

## 1.0.118 (2026-12-11)
- **New name: Relay Vault Pro** (was Process Vault Pro) — on the phone, the PC, the installer, the Start menu and in updates. Your settings, paired phones and PCs stay as they are.

## 1.0.117 (2026-12-11)
- **Hardware sensors widget**: the most important readings (temperatures first, then fans, power, clocks) with a temperature graph. Also on the slider widget as an 11th shortcut.
- **Choose tools** (top of Tools): show or hide each tool, and star favourites. Favourites are always first, both in Tools and in the list.
- **Hardware sensors**: every temperature, clock, load, power reading, drive health and more, grouped per part. One tap adds fans, voltages and all motherboard sensors (installs the free LibreHardwareMonitor on the PC).

## 1.0.115 (2026-12-11)
- **Performance widgets**: every card from the Performance tab (CPU, Memory, GPU, Disk, Network, Disk speed, GPU memory, Committed memory, Processes, Temperatures) as its own home-screen widget, drawn exactly like in the app with its graph. Plus a **slider widget** with all of them: swipe through, or tap a shortcut underneath (all ten on one line). Add them from Tools → Widgets or from the home screen.
- **App usage**: how long each program was used today, this week or this month.
- **Printers**: print photos and files from the phone, see and cancel print jobs, choose the default printer.
- **Talk & dictate**: the PC says what you type, or types what you say into the phone.
- **Window manager**: every open window per monitor: bring to front, minimize, maximize, snap left/right, move to another monitor, close.
- **Backup**: copy chosen folders to another drive, by hand or every day, only new and changed files, with progress.
- **Focus mode**: block chosen websites on the PC for a set time; they open again by themselves.
- **Macros**: record mouse and keyboard on the PC and replay with one tap, with speed and repeat.
- **Find my PC**: where the PC is connected from (area, provider, Wi-Fi, IPs), on the map, and a loud ringing sound.
- **Driver updates**: newer drivers from Windows Update, installed from the phone; shows the graphics driver in use.
- **Device batteries**: battery levels of Bluetooth devices, controllers and the PC's own battery or UPS.

## 1.0.112 (2026-12-11)
- When the phone updates the PC (with “Update my PCs too” on), the PC's “Updated to …” pop-up now closes by itself once the update is really done, just like pressing OK.
- **Panic button**: the shield is animated (a gentle pulse and glow), and you can hide the button in Settings → Security.

## 1.0.110 (2026-12-11)
- **Privacy** in Remote screen now really turns the PC's monitors black (it did nothing before). You still see everything on the phone.
- **Panic button** has a cleaner, more compact look: shield icon, a short “Lock · Mute · Screen off” line and a LOCK badge.

## 1.0.108 (2026-12-10)
- **Google Play version**: every release now also comes as an App Bundle for Google Play. That version is updated by Google Play itself (a download bar, then “Restart to update”; important updates open Play's “Update now” screen). The phone app you install yourself keeps updating as before.

## 1.0.106 (2026-12-10)
- **Panic button** at the top of Tools: one tap locks the PC, mutes it and turns the screen off.
- **Routines**: several actions in one tap (lock, volume, open programs or pages, game mode, power plan, wait, sleep…), with ready-made examples. If the PC is off, a routine wakes it first and runs as soon as it's on.
- **Scheduled actions**: shut down, sleep, restart or run a routine at a set time, once or on chosen days. They run on the PC's own clock.
- **Mouse & keyboard**: a trackpad with left, middle and right buttons (hold to drag), a scroll strip, typing and shortcut keys, without opening the remote screen.
- **Update all programs**: finds newer versions of your programs (winget) and updates one or all, with progress.
- **Watchdog** (off until you turn it on): starts a chosen program again if it closes or crashes, and tells your phone.
- **PC notifications on the phone** (on/off switch, off by default).
- **Activity log**: what was done on the PC, by which device, and when.
- **Search the whole PC** right in File Explorer.
- **Duplicate finder** in Storage: finds identical files and lets you delete the extra copies.
- **Send to PC**: share photos, videos or files from any app to the PC's Downloads.
- **Quick Settings tiles**: Wake PC and Lock PC, next to Remote screen.
- **Home-screen widget**: CPU, memory and GPU use, a Lock button and refresh.
- **Game mode** now also pauses Windows Update while you play.


## 1.0.104 (2026-12-10)
- **Rename a PC** (⋮ on its card → Rename): changes only the name shown in the app on this phone; the PC keeps its Windows name, and the name you chose stays even when the PC reports its own.

## 1.0.103 (2026-12-10)
- **PIN pad comes alive:** every key dips and springs back, lights up, and sends rings out across the pad like a stone dropped in water; the PIN dots pop in with a glow.
- **Pattern lock in neon:** the line you draw glows like a neon tube (soft halo, coloured tube, white-hot core) and gently shimmers; the dots you've touched light up.
- **Tools keep the same size in every direction:** on a phone each tool is the size it has upright (two side by side), so turning the phone sideways shows more of them at once; the same on tablets.
- **Power button** (top right, next to the gear): closes the app completely (force close, background watching included). It asks "Close Process Vault Pro?" Yes / No, with "Never ask me again" — Settings → Ask before closing the app turns the question back on.

## 1.0.99 (2026-12-10)
- **Tools on phones:** two side by side only when the phone is upright; sideways it stays as before.
- **Settings → Security → Lock folders:** when on, your PIN, pattern or fingerprint is asked every time you open a folder on the PC (File Explorer, Storage). Off: folders open without asking.
- **Settings → Security → Ask before deleting files:** when on (default), deleting asks "Are you sure?" and then your security; off: only "Are you sure?". Windows' own files are always locked either way — they can only go through Force delete, which always asks for your security and "Are you absolutely sure?". Turning either setting off asks for your security first.

## 1.0.98 (2026-12-10)
- **Tools on phones:** always two tools side by side, so it's quicker to find what you want on a small screen (tablets keep fitting as many as there's room for).

## 1.0.97 (2026-12-10)
- **File Explorer → View, Sort and Group by**, like Windows Explorer: Extra large / Large / Medium / Small icons, Tiles, List or Details (a table with name, date changed, type and size); sort by name, date, type or size, either way round; group by date (Today, Yesterday, Earlier this week…), type, size (Tiny … Huge) or first letter. Your choice is remembered.

## 1.0.96 (2026-12-10)
- **File Explorer, full version:** a toolbar (This PC, Up, Refresh, Upload, New folder, Pin, Grid/List), a path bar you can tap to jump back, and a start page with pinned and recent folders.
  - **Upload** files from the phone into the open folder, and **download** one or many to the phone — with percentages.
  - **Long-press to select several:** Download, Copy, Cut, Duplicate, Zip, Delete (asks first); **Paste here** in any folder to copy or move them.
  - **Every item's ⋮ menu:** Open / View / Play, Download, Open on the PC, Rename, Duplicate, Copy, Cut, Zip or Unzip, Copy path, Properties (size with everything inside, dates, read-only), Pin, Delete.
  - Windows' own and protected folders stay protected: nothing is written into or moved out of them.

## 1.0.95 (2026-12-10)
- **File Explorer** (new tool): every drive and folder on the PC, grid or list, search and sort. Photos, videos and music show their pictures; tap for the pop-up (blurred background) to look, play, **download to the phone** or delete (asks first). Any other file: download to the phone, open it on the PC, or delete.
- **Full screen** button in the photo/video pop-up (Storage and File Explorer), and a button to leave full screen again.
- **Music & audio** (Storage → What kind of files): cover art, the same pop-up with a player, Download (to Music → Process Vault) and Delete with "Are you sure?".
- Storage's stats and "What kind of files" no longer vanish when the PC app restarts (e.g. after an update) while you're looking.
- **Video thumbnails load much faster** (small pictures made ahead of time and kept on the PC; the pop-up still shows full quality), and **video quality** can be chosen in the pop-up: the file's own resolution or track(s), or 1440p / 1080p / 720p / 480p… made by the PC's graphics card.
- **Storage no longer looks through a whole drive again and again:** the drive report is saved on the PC, so it's there straight away after a restart or update, and the PC then follows every change on the drive by itself (new, deleted, renamed files) and keeps the report current. It shows how many changes it has followed; "Look again (full pass)" still does a complete look when you want one. (Changes made while the PC app is closed aren't seen until then.)
- **Recycle Bin:** "Delete all … for good" empties it in one go (asks first); single items still have their own delete.

## 1.0.93 (2026-12-10)
- **Download in the photo/video pop-up:** next to Delete — copies it from the PC to this phone (Pictures or Movies → Process Vault, so it shows in the gallery), with a percentage.

## 1.0.92 (2026-12-10)
- **Recycle Bin in What kind of files:** shows whether it's empty or how much is in it; tap it to drop down its items and restore or delete them for good (one or several), right there.

## 1.0.91 (2026-12-10)
- **Photos and videos show real thumbnails** in Storage (What kind of files → Photos / Videos, and inside opened folders) — for practically every format: Windows' own pictures (JPEG, PNG, HEIC, RAW/DNG with codecs, MP4, MOV…), and the built-in video helper for the rest (MKV, AVI, WebM, BRAW…).
- **Tap one for a pop-up preview** — not full screen, the picture blurred behind it, X in the top right to close. Videos play right there (streamed from the PC). Delete from the pop-up asks "Are you sure?" first, just like deleting from the list.

## 1.0.90 (2026-12-10)
- **Force delete for protected items** (Storage and Biggest folders): tap the lock → Force delete → your PIN, pattern or fingerprint → "Are you absolutely sure you want to do this?" Yes / No. It goes to the Recycle Bin when Windows allows, and the real reason shows if Windows refuses. Never deletable at all: a whole drive, the Windows, Program Files and Users folders themselves, Windows' core folders (System32, WinSxS…), boot files and Process Vault Pro itself.

## 1.0.89 (2026-12-10)
- **Biggest folders:** tapping a folder (Users, for example) drops what's inside down right under it, with the same delete, security check and progress bars.
- **When a delete or uninstall fails, the real reason shows under the item**, in plain words: which program has the file open, read-only, owned by Windows (TrustedInstaller/SYSTEM), no permission, already gone, path too long, drive full or not ready, damaged on disk, or the uninstaller's own reason. It stays until you tap OK.

## 1.0.88 (2026-12-10)
- **What kind of files:** tapping a kind now drops its files down right under it, inside the chart's list (tap again to close), with the same delete and progress bar.

## 1.0.87 (2026-12-10)
- **Storage → Biggest folders:** tap any folder to open what's inside right below (go into subfolders, Up, Close). Deleting always asks "Are you sure?" and then your PIN, pattern or fingerprint. Windows' own files can't be deleted; only its throw-away parts (temp files, logs, crash dumps, old update downloads) can, after the same check.
- **Storage → What kind of files:** tap a kind (Photos, Videos, Archives, Temporary & logs…) to open its files right below, biggest first, each with delete and a progress bar. Only files that are safe to delete are listed — nothing that belongs to Windows, installed programs, or hidden/system files.

## 1.0.85 (2026-12-10)
- **Recycle Bin** (in Tools and at the top of Storage): everything in it with size, where it came from and when it was deleted. Restore or delete for good — one at a time, or tick several (or all). Deleting for good asks first: "Are you sure you want to delete these selected items? They cannot be recovered."
- **Deleting and uninstalling show a progress bar** under each item (an estimate from its size, since Windows doesn't report how far it is) in Storage, the drive report and Programs and Features. When it's done the item comes off the list by itself.

## 1.0.82 (2026-12-10)

## 1.0.81 (2026-12-10)
- **Sound output shows disconnected devices too** (a Bluetooth headset that's off, an unplugged headset), marked "Disconnected". Bluetooth ones get a **Connect** button, and any of them can be turned off and on.

## 1.0.79 (2026-12-10)
- **PC Bluetooth** is clearly the PC's own (never the phone's or tablet's). Turning it off now also works when Windows refuses the normal switch, by turning the PC's Bluetooth adapter off and back on.
- **Bluetooth:** turn each paired device off and on again (it stays paired), or Bluetooth for everything. Also right inside Sound output, for headsets and speakers.
- **Sound output:** turn any speaker, headset or microphone off (Windows stops using it) and turn it back on later — turned-off devices stay in the list.
- **Remote screen → Sound plays on the phone only:** while Sound is on, the PC's own speakers are muted; turn Sound off (or leave the remote screen) and the speakers come back exactly as they were. If the PC app ever closes unexpectedly, the speakers are turned back on the next time it starts.

## 1.0.75 (2026-12-10)
- **Updating a PC shows a progress bar** on the phone (Updates → Your PCs, and Tools → Update PC app): the PC looking up the update, downloading with percentage and MB, installing, starting again, and "✓ updated to …" when it's back.

## 1.0.73 (2026-12-10)
- **Sources → a window now goes full screen on the PC:** the program you pick is brought in front of everything and maximised; a full-screen game or video in front of it (e.g. Airport Dynasty Pro) is minimised. Works in picture mode too.

## 1.0.72 (2026-12-10)
- **Remote screen → Sources** (was "All"): pick all screens, one screen, or **one program's window** — it fills the phone, follows the window when it moves or is resized, and a minimised window is opened first.
- **Renders** (new tool): Blender, RealityScan, RealityCapture, DaVinci Resolve, Media Encoder, Premiere, After Effects, HandBrake, Lightroom, Unreal, Houdini, Cinema 4D and FFmpeg with live percentage, time left, how hard they work and a live picture of their window. "Tell me when it's done", and sleep or shut the PC down when it's done.
- **Health alerts** (new tool): too hot (your own CPU/GPU limits), disk nearly full, a disk Windows says is failing, crashes, and an optional morning report (on-time, crashes, temperature, free space, restart needed).
- **Wake the PC every day** at a set time (or Monday–Friday only): Tools → Timers.
- **Files:** sending shows percentage and MB, and goes into the folder you have open (never into Windows' own folders); downloading to the phone shows percentage too.
- **Windows Update:** pause for 1 or 5 weeks and turn back on; install shows its percentage.
- **Home-screen widget** shows CPU and GPU temperature.
- **Keys bar:** Blender keys (render, edit mode, move/rotate/scale, add, numpad views, play…).

## 1.0.70 (2026-12-10)
- **Updating shows its progress:** a percentage, MB downloaded of the total and the file name (e.g. ProcessVaultPro-1.0.69.apk), then each step: downloaded, installer opened, and which installer was sent to each PC and what the PC answered.
- "Update now" in the pop-up opens the Updates page so you can follow along.
- The Updates page no longer shows where updates come from.

## 1.0.68 (2026-12-10)
- **Update check on the Updates page:** shows where updates come from and, after each check, "✓ Update check works" with the time and the newest version online (or "✗ Update check failed").

## 1.0.67 (2026-12-10)
- **Updates come from the public Updates-for-Programs repo** (the source code stays private), so updating from inside the apps works again.

## 1.0.64 (2026-12-09)
- **When a program has no quiet uninstall, two ways on:** "Open its uninstaller" opens it on the PC and takes you to the remote screen to click through it; "Remove it anyway" (after "Are you sure?") closes the program and deletes its folder, its desktop/Start menu shortcuts and its entry in the programs list. Never offered for what Windows needs, drivers, or folders shared with other programs.
- **Uninstall tells you why:** when a program can't be removed quietly, the reason now shows under it in plain words (e.g. "the uninstaller kept waiting for someone to click it on the PC", "another install was running", "the list entry is a leftover", "its uninstaller file is missing"), with Try again.
- **Steam games uninstall quietly:** Steam's own uninstall always asks inside Steam, so the PC now removes the game's files and its Steam record itself (Steam is closed for a moment and started again).
- **Adobe apps (e.g. Lightroom Classic) uninstall quietly:** Adobe's uninstaller now runs in its no-questions mode. Programs that are still open are closed first.

## 1.0.61 (2026-12-09)
- **Startup apps: add any app.** Search every app on the PC (Spotify, Steam, Blender…) and tap Add — it starts with Windows from the next sign-in. Apps added this way have "Remove from startup" too.
- **Internet use: Block and Unblock.** Each program has a Block button; once it's blocked, the same spot shows "Blocked — no internet" and an **Unblock** button. Blocked programs that aren't running are listed at the top under Blocked, each with Unblock (also in Firewall).
- **System info → Disks** now shows the drive letters on each disk (C:, D: …) next to its name, size, type and health.
- **Drive report (Tools → Storage → tap a drive):** the PC looks through the whole drive and shows what fills it — a ring chart by kind (videos, photos, programs & games, 3D & projects, archives, documents…), the biggest folders as bars, and how much data comes from each year. Below it, one list of every program, game, big file and big folder on that drive: search it, show only programs, games, files or folders, and sort by size, name, date, developer or location. Uninstalling a program or game and deleting a file or folder both ask "Are you sure?" first (Yes / No); what Windows needs stays locked. "Browse folders" still lets you go through the drive folder by folder.
- **Windows can't be broken from Uninstall apps / Control panel:** parts Windows needs (.NET, Visual C++ runtimes, Edge and WebView2, DirectX, Windows SDK and App Runtime, anything inside Windows itself) and hardware drivers (graphics, chipset, audio, network, Bluetooth, Thunderbolt…) are listed with a lock and can't be uninstalled from the phone — the PC refuses too.
- **Storage: look inside every drive.** Tap a drive to see its folders and files, biggest first with size bars, and go deeper folder by folder. Delete always asks "Are you sure?" first (to the Recycle Bin). Windows, program and game folders are protected and point you to Control panel instead.
- **Control panel** (Tools): the PC's settings grouped like Windows' own — Programs, System and Security, Hardware and Sound, Network and Internet, Storage, Appearance.
- **Programs and Features / Uninstall apps:** every program and game shows its developer, size, install date, the drive it's on and its folder; filter by drive or sort by drive. Sizes Windows doesn't know are measured by the PC.

## 1.0.54 (2026-12-08)
- **Done alerts:** a message on your phone when the PC has finished — a Blender render, a RealityScan model, a DaVinci Resolve export, any program you pick (Processes → tap it → "Tell me when it's done"), the whole PC going quiet, or a download completing. Shows live progress where the program shows it (Blender frame/time left, RealityScan step and %, DaVinci %). Messages arrive within seconds while something is being watched.
- **Game mode** (Tools): one tap for the fastest power plan, no pop-up notifications and background programs closed (you choose which); tap again to put it all back.
- **Shared clipboard history:** the last 20 things copied on the PC or the phone, with "Copy here" and "Copy on PC" (Tools → Clipboard).
- **Intruder alert** (Settings → Security, off unless you turn it on): after 5 wrong PINs or patterns the front camera takes a photo and a camera warning appears on the lock screen. Photos stay on the phone.
- **Settings backup:** save all settings and paired PCs to one password-locked file and restore them on a new phone (Settings → Security).
- **Settings gear on every page** (not on the remote screen).
- **Steadier connections:** the remote screen reconnects within a second on the same route, keeps quiet Wi-Fi connections alive, and the away-from-home connection waits longer for the PC (and asks again) before giving up. Harmless "connection closed" noise is no longer reported as an error.

## 1.0.52 (2026-12-08)
- **Keep order** switch next to Group in Processes: the numbers (CPU, memory, GPU…) keep updating, but the programs stay in their places instead of jumping around; new programs join at the bottom. Switch it off and the list sorts live again.
- **Interface sounds work now:** they play through the media volume (so also with the ringer on silent), are ready from the first tap, and also sound on menu items, small buttons, the bottom menu and dialog buttons — not only switches and big buttons.

## 1.0.49 (2026-12-08)
- **Bottom menu lines up:** Processes, Performance, Run, Tools and Screen sit evenly, each label on one line (no more "Performanc / e").
- **Update check no longer fails with "GitHub answered 403":** GitHub allows only 60 release-list looks an hour per home connection, shared by the phone, tablet and PC. The apps now ask in a way that doesn't use that up, and when GitHub still says no they read the version list from the changelog file instead.

## 1.0.46 (2026-12-08)
- **Sounds:** quiet, simple clicks when you tap buttons and flip switches (a touch higher for on, lower for off). Settings → Sounds: pick Soft tick, Click, Pop, Glass, Wood or Water drop, set the volume, choose switches and/or buttons, or turn all sounds off.
- **Protected settings:** Port forwarding & DNS, Connection, Away from home, Wake PC, Windows and Security show a 🔒 and a banner saying they're protected; changing them needs your PIN, pattern or fingerprint (once per visit to Settings). Without a lock they can't be changed — except Security, where you create the lock. Protected tools have a small lock on their tile too.
- **Sensitive tools are protected:** Firewall, Files, Find files, Command prompt, Webcam, Clipboard, Services, Startup apps, Uninstall apps, Internet use, Network, Restore points, Scheduled tasks, Windows Update and Windows settings ask for your PIN, pattern or fingerprint each time. Without a security lock they can't be opened (a pop-up explains how to set one up). The protection can be turned off in Settings → Security, but only after confirming with your lock.
- **Windows can't be damaged from Files:** the Windows folder, Program Files, ProgramData, drives, your user folder, AppData and Windows' system files can never be deleted or renamed from the phone.
- **Claude and Codex in Tools:** their own tiles (shown only when installed on the PC). A tap opens them on the PC, or brings the open window to the front instead of opening a second one.
- **Quick apps:** open Spotify, Netflix, Disney+, Discord, WhatsApp, Steam, Xbox, browsers, Office, Adobe, Blender, OBS, ChatGPT and more on the PC with one tap. Only apps installed on the PC are listed, and an app that's already open is brought forward.
- **Files:** hidden files and Windows' own system files are no longer listed. Photos and videos show small previews, other files an icon by type, and tapping a file opens it on the phone with the phone's own app (photos, videos, music, PDFs, documents, text).
- **Webcam status:** every camera shows under its name whether the feed is Live, Ready or Offline; Watch is greyed out ("Can't watch") when a camera is offline. **Show on PC** opens only one window per camera — tapping it again brings that window to the front.
- **Pages keep themselves up to date:** Clean up shows the new sizes straight after cleaning, and the tool pages (sound, displays, network, Bluetooth, firewall, storage, power plan, keep awake, tasks, restore points, problems, wallpaper, startup apps, services) refresh by themselves while open.
- **Uninstall asks first:** "Are you sure you want to uninstall …?" Yes removes it quietly on the PC, No leaves it alone.
- **Uninstall apps removes programs by itself:** no uninstaller windows to click on the PC. It uses the program's quiet uninstall, the right silent switch for the common installer types (MSI, Inno Setup, NSIS, WiX, Squirrel…), or Windows' own winget, and shows "Removing…" until it is gone.
- **Clean restart after an update (phone/tablet):** when a new version finishes installing, the old app window is closed completely instead of coming back from recent apps.

## 1.0.37 (2026-12-08)
- **Webcam tool, now with IP cameras and phones as webcams:** add IP cameras (RTSP or HTTP stream: Reolink, Hikvision, Dahua, Tapo…) and watch them; turn a spare phone with Process Vault Pro into a webcam for the PC ("Use this phone as a webcam"), over the same Wi-Fi or a USB cable with USB tethering. The phone waits, and its camera starts by itself when you tap Watch on another phone/tablet or Show on PC. Every camera can be shown in a window on the PC (with OBS Virtual Camera it works in Zoom, Teams and Discord).
- **8 more tools:** Storage (drives and which folders fill them), Running apps (bring to front, minimise, maximise, close any window), Bluetooth (on/off, paired devices, reconnect a stuck one), Network devices (everything on your network, Wake-on-LAN), Speed test & ping (the PC's own internet), Firewall (on/off per network type, blocked programs, open ports), Send link (open a web page on the PC; also via Share → Process Vault Pro in any app), Wallpaper & dark mode (photo from the phone as the desktop picture, dark/light Windows). "Update PC" is now "Update PC app".
- **15 new tools** (Tools tab): Volume mixer (each program's volume), Sound output (switch speakers/headset/mic), Displays (PC screen only / duplicate / extend / second screen, monitor brightness), Network (addresses, Wi-Fi signal, public address, ping, DNS and network fixes), Internet use (which programs are online, block or allow one), Installed programs (size, date, uninstall), Clean up (Recycle Bin, temp files, picture previews), System info (Windows, model, board, BIOS, processor, graphics, memory sticks, disk health), Problems (recent errors and crashes), Windows Update (check, download and install), Keep awake, Power plans, Find files (search the whole PC, open, show in Explorer or fetch to the phone), Scheduled tasks (run now, on/off), Restore points (make one before big changes).
- **Performance tab on tablets:** every card the same width and height; a last card on its own stretches sideways only. New cards: Disk speed, GPU memory, Committed memory, Processes and Temperatures, plus GPU temperature/fan/power and free space in the existing cards.
- **15 accent colours** on the phone (swatches in Settings → Appearance) and the PC (Windows section).
- **More PC info at the top of the process list:** besides CPU, memory, GPU, disk and network, now GPU memory, CPU and GPU temperature (with fan and watts), free space on the Windows drive, processes and threads, committed memory, handles and up time, each with a small detail line. On a tablet the strip always fills the whole width; on a phone swipe sideways, with moving arrows showing there is more left or right (tap an arrow to jump).

## 1.0.31 (2026-12-08)
- **Remote screen never starts black:** the picture shows straight away (no need to press Fit or 16:9 first). If smooth video still shows nothing, it asks the PC for a fresh picture, and after a few seconds switches to pictures automatically.

## 1.0.30 (2026-12-08)
- **PC app:** sections now close fully (no leftover space or half-open cards, also with Close all), and "Port forwarding & DNS" shows its "&" again.

## 1.0.29 (2026-12-08)
- **Splash screen off by default** on the phone and the PC (turn it back on in Settings → Appearance on the phone, or Windows on the PC).

## 1.0.28 (2026-12-08)
- **Diagnostic log:** crashes, errors, connection drops and remote-screen problems (freezes, slow frames, video/sound errors, quality drops) are logged silently on both the phone and the PC so they can be fixed. On until you turn it off (phone: Settings → About; PC: Updates).

## 1.0.26 (2026-12-08)
- **Gamepad:** an on-screen controller in the remote screen, or a real Bluetooth/USB gamepad connected to the phone, shows up on the PC as an Xbox controller (the driver comes with the PC installer).
- **Phone microphone on the PC:** the Mic button sends your phone's microphone into VB-CABLE (free, install once), so games and Discord hear you (choose "CABLE Output" as the microphone).
- **Laser pointer and pen:** point at or draw on the PC's screen from the remote screen (Point button: Laser → Pen → off clears it).
- **Privacy:** black out the PC's own monitor while you control it; you still see everything on the phone.
- **Auto-lock** the PC when the remote session ends (option).
- **Files:** open on the PC, print, rename, delete (to the Recycle Bin), and print a file straight from the phone.
- **Command prompt:** PowerShell or CMD with live output.
- **Clipboard pictures and files** both ways.
- **Message on the PC screen**, **webcam view**, **CPU/GPU temperatures, fans and disks**, **alerts** (too hot, disk nearly full, a program crashed), **timers** (shut down/restart/sleep later), **media & volume** remote.
- **Home-screen widget** (status, Screen, Wake) and a **Quick Settings tile** (one swipe to your PC's screen).
- **My buttons:** your own key combos or text in the keys bar. **Favourite programs** with a star in the Run tab.
- **Per-device permissions** (off by default) and **approve new devices on the PC** (option).
- **Update pop-ups** on the phone and the PC with what's new folded out (can be turned off in Settings → Updates on both); updating one also offers or installs the update on the other.
- **Port forwarding & DNS** settings on the phone and the PC: your DDNS name and router port, turn automatic port opening on/off, and pick the DNS server the app uses (Cloudflare, Google, Quad9 or your own).
- Fold-out sections stay open or closed exactly as you left them, with Open all / Close all.
- Remote screen (Touch): a small **+** stays under your finger, so you always see exactly where you're pointing (like a pen hover). Can be turned off in Settings → Remote screen.
- Remote screen (Touch): your finger points exactly where the pointer goes and a tap clicks there; **two fingers together drag** (like holding the mouse button), **pinch zooms**. In Fit 16:9 view two fingers still slide the view sideways.

## 1.0.23 (2026-12-08)
- Remote screen: taps now click reliably in Chrome, Electron apps (like Claude) and games. The PC lets the pointer settle on the spot for a moment and holds the click briefly, like a real hand, instead of clicking in the same instant the pointer jumps there.
- **Connection badge in the remote screen:** ping, how fast the picture arrives (Mbit/s), fps and the way you're connected (home Wi-Fi, relay, peer-to-peer…), with a green/yellow/red dot.
- **Quality that adjusts by itself** (Settings → Video & sound, on by default): away from home it lowers the bitrate when the line struggles and raises it again when it recovers, instead of freezing.
- **Notifications** (Settings → Notifications): when a PC comes online or goes offline, and when a new phone or tablet is paired with your PC (checked in the background about every 15 minutes).
- **Paired phones & tablets** from the PC's menu (⋮): see every paired device and remove a lost one from anywhere.
- **Activity log on the PC** (Process Vault Pro → Activity): which device connected, when, and how (home Wi-Fi, Tailscale, relay, peer-to-peer, straight in), plus new pairings and removals.
- **More stable away from home:** a dropped relay connection now reconnects by itself straight away in the background; reconnecting skips the ways that already failed on this network (seconds instead of ~15 s); a request that hits a dropped connection is retried on a fresh one instead of showing "unreachable"; one missed check shows "Reconnecting…" instead of "Offline".
- Relay: idle connections are no longer closed after 10 minutes, and the relay now uses sleeping connections that cost nothing while idle.
- Remote screen: the touchpad buttons now say "Left Click" and "Right Click".

## 1.0.21 (2026-12-08)
- **Live connection status:** the line under the PC's name now tells you what is happening while connecting (looking on Wi-Fi, connecting from away, trying straight in, peer-to-peer, switching to the relay) and how you are connected ("Through your relay · you're on mobile data").

## 1.0.20 (2026-12-08)
- **The pairing code now stays the same** (also after restarts) until you click it for a new one. It still changes after 5 wrong tries. Want the old way? PC app → Phone access → "New pairing code every 10 minutes".
- When the PC can't be reached from away, the phone now says why (shown when you tap Retry).

## 1.0.19 (2026-12-08)
- **Pairing code by email (optional):** turn on "Pairing code by email" in the PC app (your email address and the account to send from; for Gmail an app password). Away from home, tap "Email me the code" on the phone's Add PC screen and the PC emails you the code, at most once a minute.

## 1.0.18 (2026-12-08)
- Fixed: connecting away from home (relay and peer-to-peer) and pairing from away failed at the last step with "Failed to connect to 127.0.0.1" on some Android devices.

## 1.0.17 (2026-12-08)
- **Pair from anywhere:** on the "Add PC" screen, "Not at home? Pair with the code" pairs a new phone or tablet over 4G/5G or any Wi-Fi using just the 6-digit code on the PC (5 tries per code, then the PC shows a new one).
- Away from home: if a direct path opens but doesn't carry the connection, the app now goes straight to the relay instead of trying the same path again, and only one connection attempt runs at a time.
- PC app checks for updates every minute (was every 15 minutes).

## 1.0.16 (2026-12-08)
- **Works away from home on every network, like TeamViewer:** when a mobile network blocks every direct way in, the phone and PC now meet through your own relay (on your Cloudflare account). The app tries home Wi-Fi, then straight in, then peer-to-peer, then the relay, all by itself. Everything stays encrypted and locked to your PC.
- PC app shows how phones get in from away (relay and router status) under the pairing code.

## 1.0.15 (2026-12-08)
- **Away from home over 4G/5G, no setup:** the PC now asks your home router to open its port by itself (UPnP, like games do), so the phone can connect straight in even on mobile networks that block peer-to-peer. The phone tries this first, then peer-to-peer. The connection stays encrypted and locked to your PC, and new phones can only be paired at home.
- The app notices when Wi-Fi drops or the network changes and finds the PC again by itself (home Wi-Fi first, then 4G/5G).

## 1.0.14 (2026-12-08)
- **Much faster peer-to-peer:** a new connection made for video, built into Process Vault Pro. It punches straight through both routers and sends at the full speed of your internet (it adapts to the line, re-sends only what got lost, and paces the video so mobile networks keep up). Same pairing, nothing to set up. Older PC versions still connect the previous way.
- The Quality button is now right after Back in the remote screen's top bar ("Quality: Auto" etc.), and Quality and Screenshot are always shown.
- PC app: opening a section near the bottom of the window now scrolls it into view, so it no longer looks like it didn't open.

## 1.0.13 (2026-12-08)
- Fixed: after an update the PC could show "couldn't start its connection for the phone (port 47811): address already in use", and then the phone couldn't connect at all (also not over 5G). The sign-in helper now always hands the port to the app, and the app keeps retrying quietly instead of giving up with an error box.

## 1.0.12 (2026-12-08)
- Fixed: "Update PC" from the phone said the PC was off or out of reach even when it was connected. The phone now sends the PC the newest installer directly, and if something goes wrong it shows the real reason.

## 1.0.11 (2026-12-08)
- **Screenshots from the remote screen:** a Screenshot button in the top bar takes a full-resolution picture of the PC screen and saves it to Pictures/Process Vault. Next to it you choose PNG (100%, lossless) or JPG at 100/95/85/70/50%, whether to hide the game's UI (HUD, fps counter, warnings) and whether to include the mouse pointer.
- **Stream quality in the remote screen:** a new Quality button in the top bar lets you change resolution, frame rate and bitrate while you watch, from Data saver up to the new Maximum (native, 144 fps, 300 Mbit/s) or your own Custom mix.

## 1.0.10 (2026-12-08)
- Fixed: remote screen going black a moment after opening when connected peer-to-peer. The picture now stays live: over peer-to-peer the stream is kept to 1080p, 30 fps, 8 Mbit/s, and the PC drops old frames instead of piling them up.

## 1.0.9 (2026-12-08)
- **Peer-to-peer from anywhere:** connect to your PC from 4G/5G or any other Wi-Fi with no router settings and no other apps. On by default (Settings → Away from home). Uses your existing pairing — nothing new to enter.
- PC companion now checks for updates every 15 minutes (was every 6 hours).

## 1.0.8 (2026-12-08)

- Away from home without other apps: Settings → Away from home. Connect directly over the internet (router port forward) or through your own relay on your NAS (same relay as Wake PC, now also on port 47830) — the app shows the exact router settings (ports, fixed IP, DDNS name) and has a connection test. Tailscale still works too.

- Recording bar: while recording, a bar on your phone shows REC, the time, the file size and a Stop button. It is never part of the video.
- Phone screen recorder rebuilt: your phone's own video hardware now records the remote screen picture directly (exactly as you see it, zoom included) — no Android "start recording" prompt, and the app's buttons and bars stay visible on your phone but are never in the video. The PC's sound is recorded straight from the PC.
- Recordings now show their real length in video players and the gallery (picture and sound use the same clock).
- Games can hide their own UI while you record: Process Vault Pro tells the PC when recording starts and stops, and can press a game's "hide HUD" key for you (Settings → Recording → Hide game UI).

## 1.0.6 (2026-12-08)

- Smooth video: the PC's graphics card (NVIDIA, AMD or Intel) sends the screen as HEVC/H.264 video — 30 to 240 fps and up to 300 Mbps when your device and connection can take it. Settings → Video & sound. "Pictures" mode is still there for the sharpest zoom on slow links.
- Hear the PC: the PC's sound can play on the phone (speaker button in the remote screen).
- Recording, two methods to choose from: PC video (real frames straight from the PC, no extra compression, with the PC's sound; whole screen or only what you see; optional hidden mouse pointer) or the phone screen recorder (your device's own recording hardware records exactly what the remote screen shows). No buttons or bars are ever recorded — they hide by themselves. Stop with the record button, the notification, or a three-finger tap. Saved in Movies/Process Vault.
- Sign-in and lock screen: Process Vault Pro now runs from Windows start-up, before anyone signs in, so you can see and use the Windows PIN / sign-in screen, unlock a locked PC and answer admin (UAC) prompts from your phone. New Ctrl+Alt+Del key. Can be turned off in Windows settings.
- Security questions: create up to two in Settings → Security before choosing a lock. Forgot your PIN or pattern? Answer question 1 (or question 2 if you can't remember the first answer) and choose a new one.
- App lock is now your choice of an app PIN or pattern (entered twice when you set it) or fingerprint / face with a backup PIN. Your fingerprint stays in the phone's own secure hardware. Off by default.

- Settings → Connection: the connection timeout now goes from 2 seconds all the way up to 24 hours.
- Connecting is faster: the app tries home Wi-Fi and Tailscale at the same time and uses whichever answers first, so a long timeout on one address never holds up the other.

## 1.0.4 (2026-12-08)

- Remote screen: the Reset / Centre button now always works — it re-centres (Fit 16:9) or zooms back out to the whole screen (Free zoom), refreshes the picture and confirms with a short message.

- Remote screen: new "Fit 16:9" view (default). The PC screen is shown at full height with its true proportions, centred, like a normal 16:9 monitor. On a super-ultrawide, swipe sideways with two fingers to move left and right; swipe up and down with two fingers to scroll. No zooming or free dragging in this view.
- Remote screen: "Free zoom" view shows the whole screen with pinch-to-zoom and dragging. Switch with the toolbar button or in Settings → Remote screen.

- Remote screen: new scroll wheel down the right edge. Drag it to scroll the window under the mouse pointer, or tap its arrows for one step. Can be turned off in Settings → Remote screen.
- Remote screen: tapping the toolbar, scroll wheel or touchpad buttons no longer also clicks on the PC underneath.

## 1.0.3 (2026-12-08)

- Remote screen (Touch mode): moving one finger now only moves the mouse pointer — nothing gets selected. To select text or drag something, tap once, then tap again and drag (like on Android), or long-press and drag.
- The phone now finds your PC again by itself if the router gives the PC a new home network address.

## 1.0.2 (2026-12-08)

- First release of Process Vault Pro for Android and Windows.
- Task manager: live CPU, memory (working set, private bytes, paged/non-paged pool), GPU (with dedicated/shared GPU memory) and disk use per process; search, sort, grouping, Apps/Background sections.
- End task, end process tree, close window and set priority from the phone.
- Performance graphs: CPU (every core), memory, GPU, disk and network.
- Remote screen with touch control, touchpad mouse, scrolling, dragging, pinch-zoom with extra detail when zoomed (great for super-ultrawide monitors), keyboard that opens by itself when you click into a text box, and a special keys bar.
- Run programs on the PC by name, path, address or from the Start-menu list.
- Power controls, clipboard both ways, file transfer, startup apps and Windows services.
- Works at home over Wi-Fi and away over mobile data or any Wi-Fi with Tailscale.
- Wake PC: home Wi-Fi, NAS relay (Synology, QNAP, Unraid, TrueNAS, other) or router, each with step-by-step help.
- Several PCs, app lock, animated splash screens and fold-out settings on phone and PC.
- Updates from inside both apps; updating the phone can update the PCs too, even later when a PC was off.
