# Draftroom — Fearless Draft Organizer

A modular draft organizer for League of Legends coaches, built for the
Cloud9 x JetBrains "Sky's The Limit" hackathon (Category 2: LoL macro/draft).

## What it does
- Interactive draft board following the official 20-step ban/pick order.
- Series mode (Bo1/Bo3/Bo5) with **Fearless Draft**: champions picked in
  earlier games are locked for both teams in later games.
- Champion search by name or role (110+ champions, sample dataset, no API keys).
- Player pools with comfort picks and a live "still available" check that
  accounts for bans, picks, and fearless locks — pool exhaustion is flagged.
- Matchup notes and one-click export of the whole series summary as text.

## Run it
Open `index.html` in any browser, or use the live demo on GitHub Pages.
No build step, no dependencies.

## JetBrains tooling
Junie CLI (JetBrains) is installed in the build environment and this repo
ships `.junie/guidelines.md`. See `AI_SHOWCASE.md` for an honest account of
the workflow, including what still needs the trial-code activation.

## Series tools
- Editable player pools (player name + comma-separated comfort picks,
  validated against the champion list, persisted locally).
- Per-game side swap (blue/red assignment), game winner + series score,
  and matchup notes per game — all included in the exported summary.
- Fearless lock is symmetric across the series: a champion picked in any
  other game cannot be picked here, so editing an earlier game cannot
  create a violation later. Existing violations (e.g. drafted with
  Fearless off) are flagged in a warning banner and in the export.
- Shrinking the format (Bo5 -> Bo3) hides games without deleting them;
  expanding restores them. Reset/clear/sample ask for confirmation,
  undo has redo, and keyboard focus returns to champion search after
  each pick.

## Tests
`PYTHONNOUSERSITE=0 python3 tests/test_draftroom.py` — Playwright
regression suite (18 checks: fearless invariant, format truncation,
confirmations, focus/live region, editable pool, side swap, score,
per-game notes, mobile overflow) that also refreshes the QA screenshots.

Demo video: `draftroom-demo-v2.mp4` (66.5 s, captioned narration,
Fearless Bo3 walkthrough). Not yet uploaded.
