# Naval RTS: roadmap

## ▶ Next step: the user plays cut-off toy v5.5, then answers these
Built since v5: posts placed from the build bar, idle squads close to firing range, range rings (G), the self-clearing log (L), Watch AI vs AI. Waiting on the user:
1. Add the **battleship and carrier** to the toy (Claude recommends it; the carrier as a mobile harbour)?
2. Does the **game roadmap** and **building roadmap** below need changes? Then: more chances to cut people off (open question 0), crunchier direct fire, and when to move to Godot.

## Building roadmap (draft, proposed 2026-12-08: the user picks and reorders)
Buildings come in four kinds, shared by all factions like the unit skeleton:
- **Home base:** the harbour (reinforcements, retreat, defence gun; built), then production buildings that unlock unit types (shipyard, drydock for heavies, foundry for artillery) and a tech building for army-wide tiers. A few defences (shore battery, harbour boom).
- **Node posts:** built ✓ (placed from the build bar). Later upgrades: a heavier gun, a lighthouse for wide sight.
- **Sea structures** on marked spots only (Claude suggests shoals next to your posts): gun platform, boom or net (blocks small craft), minefield, sonar buoy (with subs).
- **Forward harbour** (undecided): a second place to reinforce and retreat to, and a big cut-off target.

Steps, each a toy round with one question:
1. Place buildings from the build bar ✓ (v5.2).
2. **Home base v1:** two production buildings and one tech tier. Does choosing a build order make it feel like an RTS rather than a MOBA?
3. **Sea structures:** gun platform and boom on marked shoals. Does shaping the water create more chances to cut people off?
4. **Forward harbour:** yes or no, decided by a toy.
5. **Faction twists** (workshop): Coalition builds a full base and the carrier is a mobile harbour; Tidecallers grow a floating city and the tide temple sets depth; The Deep grows reef-nests; the drones build a relay network.
Then move to Godot (Phase 2).

## Game roadmap (draft, proposed 2026-12-08: the user reshapes it)
Each phase ends with a yes/no test. Buildings run through phases 1 and 3 (see the building roadmap above).
- **Phase 0, workshop** ✓: survey, look-dev, art spike, factions and base units.
- **Phase 1, browser toys** ← here. The cut-off toy grows a little more (home base v1, sea structures, maybe forward harbours, crunchier fire), plus small one-question toys: subs and sonar, tide control, drone relays.
  *Done when:* the core loop is fun against a basic AI in the browser, and each faction's gimmick has been tried once.
- **Phase 2, Godot foundation:** port the toy's simulation to Godot 4.6 as a deterministic fixed-step sim (for replays and multiplayer later), with the same map, camera, selection, fog, minimap and fleet list.
  *Done when:* the Godot build plays like the toy (bot-vs-bot results roughly match) and runs smoothly with 15 squads a side.
- **Phase 3, skirmish vertical slice:** one polished map; Coalition vs Tidecallers with all ten base units each; home base, tech tiers, sea structures; first sound pass; a real AI (influence maps, utility scoring, difficulty levels).
  *Done when:* a friend plays a 10–15 minute match against the AI and wants a rematch.
- **Phase 4, all factions:** The Deep, then the drones; subs; a second map; balance from headless bot tournaments.
  *Done when:* all four factions are playable and none wins more than about 60% of bot games.
- **Phase 5, campaign:** story and names grown from the ice-asteroid seed; missions built from skirmish pieces.
  *Done when:* the first act plays start to finish.
- **Phase 6, release:** menus, settings, saves and replays, tutorial, more maps, Mac build first. Multiplayer after release (the deterministic sim makes it possible).

## Open questions for the user
Bring these up when the user asks what's next. Clear each one once it's answered.
0. **More chances to cut people off** (asked 2026-12-08, v5 playtest): options are supply tenders that ferry ammo and repairs all game, tighter channels, slower and bigger reinforcement convoys you can spot, and squads that retreat to the nearest friendly post. The user also finds the 13 points a bit many.
0. **Building roadmap** (draft above): the user to pick and reorder. Also to do: make direct fire feel crunchier.
1. **Drone mechanics** (look accepted for now): workshop how relays, going dumb and the commandable Hornet swarm actually play. Probably a toy of its own, after the cut-off toy.
2. **Chart touch-ups:** the user wants to workshop The Deep's **carapace** and **bile siphon** (asked 2026-12-08). Claude's own list: gliding rays, leviathan, bell tender (tiny inside its ring).
3. **UI layout:** keep the minimap and portrait. What else should sit where (build menu, resources, beacons, alerts)?
4. **Names and story:** working title, faction names and why everyone fights over these islands, grown from the ice-asteroid seed (DESIGN_NOTES "Setting").
5. **CS master's:** which system do you want to own (influence maps, cut-point detection on the node graph, utility AI personalities, bot tournaments in CI)?
6. **Subs:** the user can't judge them on paper. Revisit once a subs toy exists (Phase 1).
