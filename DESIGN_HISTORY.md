# Naval RTS: design history

Survey answers, workshop rounds, playtest notes and replaced ideas, kept as they happened.
The current design is in `DESIGN_NOTES.md`. Read this file only when you need to know *why* something is the way it is.
New playtest notes go here, with the date; anything they decide gets written into `DESIGN_NOTES.md` too.

### Origin (2026-12-07)
The user can't run Dawn of War 4 on their Mac and wants to make their own comparable RTS, original setting (no Warhammer IP). They asked for a survey before anything was built, then for a workshop before implementing.

### Survey answers (2026-12-07)
- Closest to DoW 1 and DoW 4. Loves faction flavour and unit variety.
- Core fun: positioning, cover, cutting off reinforcements and retreat lines, cornering enemies, holding power nodes and controlling areas. No MOBA lanes.
- Big idea: a NAVAL RTS with islands, battleships, carriers, subs, helicopters and jets.
- Roadmap: skirmish vs AI, then a campaign, then enough content to release.
- Look: top down for now, with our own style (no art skills). Isometric maybe later.
- Setting: grounded military sci-fi with one strange element per faction (monsters / space / magic / ?). Still being workshopped.
- Hits should feel heavy through small visual flair and sound, not screen shake.
- 3 very different factions (to workshop). Some factions do more base building than others.
- Economy: DoW-style capture points, one resource. Full base building.
- Tech: army-wide tiers. Per-unit tiers only for the biggest units (carriers etc.).
- No unit cap or upkeep for now. Supply is undecided (maybe only for the biggest units, maybe not at all; avoid chores).
- Army size: about 10 squads in the mid game, 15 is a big battle.
- Wants: cover, retreat, reinforcing squads, destructible buildings (terrain not destructible), facing and armour, fog of war (LOS only for actual shooting), garrisonable buildings, watchtowers (no high ground), chokepoints.
- Melee matters but is hard at sea: workshop it.
- Not now: sync kills, weapon upgrades, veterancy (likes promoting new units), heroes, persistent squads, story, meta map, weather/day-night (swarms are ok), hazards.
- A few army-wide abilities; unit abilities are all auto-cast.
- Macro, economy and map control matter most, then positioning (cover, cut-offs). Little per-ship micro.
- Win by holding points for a set time, or by annihilation.
- Pause allowed, but no orders while paused. Matches 10-15 min.
- AI difficulty levels, plus hidden personalities used during development.
- We'll hand-make 1-2 maps together.
- Wants 2-3 big map features (whirlpool, sea monster, huge storm), Northgard-like exploration, and maybe the Long Signal map overlays.
- Final week of a CS master's: wants to bring that work in.

### Naval RTS research (2026-12-07)
A DoW-style naval RTS (squads, power nodes, faction flavour, base building at sea) is a gap. The nearest: Carrier Command (islands as capture nodes), Red Alert 3 (amphibious, navy-heavy factions), Beyond All Reason / Supreme Commander (naval layer), Nebulous: Fleet Command (sensors and signatures), Homeworld (heavy capital ships), Ardent Seas (island base building, in development). Sims (Sea Power, Naval Tactics, Fleets of Valor, Fleet Hunters) have no base or factions.

### Workshop round 2 (2026-12-07)
- Mostly no ground units: the user is wary of designing two combat systems. Strike-craft squads are the "infantry".
- Not keen on boarding. Ramming is OK, and so are monsters that grab ships. Wants suppression to do the cornering / cut-off job that melee does in DoW.
- Likes: islands, sea stacks, reefs, fog banks, harbour walls, wrecks as cover (but temporary, so they don't clutter), depth levels, physical reinforcement and retreat.
- Capital-ship supply / ammo: unsure, wants feedback.
- Air: sorties, plus maybe one commandable air class (or a faction's special).
- Counter chain OK but needs tuning. Subs are the weakest part: brainstorm more.
- Factions: Coalition Navy yes, The Deep yes, Tidecallers yes. Skyfall no. The drone-network idea appeals (modern).
- Loves: Maelstrom, Storm Wall, currents, watchtowers/lighthouses, all the neutral monsters.
- Exploration must not be a chore (Long Signal's biggest problem).
- Yes to deterministic lockstep. Studied AI and infra.
- Needs both mouse+keyboard and trackpad (develops on a trackpad).
- Art: drawn in code; Long Signal vibes but more flair. Wants personalised look-and-feel stills: ask questions first so it doesn't come out as a Long Signal copy.

### Round 3 (2026-12-07): decisions + look survey
- Suppression: slows, lowers accuracy and stops auto-abilities. It does NOT force a retreat.
- Supply tenders run automatically, but the player can PAINT their route. Long route = slower resupply; short route = more danger. (This stops the AI routing tenders through a battle.)
- Drones: shelved, kept on deck. Factions for now: Coalition, The Deep, Tidecallers (the least fleshed out: workshop next). Every unit and unit class still needs workshopping.
- Subs stay. Likes sonar buoys, depth charges and depth constraints. Lighthouses reveal a region of the map: a good early-game job.
- Look references: miniatures; Heart: the City Beneath and Darkest Dungeon art; Cowboy Bebop atmosphere; Studio Ghibli.
- Mood: tense, tactical, adventurous, industrial. Light: golden hour and storm-dark.
- Colour: blues and greens lead; yellow/orange only as highlights; NO pink. Long Signal felt too flat and grey: needs more colour and shape language.
- Water: contour overlay over light moving hatching and choppy water. Tech: mostly Cold War, any era allowed. Seas: Pacific atolls and arctic ice (user is from California, lives in NYC).
- Hits: sparks, a little debris, splashes on water; rings ONLY for really big weapons. Refs: Titanfall's guns, Dune Harkonnen rockets (crunchy, thundering against rock), arcing vs straight-line fire.
- UI: leans part of the world or retro military; wanted examples. Font: typewriter for now.
- Sound: radio static, a distant sonar ping, rain on a steel deck, water lapping a hull, distant explosions or rifle cracks, sea shanties in quiet moments, boots on metal ladders, hushed voices and barked orders.
- Factions differ at a glance by colour AND shape language.
- Wants tiny life: crew dots moving on islands and decks, trees swaying.

### Look-dev canvas: four directions on one battle (2026-12-07)
https://claude.ai/artifact/AnDAMk8nXyeA493dpwCr6A. Generator: `mockups/lookdev/gen.py`; artboards: `mockups/lookdev/canvas/`.
A · Miniature war table (golden atoll), B · Ink and iron (storm-dark atoll), C · Combat plot table (arctic night), D · Gouache field chart (arctic golden hour).

### Round 4 (2026-12-07): look feedback
- Ink and Iron (B) wins: the only one that isn't cartoony, mostly thanks to the water texture. But it's too busy.
- Firing: not perfectly straight lines. Shots should SPREAD (dispersion), with projectiles that have a thinning, tapering tail.
- Unit drawings were disappointing: wants a recognisable carrier silhouette, greebles on destroyers, real aircraft (not arrows), and a sea monster with more life.
- Dislikes the bone-coloured UI outlines in B. Doesn't love any of the UI layouts, but definitely wants a minimap and B's selected-unit portrait.
- Factions should NOT counter each other. Instead each faction leans toward strategies: turtle, rush, econ, military build-up, mega units, swarm, keep units alive, let units die, back-capping, expansion.
- Wants room for niche faction-specific unit types.
- Tidecallers: the user picked the **moon-engine cult** (option 3). Core identity: local tide control (raise and lower sea level), which works directly against the depth system.
- Tide idea from the user: Tidecaller BIG ships can pass through water that is usually shallow (their own spring tide carries them).
- Firing: show only the shots themselves, never a drawn cone. Art: clean-lined shapes are fine if they have depth and read as specific ships. Not doing 3D for now (the user doesn't want another AI tool, and Claude isn't good at 3D models).

### Playtest notes: Ink and Iron art spike v1 (2026-12-07)
- "Woah that looks way way better!" The code-drawn direction is validated: detailed silhouettes, greebles, a living serpent, spread fire with tapered tails.
- Claude's own known weak spots (not yet reviewed by the user): the leviathan's head and back plates, the Tidecaller ship is small next to Coalition ships, the wakes read as soft streaks rather than a spreading V.
- The project was then tabled by the user, with open questions kept for later (ROADMAP).

### Round 5 (2026-12-08): art spike review + open questions
- Art spike: the leviathan, the Tidecaller ship and the carrier "look sick" (great); the destroyer looks good. Loves the crew walking on the ships. "The whole thing looks pretty good." Claude's worries (leviathan head, Tidecaller ship size, wakes) didn't bother the user.
- Bug: the carrier's diagonal runway ran off the deck. Fixed the same day (v1.1: the port sponson now reaches forward under the strip).
- New wishes: different wake patterns per faction; rain sometimes, not always (this softens the survey's "no weather").
- Tidecallers: likes changing depth, beaching ships and deciding where the roads are. Adds a **current push**: a small shove, "not a ton".
- Faction strategy leans: accepted "for now".
- Exploration: the known-chart plan is fine for now, but vision should be **sight-based**: if you're pushed back and lose sight of an area, it goes back under fog of war.
- Neutral monsters: hold off. Add them later to spice up the early game if it needs it.
- Setting seed: a huge asteroid, an ice shell with an ocean inside, smashed into Earth and made much more of it ocean. No story yet; build names and story from this.
- Git: the user asked for a repo at github.com/nathandemoura/navy-rts.

### Round 6 (2026-12-08): skeleton, drones, subs
- Unit-class skeleton accepted "for now". Build the shared base units before the faction-unique ones.
- Drones become the **fourth faction** (moved out of IDEAS).
- Subs: the user can't judge them without an example. Leave the question until a subs toy exists.
- Commandable air: should go to whichever faction is thinnest on identity, or else wait for the fourth faction.
- Connected territory: the user asked what "cut off" means. Claude explained it with an example; no answer yet.
- Answers (same day): commandable air goes to the drones. Connected territory is **rejected**: every node you hold pays you; cutting someone off works because reinforcements must sail out from a base.
- Tidecaller base units: the user liked Claude's ten-slot draft. One change: bell tenders become "beachers" that make nearby water shallow, so subs and big ships can't cross. Likes the spring galleon, and likes that most Tidecaller ships move through shallows thanks to the moon engines.
- Coalition: the user sees it as the most Space Marine faction (basic is fine for now). Hook: the carrier is their mobile base, but only once they build it.
- The user asked for an art spike of every unit. Claude built the recognition chart (all 30 base units, faction wakes, true-scale toggle). The Coalition and Deep rosters in it are Claude's drafts; the Tidecaller super became the "moon ark", whose ability is the Great Ebb.
- Recognition chart v1: "I like them a lot." But at true scale the destroyer, rocket destroyer, battleship and frigate looked alike (all long grey hulls). Agreed fix, built as v2: trimaran frigate, a monitor replaces the rocket destroyer, a broader dark battleship, and escorts lighter / capitals darker.
- Recognition chart v2 → v3: the trimaran looked "a little dopy" (centre hull too pointy, outriggers too far out) and the monitor "derpy". The user liked the monitor's feel but wanted it thinner and longer: "I think you over corrected." v3 makes the trimaran's bow blunter with the outriggers tucked in, and the monitor long and slim, keeping its one big gun.
- v3 → v4: "very nice". Outriggers pulled in further (partly under the deck is fine), and the frigate was bigger than the destroyer, "which is probably wrong". v4 draws the trimaran at 0.8 size so it's shorter than the destroyer. Size rule: frigate < destroyer < battleship.
- The user wants to workshop more classes. Tidecaller mortar barges: from above, an upward mortar with sandbags "just looks like a flower". Options: tilted mortar, mortar battery, catapult barge. The user picked the **catapult** (v5): a brass arm that swings up over its pivot and hurls a glowing tide-charged shell.
- Bug found while checking: the fog weavers' boats were never drawn (only the fog). Fixed in v5.
- Catapult barges: "they look good and this is fun". A white dot hovered over them (the crescent emblem read as a floating ball); removed in v6.
- The user asked for a mock-up of the drone faction with its commandable air unit. Claude drafted the Drone Network roster (v6): skimmer swarm, lancet boats, sonar picket, warden, arsenal barge, ghost UUV, Hornet swarm (commandable air), relay tender, mothership, the Lattice. Matte carbon hulls, signal-blue lights, no crew, hairline wakes. Leans proposed: rush, econ, cheap units you can lose.
- Drone Network draft: "they look good for now". How the drones actually work (relays, going dumb, the commandable swarm) still needs its own workshop.
- First playable toy approved as proposed: Coalition vs Tidecallers, small archipelago, 5–7 nodes, about 4 units a side (line squad, raider, heavy line, artillery), basic AI.
- Cut-off toy v1 built (2026-12-08). Claude's own checks before handing it over: the first damage values sank squads within about 10 s, too fast to make retreat or cut-off calls, so a lethality dial was added (default 0.35; reinforcement boats still take full damage, so the lifeline stays fragile). Six AI-vs-AI games then lasted 4–9 minutes, and boats were sunk on the way out in every game. Each game snowballs from whoever wins the first fight, and the Tidecaller AI currently wins about 5 of 6 against the Coalition AI. Not yet played by the user.

## Cut-off toy, playtest 1 (2026-12-08)
- The user: "the biggest problem is that the AI can run right past me to get to inner points (and I can do the same to them)". Bigger map or slower troops, and suppression matters for exactly this reason. Also wants a **move-attack command**. And: "the catapult barges are sick".
- Cause found: in v1 a slip had commented out suppression-on-hit, so suppression never built at all.
- v2: suppression builds from hits *and* near misses, by weapon (machine guns pin hard, big single guns less, capital ships resist it). It slows the squad continuously and **pins** it (20% speed) at full. Retreat ignores pinning (DoW style). Unit speed dial, default 0.6. Attack-move: A then click, or Alt + right-click; the squad stops to fight anything in range, then carries on. The AI attack-moves, except its raiders.
- Sim check: ebb runners sailing East Reef to West Reef through a strait held by patrol boats and a destroyer got through in 6 s untouched in v1. In v2 they are pinned and sunk.
- Known weak spot: the Coalition AI now beats the Tidecaller AI in 6 of 6 games. The Tidecaller AI leaves its home undefended and only retreats once a squad is nearly dead.
- The user: the AI should only target the next possible points; "it does not make sense for them to run through my contested point to back cap my uncontested point." v3: three lanes (north, strait, south) link the nodes. An AI squad may only target nodes it holds or nodes one lane away from them. The lanes are drawn faintly on the map. Claude forgot to archive v2 before this change (v2 is still the artifact's previous version).
- Asked whether reinforcing is cheaper than buying a new squad: yes, but only about 20% cheaper for the small squads, and sunk boats lose their money. Claude suggested halving the per-boat price.
- The user: ships sometimes get stuck on land, and reinforcing should be **about 50% cheaper for repairs and 30% cheaper for replacements**. v4: a replacement ship costs 70% of its share of a new squad; a full repair costs 50% of a new squad, scaled by the damage, and heals fully. Stuck ships: each ship steered straight at its formation slot and ground against the rock near South Ford; it now paths around when land is in the way. Sim: stuck ship-seconds per game went from 94–192 to 0. v3 archived.
- The user on v4: "it's pretty good though". Only artillery feels crunchy; direct fire needs work. Worry: it is shaping up to feel like a MOBA (good for short matches), but they want a real RTS with base building where positioning matters. Claude offered three ways buildings could fit (below, ROADMAP open question).
- The user's answer on buildings: wants a **bigger map** (everything is too close together), a **home base**, and **sea structures, but not buildable just anywhere**. Forward harbours not picked or rejected yet. They raised **snowballing**: capturing costs nothing, so whoever grabs requisition early wins. In DoW you pay to build on a point, which sets you back for a while. Claude offered anti-snowball options (ROADMAP).
- Snowball fix picked by the user: **(1) pay to build a post on a node, (2) victory beacons separate from resource nodes, (4) diminishing returns.** Upkeep not picked. Sea structures: yes, but not buildable anywhere. Home base: yes.
- Mid-build the user asked for **a list of the units under their command with their health, in a sidebar that can be hidden and shown**.
- v5 built: map 2800x1750 (about 3x the area), rotationally symmetric, 10 nodes and 3 beacons, camera (two-finger pan, pinch zoom, arrow keys, minimap). Posts: 120, 16 s to build, only while a friendly squad stays and no enemy is there; a finished post pays in full and has a small machine gun; an enemy post must be destroyed before the node can be taken. Income: 2 base, unposted nodes 0.3, posts 1.3 each with every extra one paying 18% less. Only beacons drain tickets. Fleet sidebar (Tab). v4 archived. Sim, four AI-vs-AI games: 10.5–15 minutes, incomes close all game, wins split 3 to 1, two games ended with the winner on under 25 tickets. Before v5 games were decided by the first fight.
- The user asked when to remake it in Godot (answer pending in chat).

## Cut-off toy v5, playtest (2026-12-08)
- "It's actually pretty fun", but there are **still not many chances to cut people off**. Likes the bigger map. Doesn't think it needs this many points, but doesn't hate it.
- The event log covered part of the screen and couldn't be closed. v5.1: messages clear after 6 s; L or a Log button shows the full history. v5 archived.
- Claude offered ways to make cut-offs happen more often (ROADMAP).
- The user: building a post felt weird. They want to build it like a unit from the build bar, then click it onto a node or drag and drop it. Also: "this is fun, we need to make a building roadmap". v5.2: Post is on the build bar (5 or B; click then click a node, or drag onto it; ghost and highlighted nodes). Posts now build on their own and pause while enemies are near (Claude's change, so placement from the bar makes sense; can be reverted). AI-vs-AI games got a bit shorter and more one-sided (8–10.5 min). Building roadmap drafted in ROADMAP.
- The user asked how the AI decides; Claude explained it in chat, including its weak spots (it counts enemies in fog when picking goals, ignores lifelines, has no army-level plan).
- Box-select was broken in v5.2: Claude's mid-line comment swallowed the selection code (same slip as v1's suppression bug). Fixed in v5.3, checked in the browser; Claude scanned the file for other swallowed lines (none).
- The user meant a roadmap for building the **whole game** (buildings matter too). Claude drafted phases 0–6 with yes/no exit tests in ROADMAP.
- The user asked whether bigger ships could go into the toy now or wait for Godot.
- The user: ships being shot from out of range should move into range, and there should be a **sight range and a firing range**, so ships that can see an enemy but can't reach it close in instead of sitting there. v5.4: idle squads auto-engage (close on enemies they can see but can't reach, or on whoever is shooting them, even from fog), with a 600 px leash from where they were left, and they sail back afterwards. Squads under a move order obey it. Selected squads show firing range (orange ring) and sight (dashed ring). Sim checks: patrol boats close from 195 to 140 px (range 160); an idle destroyer shelled from fog closes in and hits the catapults; the leash holds. v5.3 archived. Also stopped clicking the map from scrolling the page (a possible cause of a failed first drag).
- The user: put the range rings on a toggle (v5.5: G or the Ranges button, off by default), and wants to **watch an AI-vs-AI game** (v5.5: "Watch AI vs AI" under the dials; fog off, whole map in view, no orders). Top bar no longer wraps. While testing Claude suspected a first-drag bug; it was the test clicking just outside the map. v5.4 archived. The user then put the project down for a bit.
- The user noticed the sight-to-range rule makes boats give chase, and isn't sure they always want that: maybe ships only move in when they are being shot. v5.6: by default idle squads close in only when shot (on the shooter); an "Auto-chase seen enemies" dial (off by default) brings back chasing anything they can see. Sim: patrol boats that can see skiffs out of range now stay put; a destroyer shelled from fog still closes in. v5.5 archived.
- The user: hide the log unless they expressly click the show button. v5.7: the log stays hidden until opened (L or Log). v5.6 archived. Committed and pushed at the user's request.
