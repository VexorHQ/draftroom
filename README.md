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
