<div align="center">

<img src="icon.png" width="120" alt="JavaQuest logo">

# ☕ JavaQuest — Learn Java by Playing

**66 bite-size Java levels. Tap, fill, build — no typing, no signup, works offline.**

[![Play online](https://img.shields.io/badge/▶_Play_online-JavaQuest-f97316?style=for-the-badge)](https://durveshgurav.github.io/JavaQuest/)
[![Download](https://img.shields.io/badge/⬇_Download-Release_v1.0.0-22c55e?style=for-the-badge)](https://github.com/DurveshGurav/JavaQuest/releases/tag/v1.0.0)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

</div>

## ⬇️ Download

| Platform | Download |
|---|---|
| 🌐 Web / PWA (any device) | [Play online](https://durveshgurav.github.io/JavaQuest/) — or browser menu → **Add to Home Screen** |
| 🤖 Android | `JavaQuest-1.0.0.apk` in [Releases](https://github.com/DurveshGurav/JavaQuest/releases/tag/v1.0.0) |
| 🪟 Windows x64 / ARM64 | `JavaQuest-1.0.0-win-x64.zip` / `-win-arm64.zip` → unzip → run `JavaQuest.exe` |
| 🍎 macOS Intel / Apple Silicon | `JavaQuest-1.0.0-mac-x64.zip` / `-mac-arm64.zip` → unzip → right-click `JavaQuest.app` → Open |
| 🐧 Linux x64 / ARM64 | `JavaQuest-1.0.0-linux-x64.AppImage` / `-linux-arm64.AppImage` → `chmod +x` → run (tar.gz also available) |

> ⚠️ Desktop/Android builds are **unsigned** (no paid developer certificates yet), so Windows SmartScreen / macOS Gatekeeper / Android may warn on first install. See [INSTALL.md](INSTALL.md). Verify downloads with `SHA256SUMS.txt` in the release.

## 🎮 What is JavaQuest?

A free, offline Java learning game for beginners — Mimo/Duolingo-style, one tiny concept per screen:

- 🌱 **6 sections × 11 levels = 66 lessons** — Basic → Beginner → Medium → Intermediate → Advanced → Expert/Boss
- 👆 **Tap-first learning** — Learn → Tap answer → Fill the blank → Tap pieces in order → Quick check. No typing needed
- 🪙 **Game economy** — earn coins/XP on every pass, spend coins on hints (20 🪙) and hearts, daily chest, quests, streak + streak freeze
- 🏆 **Journey showcase** — stars, dates, section trophies, downloadable certificates and a share card
- 🌍 **21 languages** with RTL support (Arabic/Urdu), Hinglish included — Java code always stays in English
- 🛠️ **Compile & Run** — code compiles first (`javac`-style): compile errors show the line, highlight the wrong token (toggle on/off in lesson + Settings) and suggest the fix; only clean code runs and shows output. Code is editable in every lesson step
- 🎨 **Themes** — Light / Dark / OLED, accent colours, code font size, sound/haptics/reduced-motion settings
- 💾 **Progress auto-saves** on your device (`localStorage`), export/import backup JSON — no account, no ads, nothing uploads

## 📸 Screenshots

| Desktop home | Desktop lesson |
|---|---|
| ![Desktop home](screenshots/desktop-home.png) | ![Desktop lesson](screenshots/desktop-lesson.png) |
| **Mobile home** | **Arabic (RTL)** |
| ![Mobile home](screenshots/mobile-home.png) | ![Arabic RTL](screenshots/mobile-arabic-rtl.png) |

## ▶️ Run it yourself

**Just play:** open `index.html` in any browser — single file, fully offline.

**Rebuild from source** (Python 3, no dependencies):

```bash
cd src
python3 build.py   # regenerates ../index.html + ../docs/index.html, runs all data checks
```

- `src/lessons.py` — all 66 lessons · `src/template.html` — app UI/logic · `src/i18n/<lang>.json` — drop in a file to add a language
- `assets/` — artwork (embedded as base64 at build time) · `docs/` — GitHub Pages mirror

## 🧭 Honest limits

- The in-game “Compile & Run” compile-checks the lesson Java subset and simulates output — it is not a real JVM — lessons teach concepts by tapping, then you practise real code in VS Code/JDK.
- UI is translated in 21 languages; some lesson explanations still fall back to English until filled in per-locale (slots are ready in `src/i18n/`).
- Progress is stored **per device/browser** — use Export/Import in Settings to move it.

## 📄 License

[MIT](LICENSE) — free to use, fork and learn from. Built by [DurveshGurav](https://github.com/DurveshGurav).
