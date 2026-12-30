# JavaQuest — Learn Java by Playing

> Full plan. Status: **PLAN + interface preview only. Nothing pushed.**
> Owner: Curious (DurveshGurav) · Builds on the completed **30 Days of Java** repo (30/30 days, 5 games).

---

## 1. One-line idea

A game where you **write real Java code as spells** to move, fight, unlock and build — 30 days of Java become 30 levels across 6 worlds, ending in boss fights that are the actual games from the repo (Snake, TicTacToe, Sudoku, PacMan, WhacAMole).

**Why anyone uses it:** free Java tutorials are videos + walls of text. JavaQuest's wedge is *instant feedback inside a game loop* — type code, press Run, the world reacts in under a second. No setup, no JDK install, works on phone, progress saved offline. (Honest positioning: not "first coding game ever" — CodingBat, CodeCombat, SoloLearn exist. The edge is Java-only depth + game-first + zero-setup + tied to a real 30-day curriculum with real projects at the end.)

## 2. Core loop (the addictive part)

```
Enter level (story hook, 10s) → See goal visually → Write/fix Java code
→ Run → World reacts instantly (move / attack / unlock / funny fail)
→ XP + coins + stars → Reward chest / new skin → "Next level" cliffhanger
```

- **Session target:** 3 minutes per level, "one more level" pull.
- **Fail state:** never a red X wall. Wrong code = character slips, enemy laughs, a *specific* hint appears ("Your loop ran 0 times — check `i < 5`"), retry instantly, no heart loss for first 2 tries.
- **Win state:** confetti, combo sound, stars (1–3 based on hints used + code cleanliness), XP bar fills with animation.

## 3. Worlds = curriculum (30 levels)

| World | Levels | Java taught | Visual theme | Boss / project |
|---|---|---|---|---|
| 1. Village of Variables | 1–5 | `print`, variables, types, input, operators | Sunny village, market stalls | **Market Math** — calculate bills |
| 2. Loop Forest | 6–10 | `if/else`, `for`, `while`, patterns, methods | Glowing forest, fireflies | **Pattern Gate** — print the key pattern |
| 3. OOP Kingdom | 11–16 | classes, objects, constructors, inheritance, polymorphism | Castle, knights | **Knight Builder** — create your hero class |
| 4. Collection Caves | 17–21 | arrays, ArrayList, HashMap, strings | Crystal caves | **Treasure Sorter** — sort the loot |
| 5. Exception Volcano | 22–25 | try/catch, file handling, threads basics | Lava, bridges | **Bridge of Errors** — catch falling exceptions |
| 6. Boss Arena | 26–30 | Everything combined | Stadium arena | **5 real games**: WhacAMole, TicTacToe, Snake, Sudoku, PacMan (from the repo) |

Each level = 1 concept, 3–5 code challenges, 1 mini-quiz gate. Day 30 = certificate + "Your Java Journey" share card.

## 4. Game systems

### 4.1 Code editor (the heart)
- In-game editor with syntax highlighting, line numbers, auto-indent, big **RUN ▶** button.
- **Fill-the-gap mode** (early levels): most code given, player completes the missing line — low fear.
- **Fix-the-bug mode** (mid): broken code, find and repair.
- **Write-it mode** (late/boss): blank editor, goal + test cases shown.
- Output console styled as a "spell scroll"; errors translated to plain English first, real compiler message second (collapsed).
- **Visual debugger:** variables appear as labelled boxes that change value live as code runs; loops show iteration counter. This is the feature that makes abstract concepts click.

### 4.2 Progression & rewards
- **XP + level** (Novice → Apprentice → Knight → Wizard → Java Master).
- **Coins** earned per challenge; spend on hints, skins, character colours, editor themes.
- **Stars** 1–3 per level; 3-star requires no hints.
- **Streak flame** for daily play; streak freeze purchasable with coins (forgiveness keeps retention).
- **Daily quest** (e.g. "Use a while loop 3 times") + reward chest with random loot.
- **Achievements/badges:** First Compile, Loop Master, Bug Hunter (50 fixes), Boss Slayer, 30/30.
- **Leaderboard** (optional, later): friends/class code, weekly XP — never global-shame ranking for beginners.

### 4.3 Help system (never stuck)
- Hint ladder: 1) concept reminder → 2) pseudocode → 3) partial code. Costs coins, or free after 3 fails.
- "Explain like I'm 10" button per concept with a real-life analogy (variable = labelled box, loop = washing machine cycle).
- Every error message mapped to a friendly explanation + the exact line highlighted.

### 4.4 Character & world
- Customisable hero (skin, cape colour, sword = "compiler blade" that glows when code compiles).
- NPC guide (wise owl "Professor Byte") gives story + hints.
- World map with winding path, locked worlds in fog, completed worlds golden.

## 5. Screens (one job per screen)

1. **Home / World Map** — path of 6 worlds, streak/XP/coins header, Daily Quest card, Continue button.
2. **Level / Gameplay** — story strip, visual scene (hero + goal), code editor, Run button, output scroll, hint button, hearts/stars.
3. **Boss Fight** — enemy HP bar, your code = attack, test cases = damage dealt, timer optional.
4. **Rewards / Profile** — XP level, badges grid, skins shop, streak calendar, certificate progress.
5. **Settings** (hidden/simple) — sound, theme, reset progress, export progress.

Navigation: bottom tab bar on mobile (Map · Play · Rewards · Profile), sidebar on desktop. Big touch targets, plain words.

## 6. How Java runs (technical)

- **Phase 1 (demo):** simulated runner in JavaScript — a small interpreter/checker for the taught subset (print, variables, loops, conditionals) + pattern-matched expected output. Instant, offline, safe. Honest label in demo: "simulated".
- **Phase 2 (real):** real Java execution via a sandboxed backend (compile+run with timeouts, no network/file access) OR an in-browser JVM (e.g. CheerpJ-style) evaluated for size/speed. Decision after demo feedback; backend must be abuse-proof (rate limit, CPU cap, no secrets).
- **Frontend:** single-page web app / PWA, installable, offline progress in localStorage, works phone + laptop.
- **Data:** levels defined as JSON (story, starter code, tests, hints, rewards) so new levels are content, not code.
- **Progress sync:** local first; optional GitHub login later to sync + auto-commit daily progress to the 30-Days repo (nice portfolio proof).

## 7. Visual / UX rules (from Curious's taste)

- Dark, bright, punchy — deep navy/indigo base, gold + cyan accents, glassy cards, floating elements. **No generic purple-blue AI gradient, no plain white, no sad/faded.**
- Professional restraint: clean hierarchy, one accent per screen, readable type, nothing overlapping, safe zones on phone.
- Smooth micro-animations: XP bar fill, coin fly-to-counter, level unlock pop, hero idle bounce. Sound: soft, ear-friendly, mutable; success chime, never harsh buzzers.
- Instantly understandable: one obvious button per screen ("Continue", "Run ▶"), advanced stuff hidden.

## 8. Build phases

| Phase | Deliverable | Test |
|---|---|---|
| **0. Plan + preview** (this) | PLAN.md + clickable interface tester | Curious verdict on look/flow |
| 1. Playable demo | World 1 (5 levels), simulated runner, XP/coins/streak, save progress | Play on phone, finish level 1–5 |
| 2. Full curriculum | 30 levels JSON, visual debugger, boss fights, badges/shop | Complete 30/30 run |
| 3. Real Java runner | Sandboxed compile/run or in-browser JVM decision + build | Real `javac` behaviour incl. errors |
| 4. Polish + ship | PWA install, certificate, share card, README + release assets | Test-first, then push on his say-so |

## 9. Risks / honest limits

- Simulated runner (Phase 1) can't run arbitrary Java — scope levels to the taught subset and label it.
- Real backend execution = cost + abuse risk; needs sandboxing before any public launch.
- Content is the real work: 30 levels × challenges/hints/tests must be written well, not generated filler.
- Retention features (streak/leaderboard) only help if levels are genuinely fun — playtest World 1 before building all 30.

## 10. Success = ?

A beginner finishes World 1 in one sitting, comes back next day for the streak, and by Day 30 has 5 real games + a certificate — and can actually write Java without the game.
