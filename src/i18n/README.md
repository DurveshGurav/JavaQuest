# JavaQuest i18n

Add a language by dropping `<lang>.json` here. Schema:

```json
{
  "_native": "Español",
  "ui": { "home": "Inicio", "...": "all 33 UI keys (copy en.json)" },
  "ranks": ["7 rank titles, seedling → legend"],
  "quests": { "daily": "Finish {n} lessons today", "xp500": "...", "reach22": "...", "reward": "Reward +{coins} 🪙", "claimed": "..." },
  "badges": { "unlocked": "Unlocked ✓", "items": [{ "name": "...", "desc": "..." }] },
  "toasts": { "locked": "...", "needCoins": "Need {n} coins 🪙", "...": "..." },
  "sections": [{ "name": "Basic", "desc": "First words in Java" }],
  "lessons": { "0": { "title": "...", "topic": "...",
      "steps": [{ "say": "...", "h": "...", "p": "...", "why": "..." }] } }
}
```

- Java code snippets, keywords and syntax stay in English (global standard), code blocks stay `dir="ltr"`.
- Any missing key/section/lesson falls back to English — raw key names are never shown.
- English lesson text is generated from `lessons.py` by `build.py`; locales override per lesson index.
- RTL languages (`ar`, `ur`, `fa`, `he`) mirror layout automatically.
- Numbers/dates use `Intl.NumberFormat` / `Intl.DateTimeFormat` with the active locale.
