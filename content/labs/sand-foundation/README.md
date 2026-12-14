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

- [Pressure under footings, OhioLINK thesis, section 2.1](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=ohiou1179259867&disposition=inline#page=19) defines contact pressure as force per unit area. This trial changes the contact area at approximately constant load.
- [The influence of foundation stiffness on surface strip foundations on sand](https://www.scielo.org.za/scielo.php?pid=S1021-20192017000200003&script=sci_arttext) shows that the local pressure in sand can also depend on the footing's stiffness. Use card stiff enough to remain flat under the pot.
- [Peel Region Public Health](https://www.peelregion.ca/business/early-years-child-care-providers/infection-prevention-control/preventing-illnesses-child-care) recommends handwashing after indoor sand play. [Australian NHMRC guidance on sandpits](https://www.nhmrc.gov.au/about-us/publications/staying-healthy-guidelines/healthy-environment) covers keeping sand clean.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for world-space bounding-box measurements.
- **v1.0** — Introduce *Foundation on sand* with Czech and English instructions, printable illustrations and a 3D assembly model.
