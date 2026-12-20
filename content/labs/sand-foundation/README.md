# 🏖️ Foundation on sand

Test how wide a foundation needs to be to leave a shallow print. Change only the width of the square base. Keep the tower, sand from the same batch, fill depth, levelling method, test position and time fixed.

## 🧪 Family trial

On a level indoor table, fill the tray with 4 cm of clean, loose play sand. An adult checks the sand and closes the lid. Stop if the sand gives off dust or if the pot leans. Wash hands after play.

1. Cut squares with sides of 2, 4 and 6 cm from the same piece of stiff card. Fill a 250 ml flat-bottom plastic pot with rice. Tape each square in turn to the centre of the bottom with tape folded adhesive side out, inside the edge of even the smallest square.
2. Lower the tower straight onto the centre of the loose, level sand. Let go without pressing. Wait 10 seconds, then lift straight up. If the pot leans, stop that trial and reset the sand.
3. Lay a ruler across undisturbed sand on both sides of the print. Stand a second ruler in the centre of the print so its zero end just touches the bottom. Read the depth at the lower edge of the first ruler. If there is no measurable print, record 0 mm. Loosen the full sand layer before levelling it again with the ruler, then test the next square.

Estimated additional spending is CZK 0 with clean play sand already on hand, reused card and borrowed tools. Rice can go back into the kitchen if it stays sealed and clean.

## 📐 Geometry

The [model](scripts/sand_foundation.py) checks the three [bases](dimensions.yaml) against the same 4 cm sand layer and the same aluminium-lidded plastic pot. The unchanged central position leaves 5 cm to the closer tray edge even with the 6 cm base. A 24 × 16 cm tray holds 1.536 l at 4 cm depth. The starting footprints are 4, 16 and 36 cm², so doubling the width quadruples the area. The middle base is saved in the opening view.

The slight weight difference among cardboard bases remains in this comparison. Sand moisture, packing, a tilted pot and crumbling during lifting can change the depth. Geometry is checked. Physical settlement, repeatability, printing and child testing need trials.

## 💡 Sources

- [Pressure under footings, OhioLINK thesis, section 2.1, PDF page 19](https://etd.ohiolink.edu/acprod/odb_etd/etd/r/1501/10?clear=10&p10_accession_num=ohiou1179259867) defines contact pressure as force per unit area. This trial changes the contact area at approximately constant load.
- [Jill Meranda’s analysis of spread footings, section 4.2](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=ohiou1132692323&disposition=inline) discusses how pressure varies across the base. Use card stiff enough to remain flat under the pot.
- [CDC, How to Safely Visit Oceans, Lakes, and Rivers](https://www.cdc.gov/healthy-swimming/safety/how-to-safely-visit-oceans-lakes-and-rivers.html) recommends keeping sand away from mouths and washing hands after playing in sand.

## 🔬 Checked science

- Pressure is force divided by area, and for a footing it is the contact force per unit area along its base.[^1][^2]
- The pressure near the edge of a footing on sand can depend on how stiff the footing is.[^6]
- A larger contact area gives less pressure for the same weight, which is why snowshoes keep a walker from sinking.[^3] The source treats snow loosely; the card measures sand, where a stiff base and the sand's packing also matter.
- Keep sand away from mouths and wash hands after playing in sand.[^4]
- Airborne dust can be inhaled.[^5] The activity uses visible dust as a practical cue to stop and avoid exposure. The source gives general inhalation guidance.

## 📝 Changelog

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
