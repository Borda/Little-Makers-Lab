# 🏖️ Foundation on sand

Test how wide a foundation needs to be to leave a shallow print. The tower is a pot of rice on one block leg. Change only the square under the leg. Keep the tower, sand from the same batch, fill depth, levelling method, test position and time fixed.

## 🧪 Family trial

On a level indoor table, fill the tray with 4 cm of clean, dry, loose play sand. An adult checks the sand and the lid. Stop if the sand gives off dust or if the tower leans. Wash hands after play.

1. Fill a low 250 ml pot with rice and close it. Tape a 2 × 2 × 2 cm toy block to the middle of the bottom as a leg. The child draws squares with sides of 3 and 6 cm and a measuring strip of 8 × 1 cm on one piece of stiff card, and an adult cuts them out.
2. Lower the tower straight onto the middle of the loose, level sand. Let go and keep both hands close without pressing. Wait 10 seconds, then lift straight up. If the tower leans, stop that trial, centre the leg and level the sand again.
3. Lay a ruler of up to 20 cm across undisturbed sand on both sides of the print. A 30 cm ruler would rest on the tray rim, 1 cm above the sand, and add that height to every reading. Stand the card strip lightly in the middle of the print and mark it at the lower edge of the ruler. Measure from the end of the strip to the mark. If there is no visible print, record 0 mm.
4. Loosen the full sand layer and level it. Test the bare leg first, then the 3 cm square and the 6 cm square.

The leg keeps the pot clear of the sand. Without it, a print deeper than the card would let the bottom of the pot carry the load, and the smallest base would no longer be tested. The strip fits a 2 cm wide print and avoids the blank margin at the end of many rulers.

If the bare leg sinks until the pot touches the sand, remove half the rice and repeat all three bases with the lighter tower.

Estimated additional spending is CZK 0 with clean play sand already on hand, reused card and borrowed tools. Rice can go back into the kitchen if it stays sealed and clean.

## 📐 Geometry

The [model](scripts/sand_foundation.py) checks the bare leg and both squares from the [dimensions](dimensions.yaml) against the same 4 cm sand layer and the same pot. The pot holds 251 ml when full. The bases measure 4, 9 and 36 cm² and keep 7, 6.5 and 5 cm to the closer tray edge. A 24 × 16 cm tray holds 1.536 l at 4 cm depth. The opening view shows the tower on the 3 cm square before it settles.

The slight weight difference between the bases remains in this comparison. Sand moisture, packing, a tilted tower and grains sliding into the print can change the depth. Geometry is checked. Physical settlement, stability on the narrow leg, repeatability, printing and child testing need trials.

## 💡 Sources

- [Pressure under footings, OhioLINK thesis, section 2.1, PDF page 19](https://etd.ohiolink.edu/acprod/odb_etd/etd/r/1501/10?clear=10&p10_accession_num=ohiou1179259867) defines contact pressure as force per unit area. This trial changes the contact area at approximately constant load.
- [Jill Meranda’s analysis of spread footings, section 4.2](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=ohiou1132692323&disposition=inline) discusses how pressure varies across the base. Use card stiff enough to remain flat under the pot.
- [CDC, How to Safely Visit Oceans, Lakes, and Rivers](https://www.cdc.gov/healthy-swimming/safety/how-to-safely-visit-oceans-lakes-and-rivers.html) recommends keeping sand away from mouths and washing hands after playing in sand.

## 🔬 Checked science

- Pressure is force divided by area, and for a footing it is the contact force per unit area along its base.[^1][^2]
- The pressure near the edge of a footing on sand can depend on how stiff the footing is.[^6]
- A larger contact area gives less pressure for the same weight, as with snowshoes on snow.[^3] The source treats snow loosely; the card measures sand, where a stiff base and the sand's packing also matter. The heel and whole foot in the sandpit are a test for the child, not a sourced result.
- Keep sand away from mouths and wash hands after playing in sand.[^4]
- Airborne dust can be inhaled.[^5] The activity uses visible dust as a practical cue to stop and avoid exposure. The source gives general inhalation guidance.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Stool on a bump*. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Foundation on sand* and revise the trial instructions.
- **v1.1** — Clarify how footing stiffness affects pressure on sand.
- Source the dust inhalation precaution.
- **v1.1** — Link to the OhioLINK thesis record and identify the contact pressure definition on PDF page 19.
- **v1.1** — Add checked-science sources and replace the sand-safety link with CDC handwashing guidance.
- **v1.0** — Reuse shared 3D helpers for world-space bounding-box measurements.
- **v1.0** — Introduce *Foundation on sand* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Pressure under Footings (section 2.1, PDF page 19), Ohio University thesis via OhioLINK. <https://etd.ohiolink.edu/acprod/odb_etd/etd/r/1501/10?clear=10&p10_accession_num=ohiou1179259867>. "This is the contact force per unit area along the bottom of the footing." Fetched 2026-12-15.

[^2]: AstrOlympics, Pressure, Chandra X-ray Center. <https://chandra.cfa.harvard.edu/astrolympics/summer/pressure.html>. “pressure is defined as the amount of force over a given area” Fetched 2026-12-20.

[^6]: Analysis of Spread Footing Foundations as a Highway Bridge Alternative, Jill L. Meranda, Ohio University, section 4.2, p. 54. <https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=ohiou1132692323&disposition=inline>. “Contact pressure beneath the footing’s edge is theoretically equal to zero if the footing is very flexible” Fetched 2026-12-20.

[^3]: AstrOlympics, Pressure, Chandra X-ray Center. <https://chandra.cfa.harvard.edu/astrolympics/summer/pressure.html>. “has decreased the amount of pressure on the snow” Fetched 2026-12-20.

[^4]: How to Safely Visit Oceans, Lakes, and Rivers, Centers for Disease Control and Prevention. <https://www.cdc.gov/healthy-swimming/safety/how-to-safely-visit-oceans-lakes-and-rivers.html>. "Wash your hands for 20 seconds before eating food, especially if you have been playing in or touching sand." Fetched 2026-12-15.

[^5]: Exposure Assessment Tools by Routes, Inhalation, U.S. Environmental Protection Agency. <https://www.epa.gov/expobox/exposure-assessment-tools-routes-inhalation>. "Inhalation exposure can result from breathing air that is contaminated with particulate matter (e.g., dust)" Fetched 2026-12-16.
