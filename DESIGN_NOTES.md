# Naval RTS (working title TBD): design notes

What's true now. Each item is **decided** (agreed, not built), **built** (in a toy) or **proposed** (Claude's idea, not agreed yet).
Why things are this way: `DESIGN_HISTORY.md`. Parked ideas: `IDEAS.md`. What's next and open questions: `ROADMAP.md`.

## Pitch (decided)
A Dawn of War-style RTS **at sea**, runnable on a Mac. Squads of strike craft and capital ships fight over island power nodes. The fun is **positioning, cover, cutting off reinforcements and retreat lines, and area control**, more than per-ship micro. The sea itself is the terrain: depth, currents, weather.
Order of work: skirmish vs AI → campaign → enough content to release. Original setting, no Warhammer IP.

## Match shape (decided)
- Skirmish vs AI, 10–15 minute matches. Win by holding victory beacons long enough, or by annihilation.
- Pause allowed, but no orders while paused.
- About 10 squads in the mid game; 15 is a big battle. No unit cap and no upkeep for now.
- AI has difficulty levels, plus hidden personalities used only during development.
- Input: mouse and keyboard AND trackpad (the user develops on a trackpad).

## Economy and base (decided)
- One resource, from capturing and holding nodes (DoW style).
- Full base building, but factions differ in how much they build.
- Army-wide tech tiers. Per-unit tiers only for the biggest units (carriers etc.).
- **Connected territory** (proposed, well received): a node only pays and works as a reinforce point if it's chained back to your HQ.

## Combat (decided unless marked)
- **No ground units.** Strike-craft squads (3–6 boats) are the "infantry". Garrisoning means mooring in a harbour or at a platform (proposed).
- **Suppression** does DoW melee's cornering job: it slows, lowers accuracy and stops auto-abilities. It does NOT force a retreat.
- **Ramming** and **monster grabs** lock units briefly. No boarding for now.
- **Cover:** islands and sea stacks (heavy), reefs and fog banks (light), harbour walls. **Wrecks become temporary cover**, burning and sinking over about 60–90 s.
- **Depth levels:** shallows (small craft only), mid depth (surface fleets), deep trenches (subs, monsters).
- **Facing and armour.** Fog of war; line of sight matters only for actually shooting.
- **Vision is sight-based:** you see only what your units, buildings and lighthouses see now. Lose sight of an area (say, after being pushed back) and it goes back under fog.
- **Reinforcements and retreat are physical:** reinforcements sail out from a base or carrier, and retreat runs to the nearest connected port.
- **Supply tenders** for capital ships run automatically; the player can paint their route (long = slower but safer).
- **Air:** sorties launched from carriers or airfields that return on their own, plus one commandable air class (maybe a faction's special).
- **Subs** stay: interdiction role, needing deep water, countered by sonar buoys and depth charges. Contacts show as fuzzy blips first (proposed).
- Unit abilities auto-cast; a few army-wide abilities.
- Buildings can be destroyed; terrain can't.
- Not now: sync kills, weapon upgrades, veterancy, heroes, persistent squads.

## Factions (decided: three, each still to be fleshed out)
Factions **lean toward strategies, never hard-counter each other** (turtle, rush, econ, build-up, mega units, swarm, keep units alive, let units die, back-capping, expansion). Leave room for niche units unique to each faction.
- **Coalition Navy:** grounded Cold War-flavoured navy. Carriers, destroyers, subs, gunboats. Full base building. Leans (decided for now): turtle, mega units, keeping units alive.
- **The Deep:** monsters from below. Grows reef-nests rather than building. Submerged, rams and grabs. Leans (decided for now): swarm, letting units die, expansion by growth.
- **Tidecallers:** the **moon-engine cult**. A moon engine in their floating city controls the local tide. "They decide where the roads are." Leans (decided for now): map control, mobility, back-capping. Tide uses (decided):
  - **Change depth:** their big ships cross water that's normally shallow; spring tide opens routes, ebb turns straits into sandbars (making and breaking chokepoints).
  - **Beach ships:** ebb strands enemy ships on the shallows.
  - **Current push:** a small shove on ships in an area, not a big one.
- A shared unit-class skeleton across factions (line squad, raider, escort/anti-sub, heavy line, artillery, stealth, air, support, capital, super) is **proposed**, not agreed.

## Setting (seed only)
A huge asteroid, an ice shell with an ocean inside, smashed into Earth and made much more of the planet ocean. No story or names yet: build them from this.

## Map (decided)
- Hand-made 1–2 maps, designed together. Chokepoints, garrisonable platforms, lighthouses and watchtowers (no high ground). No hazards for now.
- 2–3 big landmarks per map: the **Maelstrom**, the **Storm Wall**, **currents**.
- **Neutral monsters: not on the first map.** Liked (guardian kraken, migrating leviathan, the Sleeper woken by noise, jelly swarms), and kept for later to spice up the early game if it needs it.
- Exploration in the Northgard style, but **never a chore** (Long Signal's biggest problem). The chart layout is known from the start; scouting reveals contents (decided for now). Lighthouses reveal a region, which gives an early job.

## Look and sound (decided)
- **Ink and Iron:** heavy ink linework and crosshatching, a textured storm-teal sea, bone highlights, fire-orange accent. Storm-dark and golden hour. Blues and greens lead; yellow and orange only as highlights; **no pink**.
- Units drawn in code: clean lines with depth, recognisable specific ships, greebles. **Built** in the art spike.
- Fire: shots only (never drawn cones), natural spread, tapered thinning tails, sparks and debris on hits, splashes on misses, **rings only for heavy weapons**. Heavy feel from flair and sound, not screen shake.
- Tiny life: crew dots, swaying trees. The user loves the crew walking on the ships.
- Wakes: each faction should get its own wake pattern (decided, not built).
- Rain: sometimes yes, sometimes no (decided, not built). Still no full weather system.
- UI: needs a minimap and a selected-unit portrait. Dark edges, not bone. Typewriter font for now. The rest of the layout is undecided.
- Sound palette: radio static, a distant sonar ping, rain on steel, water lapping a hull, distant blasts, shanties in quiet moments, boots on ladders, hushed voices and barked orders.
- Top down now; isometric maybe later. Not doing 3D models for now.

## Tech (decided)
Godot 4.6 when it's time to build. Deterministic lockstep simulation (for replays and multiplayer later). The user studied AI and infra and wants to use that: influence maps, utility AI personalities, headless bot-vs-bot balance tournaments (proposed).

## Prototypes
- **Look-dev canvas** (2026-12-07): https://claude.ai/artifact/AnDAMk8nXyeA493dpwCr6A. Four looks on one battle; B (Ink and Iron) won.
- **Ink and Iron art spike v1** (2026-12-07): https://claude.ai/artifact/4Rq26n2YbBRi92bSmJCACk. File `mockups/ink-iron-spike.html`, archived at `mockups/archive/ink-iron-spike-v1-working.html`. Question: can code-drawn ships look like specific vessels with weight and life? The user's answer: "way way better." Click units to select, Space to pause, dials below. v1.1 (2026-12-08) fixes the carrier's runway running off the deck.
