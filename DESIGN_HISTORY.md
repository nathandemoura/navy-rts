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
