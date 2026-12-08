# Naval RTS: roadmap

## ▶ Next step: workshop the factions' units
The art direction is settled (Ink and Iron; the user signed off on the art spike on 2026-12-08). Next is a design talk with the user, not building:
1. Unit-class skeleton ✓ (ten shared slots, agreed for now).
2. Fill the ten base slots for each faction ✓ (all three, first pass, drawn in the recognition chart). Faction-unique niche units come later. Faction-unique niche units come after the base set.
3. Then build the **first playable toy**: a small archipelago, two factions, a basic AI, no neutral monsters. One question: **"Is cutting someone off at sea fun?"** (depth, island cover, power nodes, suppression, reinforcements that must sail out from a base, sight-based fog).

## Phases
- **Phase 0, workshop:** survey ✓, look-dev ✓, art spike ✓, factions and units ← here.
- **Phase 1, toys:** browser toys, one question each (cut-off fun; supply tenders with painted routes; subs and sonar; tide control).
- **Phase 2, Godot skirmish:** milestones with yes/no exit tests, written when Phase 1 ends.
- Later: campaign, then release content.

## Open questions for the user
Bring these up when the user asks what's next. Clear each one once it's answered.
1. **Drone mechanics** (look accepted for now): workshop how relays, going dumb and the commandable Hornet swarm actually play. Probably a toy of its own, after the cut-off toy.
2. **Chart touch-ups** (optional): gliding rays, leviathan, bell tender (tiny inside its ring).
3. **UI layout:** keep the minimap and portrait. What else should sit where (build menu, resources, beacons, alerts)?
4. **Names and story:** working title, faction names and why everyone fights over these islands, grown from the ice-asteroid seed (DESIGN_NOTES "Setting").
5. **CS master's:** which system do you want to own (influence maps, cut-point detection on the node graph, utility AI personalities, bot tournaments in CI)?
6. **Subs:** the user can't judge them on paper. Revisit once a subs toy exists (Phase 1).
