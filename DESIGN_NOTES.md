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
- **Every node you hold pays you**, connected or not. No connected-territory rule. Cutting someone off works through reinforcements instead (see Combat).
- **Against snowballing** (decided 2026-12-08): a captured node only trickles until you **build a post** on it (costs requisition and time, can be destroyed, must be destroyed before the enemy can take the node); **each extra post pays a bit less**; and **victory beacons are separate from resource nodes**, so only beacons drain tickets. Built in the cut-off toy v5.
- **Sea structures** (decided): yes, but only on certain spots, not anywhere. The post is the first one.

## Combat (decided unless marked)
- **No ground units.** Strike-craft squads (3–6 boats) are the "infantry". Garrisoning means mooring in a harbour or at a platform (proposed).
- **Suppression** does DoW melee's cornering job: it slows, lowers accuracy and stops auto-abilities. It does NOT force a retreat. It is what stops squads sailing straight past each other (user, 2026-12-08). Machine guns pin hardest; retreat ignores pinning (built in the cut-off toy v2).
- **Sight range and firing range are separate** (decided 2026-12-08). Idle squads close in on **whoever is shooting them** from out of range, within a leash, then return. Whether they should also chase enemies they merely see is undecided (a dial in the toy, off by default; user leans no). Built in the cut-off toy v5.6.
- **Attack-move** (decided): stop and fight anything in range, then carry on. Plain move fires on the way but doesn't stop.
- **Ramming** and **monster grabs** lock units briefly. No boarding for now.
- **Cover:** islands and sea stacks (heavy), reefs and fog banks (light), harbour walls. **Wrecks become temporary cover**, burning and sinking over about 60–90 s.
- **Depth levels:** shallows (small craft only), mid depth (surface fleets), deep trenches (subs, monsters).
- **Facing and armour.** Fog of war; line of sight matters only for actually shooting.
- **Vision is sight-based:** you see only what your units, buildings and lighthouses see now. Lose sight of an area (say, after being pushed back) and it goes back under fog.
- **Reinforcing is cheaper than buying new** (decided 2026-12-08): replacement ships cost about 30% less than buying them in a new squad, repairs about 50% less, so keeping a squad alive pays.
- **Reinforcements and retreat are physical:** reinforcements sail out from a base or carrier (never from a captured node), and retreat runs to the nearest friendly port.
- **Supply tenders** for capital ships run automatically; the player can paint their route (long = slower but safer).
- **Air:** sorties launched from carriers or airfields that return on their own, plus one commandable air class, which belongs to the **drones** (fourth faction).
- **Subs** stay: interdiction role, needing deep water, countered by sonar buoys and depth charges. Contacts show as fuzzy blips first (proposed).
- Unit abilities auto-cast; a few army-wide abilities.
- Buildings can be destroyed; terrain can't.
- Not now: sync kills, weapon upgrades, veterancy, heroes, persistent squads.

## Factions (decided: three now, drones fourth later; each still to be fleshed out)
Factions **lean toward strategies, never hard-counter each other** (turtle, rush, econ, build-up, mega units, swarm, keep units alive, let units die, back-capping, expansion). Leave room for niche units unique to each faction.
- **Coalition Navy:** grounded Cold War-flavoured navy, and the most Space Marine of the factions: fewer, tougher ships. Full base building. Leans (decided for now): turtle, mega units, keeping units alive. **Hook (decided):** the carrier is their mobile base. Once they build it, reinforcements can sail out from it. Base units (accepted for now): patrol boats, hydrofoils, trimaran frigate, destroyer, monitor (artillery), attack sub, strike jets, repair tender, battleship, carrier (super).
  - **Silhouette rule:** each warship class gets its own shape at true scale (trimaran arrowhead, thin destroyer, squat monitor, broad battleship), plus a colour shift: escorts lighter grey, capital ships dark armoured iron. Sizes run frigate < destroyer < battleship.
- **The Deep** base units (accepted for now): snapper shoal, lampreys, echo whale, carapace, bile siphon, ink squid, gliding rays, reef mother, leviathan, the Maw (super).
- **The Deep:** monsters from below. Grows reef-nests rather than building. Submerged, rams and grabs. Leans (decided for now): swarm, letting units die, expansion by growth.
- **Tidecallers:** the **moon-engine cult**. A moon engine in their floating city controls the local tide. "They decide where the roads are." Leans (decided for now): map control, mobility, back-capping. Tide uses (decided):
  - **Change depth:** their big ships cross water that's normally shallow; spring tide opens routes, ebb turns straits into sandbars (making and breaking chokepoints).
  - **Beach ships:** ebb strands enemy ships on the shallows.
  - **Current push:** a small shove on ships in an area, not a big one.
  - **Faction gimmick:** most Tidecaller ships can move through shallows, carried by the moon engines.
  - **Base units** (decided 2026-12-08, first pass):
    - Line squad: **Tide skiffs.** Shallow boats that capture points quickly.
    - Raider: **Ebb runners.** Fast, hide in the shallows, back-cap.
    - Escort/anti-sub: **Bell tenders, the "beachers".** They make the water near them shallow, so subs and big ships can't cross. Anti-sub by denial, not by hunting.
    - Heavy line: **Spring galleon.** The sail ironclad from the art spike.
    - Artillery: **Catapult barges** (replaced mortar barges, 2026-12-08). Brass throwing arms hurl tide-charged shells over islands, and hit harder against beached ships.
    - Stealth: **Fog weavers.** Hide in fog banks, or lay a small one.
    - Air: **Spotter kites.** Flown from ships, they see far.
    - Support: **Moon-priest barge.** Raises the water under friendly ships, and gives the small current push.
    - Capital: **Tide temple.** A floating shrine that sets the tide over an area (ebb or spring).
    - Super: **Moon ark** (proposed name). A twin-hulled ship carrying the great moon engine. Its ability, **the Great Ebb**, drains a whole strait for a while, beaching anything in it.
- **Drone network** (decided as the fourth faction, comes after the first three): cheap drone swarms that only work inside relay range, so cutting a relay makes them go dumb. Owns the one commandable air class. Look accepted for now (2026-12-08); how they play still needs a workshop. Draft: leans rush, econ, cheap units you can lose; matte carbon hulls, signal-blue lights, no crew, hairline wakes. Base units: skimmer swarm, lancet boats, sonar picket, warden, arsenal barge, ghost UUV, **Hornet swarm** (commandable quadcopters), relay tender, mothership, the Lattice (super).
- **Unit-class skeleton** (decided for now), shared by all factions: line squad, raider, escort/anti-sub, heavy line, artillery, stealth, air, support, capital, super. Fill these base units first; faction-unique niche units come after.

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
- Wakes: each faction gets its own wake pattern (decided). **Built** in the recognition chart: Coalition clean V and prop wash, Tidecallers curling eddies (some moon-lit), The Deep no V, only bubbles.
- Rain: sometimes yes, sometimes no (decided, not built). Still no full weather system.
- UI: needs a minimap and a selected-unit portrait. Dark edges, not bone. Typewriter font for now. The rest of the layout is undecided.
- Sound palette: radio static, a distant sonar ping, rain on steel, water lapping a hull, distant blasts, shanties in quiet moments, boots on ladders, hushed voices and barked orders.
- Top down now; isometric maybe later. Not doing 3D models for now.

## Tech (decided)
Godot 4.6 when it's time to build. Deterministic lockstep simulation (for replays and multiplayer later). The user studied AI and infra and wants to use that: influence maps, utility AI personalities, headless bot-vs-bot balance tournaments (proposed).

## Prototypes
- **Look-dev canvas** (2026-12-07): https://claude.ai/artifact/AnDAMk8nXyeA493dpwCr6A. Four looks on one battle; B (Ink and Iron) won.
- **Ink and Iron art spike v1** (2026-12-07): https://claude.ai/artifact/4Rq26n2YbBRi92bSmJCACk. File `mockups/ink-iron-spike.html`, archived at `mockups/archive/ink-iron-spike-v1-working.html`. Question: can code-drawn ships look like specific vessels with weight and life? The user's answer: "way way better." Click units to select, Space to pause, dials below. v1.1 (2026-12-08) fixes the carrier's runway running off the deck.
- **Recognition chart v1** (2026-12-08): https://claude.ai/artifact/CcihqEABx1o572K6YGyz86. File `mockups/recognition-chart.html`. Question: do the three factions' ten base units read as different ships at a glance? Thirty live cards with faction wakes; "True scale" button puts all units at one scale; Space or Pause to pause. The user: "I like them a lot." v2 (same day) gives the Coalition warships distinct silhouettes; v3 tones down the trimaran and slims the monitor; v4 tucks the outriggers in and makes the frigate smaller than the destroyer; v5 swaps the Tidecaller mortar barges for catapult barges and fixes the fog weavers' missing boats; v6 adds the Drone Network plate. v1 to v5 archived in `mockups/archive/`.
- **Cut-off toy v1** (2026-12-08): https://claude.ai/artifact/RcdHeKSst2t8hGEQqeZZBg. File `mockups/cut-off.html`, archived at `mockups/archive/cut-off-v1-working.html`. Question: is cutting someone off at sea fun? Coalition (player) vs Tidecallers (AI) on a 7-node archipelago, 4 unit types a side. Reinforcement and repair boats sail from the harbour and can be sunk; retreat sails home; the selected squad's lifeline shows dashed, orange where enemies sit on it. Shallows block the destroyer and monitor; sight-based fog. Controls: click or drag to select, right-click (or M then click) to move, F reinforce, R retreat, 1–4 build, Space pause. Dials: game speed, income, AI aggression, fog, reinforcement speed, lethality. **v2** (same day, after the user's first playtest): suppression actually works now (it builds from hits and near misses, machine guns pin hardest, pinned squads crawl and only retreat escapes); attack-move (A then click, or Alt + right-click); unit speed and suppression dials. v1 archived. **v3**: the AI pushes lane by lane (it only targets nodes next to ones it holds); the lanes are drawn on the map. **v4**: replacements 30% cheaper than new, repairs 50% cheaper and scaled by damage; ships no longer stick on rocks. v3 archived. **v5**: bigger map (about 3x) with camera and minimap, 10 nodes and 3 beacons, posts, diminishing returns, beacons-only tickets, a hideable fleet sidebar listing every squad and post with health (Tab). v4 archived. **v5.1**: the event log clears itself (L shows the history). **v5.2**: posts are placed from the build bar (click or drag onto a node you hold) and build by themselves, pausing while enemies are near. v5 and v5.1 archived. **v5.3** fixes box-select. **v5.4**: idle squads close to firing range; range rings on selected squads. **v5.5**: range rings on a toggle (G); Watch AI vs AI mode. **v5.6**: idle squads only close in when shot; Auto-chase dial for the old behaviour. **v5.7**: the event log stays hidden until opened.
