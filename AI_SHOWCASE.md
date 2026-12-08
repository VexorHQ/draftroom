# AI workflow showcase (honest log)

- Registered for the hackathon on Devpost as Vexor; JetBrains trial codes
  (All Products Pack + AI Ultimate) were issued by email.
- Installed Junie CLI in the Linux build VM: `npm install -g @jetbrains/junie`
  -> `junie --version` reports 26.9.7. `.junie/guidelines.md` in this repo
  encodes the project rules for Junie sessions.
- Pending: activating Junie with the JetBrains account / AI Ultimate code so
  a Junie session can run against this repo; until then the app code was
  written and QA'd (headless Chromium screenshot + draft-order unit check)
  by the team's coding agent. This file will be updated with the Junie
  session log once activation is done — no fabricated session is claimed.
- 8 Dec 2026 update: `junie` (26.9.7, ~/.local/bin) was run against this
  repo; it stops with "Cannot find authorization. Please authenticate
  before running Junie." The promo codes sit in the registration email,
  which this build environment cannot read (Gmail connector not
  connected), so activation is still pending — recorded honestly, no
  Junie session is claimed yet. Polish done meanwhile: localStorage
  persistence, copy-summary, draft progress bar, mobile table scroll,
  reduced-motion and aria-live turn indicator; QA screenshots
  qa-desktop.png / qa-mobile.png, demo video draftroom-demo.mp4.
