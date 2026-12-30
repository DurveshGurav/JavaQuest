<div align="center">

<img src="icon.png" width="120" alt="JavaQuest logo">

# JavaQuest — Learn Java by Playing

**66 bite-size Java levels. Tap, fill, build — no typing, no signup, works offline.**

[![Play online](https://img.shields.io/badge/%E2%96%B6_Play_online-JavaQuest-f97316?style=for-the-badge)](https://durveshgurav.github.io/JavaQuest/)
[![Download](https://img.shields.io/badge/%E2%AC%87_Download-Release_v1.0.0-22c55e?style=for-the-badge)](https://github.com/DurveshGurav/JavaQuest/releases/tag/v1.0.0)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

[Play now](https://durveshgurav.github.io/JavaQuest/) · [Download](https://github.com/DurveshGurav/JavaQuest/releases/tag/v1.0.0) · [Install guide](INSTALL.md)

</div>

---

## Download

| Platform | Get it |
|---|---|
| **Web / PWA** — phone, tablet, PC | [**Play online**](https://durveshgurav.github.io/JavaQuest/) — or browser menu → **Add to Home Screen** to install |
| **Android** | [`JavaQuest-1.0.0.apk`](https://github.com/DurveshGurav/JavaQuest/releases/download/v1.0.0/JavaQuest-1.0.0.apk) |
| **Web (offline zip)** | [`JavaQuest-1.0.0-web.zip`](https://github.com/DurveshGurav/JavaQuest/releases/download/v1.0.0/JavaQuest-1.0.0-web.zip) — unzip, open `index.html` |
| **Windows / macOS / Linux** (x64 + ARM64) | Coming soon to [Releases](https://github.com/DurveshGurav/JavaQuest/releases/tag/v1.0.0) |

> The Android build is self-signed (not on the Play Store yet), so Android may warn on first install. Verify downloads with `SHA256SUMS.txt` in the release. See [INSTALL.md](INSTALL.md).

## What is JavaQuest?

A free, offline Java learning game for beginners — one tiny concept per screen, Mimo/Duolingo-style:

- **6 sections × 11 levels = 66 lessons** — Basic → Beginner → Medium → Intermediate → Advanced → Expert/Boss
- **Tap-first learning** — Learn → Tap answer → Fill the blank → Tap pieces in order → Quick check. No typing needed
- **Compile & Run, like real Java** — code compiles first (`javac`-style): a compile error shows the line, highlights the wrong token and suggests the fix; only clean code runs and shows output. Error highlighting can be toggled on/off in the lesson and in Settings, and code is editable in every step
- **Game economy** — earn coins/XP on every pass, spend coins on hints and hearts, daily chest, quests, streak + streak freeze
- **Journey showcase** — stars, dates, section trophies, downloadable certificates and a share card
- **English only** — simple, clear English everywhere, nothing to configure
- **Phone and PC layouts** — mobile view on phones, wide sidebar dashboard on desktop
- **Themes & settings** — Light / Dark / OLED, accent colours, code font size, sound/haptics/reduced-motion
- **Progress auto-saves** on your device, with export/import backup — no account, no ads, nothing uploads

## How a lesson works

```text
Learn the idea  →  Tap the answer  →  Fill the blank  →  Order the pieces  →  Quick check
                                        ↓
                          Compile & Run: javac first, errors highlighted
                          with a fix suggestion — clean code runs and
                          shows its output
```

## Screenshots

| Desktop home | Desktop lesson |
|---|---|
| ![Desktop home](screenshots/desktop-home.png) | ![Desktop lesson](screenshots/desktop-lesson.png) |
| **Desktop rewards** | **Desktop profile** |
| ![Desktop rewards](screenshots/desktop-rewards.png) | ![Desktop profile](screenshots/desktop-profile.png) |

<p align="center">
  <img src="screenshots/mobile-home.png" width="300" alt="JavaQuest mobile home">
  <br><em>Mobile home</em>
</p>

## Run it yourself

**Just play:** open `index.html` in any browser — single file, fully offline.

**Rebuild from source** (Python 3, no dependencies):

```bash
cd src
python3 build.py   # regenerates ../index.html + ../docs/index.html, runs all data checks
```

- `src/lessons.py` — all 66 lessons · `src/template.html` — app UI/logic · `src/i18n/en.json` — English UI strings
- `assets/` — artwork (embedded as base64 at build time) · `docs/` — GitHub Pages mirror

## Honest limits

- The in-game Compile & Run compile-checks the Java subset taught in the lessons and simulates output — it is not a real JVM. Lessons teach concepts by tapping; practise real code in VS Code with a JDK.
- English only by design — no language picker.
- Progress is stored per device/browser — use Export/Import in Settings to move it.

## License

[MIT](LICENSE) — free to use, fork and learn from. Built by [DurveshGurav](https://github.com/DurveshGurav).
