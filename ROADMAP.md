# Naval RTS: roadmap

## ▶ Next step: workshop the factions' units
The art direction is settled (Ink and Iron; the user signed off on the art spike on 2026-12-08). Next is a design talk with the user, not building:
1. Agree the unit-class skeleton (or replace it).
2. Fill each faction's units, starting with the Tidecallers (depth change, beaching, a small current push), then the Coalition and The Deep. Leave room for niche units unique to each faction.
3. Then build the **first playable toy**: a small archipelago, two factions, a basic AI, no neutral monsters. One question: **"Is cutting someone off at sea fun?"** (depth, island cover, connected-territory nodes, suppression, physical reinforcement, sight-based fog).

## Phases
- **Phase 0, workshop:** survey ✓, look-dev ✓, art spike ✓, factions and units ← here.
- **Phase 1, toys:** browser toys, one question each (cut-off fun; supply tenders with painted routes; subs and sonar; tide control).
- **Phase 2, Godot skirmish:** milestones with yes/no exit tests, written when Phase 1 ends.
- Later: campaign, then release content.

## Open questions for the user
Bring these up when the user asks what's next. Clear each one once it's answered.
1. **Unit-class skeleton:** keep the ten slots, or add or cut some?
2. **UI layout:** keep the minimap and portrait. What else should sit where (build menu, resources, beacons, alerts)?
3. **Connected territory:** make it a hard rule (cut-off nodes stop paying)?
4. **Subs:** still the weakest part. Does the interdiction role plus fuzzy contacts and noise fix them?
5. **Commandable air:** which faction gets the one commandable air class?
6. **Drones:** shelved. Is there a place for them later (a fourth faction, or a Coalition unit)?
7. **Names and story:** working title, faction names and why everyone fights over these islands, grown from the ice-asteroid seed (DESIGN_NOTES "Setting").
8. **CS master's:** which system do you want to own (influence maps, cut-point detection on the node graph, utility AI personalities, bot tournaments in CI)?
