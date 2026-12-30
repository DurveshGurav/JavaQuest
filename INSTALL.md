# JavaQuest — Install Guide

Easiest: play in the browser at https://durveshgurav.github.io/JavaQuest/ and use **Add to Home Screen / Install app** (PWA, works offline after first load).

## Android (APK)
1. Download `JavaQuest-1.0.0.apk` from Releases.
2. Tap it; if asked, allow **Install unknown apps** for your browser/file manager.
3. Requires Android 7.0 (API 24)+. Self-signed (not Play Store) — Android may show a warning; choose **Install anyway**.

## Windows (x64 / ARM64)
1. Download the matching `JavaQuest-1.0.0-win-*.zip`, unzip anywhere.
2. Run `JavaQuest.exe` (portable, no installer).
3. Unsigned: SmartScreen may warn → **More info → Run anyway**.

## macOS (Intel x64 / Apple Silicon arm64)
1. Download the matching `JavaQuest-1.0.0-mac-*.zip`, unzip.
2. Move `JavaQuest.app` to Applications (optional).
3. Unsigned/unnotarized: **right-click → Open** the first time (or System Settings → Privacy & Security → Open Anyway).

## Linux (x64 / ARM64)
- AppImage: `chmod +x JavaQuest-1.0.0-linux-*.AppImage && ./JavaQuest-1.0.0-linux-*.AppImage`
- tar.gz: extract, run `./JavaQuest` inside.

## Verify your download
```bash
sha256sum -c SHA256SUMS.txt   # Linux/macOS; on Windows: certutil -hashfile <file> SHA256
```

Progress is saved on-device only. Move it via Settings → Export/Import.
