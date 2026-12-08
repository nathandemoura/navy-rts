# Naval RTS (working title TBD)

A Dawn of War-style naval RTS that runs on a Mac. Still in the workshop phase: browser toys in `mockups/`, Godot 4.6 later.

**"What's next?"** Answer from the "Next step" section at the top of `ROADMAP.md`, in a line or two, then offer the open questions there. Clear each question once it's answered. When a step finishes, mark it in ROADMAP and rewrite the Next step.

**Read first:** `ROADMAP.md` (next step, open questions) and `DESIGN_NOTES.md` (what's true now).
**Only when needed:** `DESIGN_HISTORY.md` (why things are the way they are), `IDEAS.md` (parked ideas; don't build from it unless asked).

**How we work** (adapted from Long Signal, kept lighter on purpose; the user found parts of that process annoying):
- **Workshop before building.** Big design calls are the user's: offer concrete options with a recommendation, and let them mix and match.
- **Toys answer one question each.** Build them with the toy-maker skill's engine patterns and checks, but in this game's Ink and Iron style (DESIGN_NOTES "Look and sound"), not Long Signal's Night chart.
- **Look at what you built** in a browser before handing it over, and say honestly what's still weak.
- **Save working versions** to `mockups/archive/<name>-vN-working.html` before changing a toy the user has played. Publish toys as artifacts and list them in DESIGN_NOTES "Prototypes".
- **Keep the docs honest and short:** playtest notes go in DESIGN_HISTORY (dated). When they change the design, update DESIGN_NOTES. New ideas go in IDEAS.
- **Avoid what annoyed the user before:** no long unsupervised agent builds of design-heavy content (check the shape with the user first); don't bury them in docs or checklists; and prefer the Edit and Write tools over shell heredocs, `sed -i` and `rm`, which trigger permission pings.
- Git: repo at https://github.com/nathandemoura/navy-rts (remote `origin`, branch `main`). Commit and push only when the user asks.
