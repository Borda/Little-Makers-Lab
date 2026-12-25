# 🏠 Tiled roof

Which way should roof tiles overlap to keep the paper underneath dry? This card for ages 7–12 tests the direction of a joint. The [paper bridge](../paper-bridge/) tests load capacity. Here the strips stay the same shape and the child looks for a wet patch.

## 💧 Family trial

Use a rimmed tray on a stable indoor table. Measure and cut two smooth, unbroken 12 × 8 cm foil strips and six dry 6 × 6 cm paper towel squares. Ask an adult to steady the tray. The child presses both tiles with one finger at the near end of the joint, 6 cm from the water path. Follow the [family water guidance](../../guide/langs/en.md) and [HSE advice on spills](https://www.hse.gov.uk/cleaning/topics/slips.htm). Stop and dry spills immediately.

1. Prop up the same short end of the tray with a 6 cm block. Set the 12 cm edges across the slope. Centre the joint over one paper square. Predict which arrangement will keep it dry.
2. In each of three rounds, try the uphill tile over the downhill one (A) and underneath it (B). Keep a 2 cm overlap, the same slope and the same dropper. A slowly tipped teaspoon is an alternative if it delivers separate drops. Use one tool throughout.
3. Place ten drops on one spot at the centreline, 3 cm downhill from the top of the roof. Ten seconds after the last drop, press a napkin on the wet foil without rubbing. Then hold both tiles at the joint and lift them together. Record wet or dry. Wipe both faces of the foil and the tray and replace the paper for every test.
4. Count dry squares for each arrangement. If the drops stop short of the joint or miss it, the tiles slip or water enters from the sides, reset and repeat with fresh paper. Identical results are possible. For the optional 3 cm overlap, centre the new joint and test both layer orders with two more papers and 20 more drops.

Two faults have their own pictures. When the tiles slide apart, lay them again and hold the end of the joint. When the water runs off sideways, centre the block and smooth the foil. The finger hold replaces an adult holding the tiles. It has not been tried with real foil.

The March 2025 draft of the [2024 Residential Code of New York State](https://dos.ny.gov/system/files/documents/2025/03/2024-rcnys-compressed.pdf) calls this overlap “shingle fashion”. The uphill tile covers the upper edge of the downhill tile so that water runs across the joint. The foil, paper indicator, dimensions, drop count and timing are our own tabletop design. Creases, surface wetting and drop size may affect the result.

## 📐 Geometry

The [model](scripts/roof_tiles.py) uses [centimetres](dimensions.yaml). Running `make model roof-tiles` passed the tray and block contact checks with a 6 cm support. Both layer orders passed at 2 cm and 3 cm overlaps. The two 12 × 8 cm tiles clear the rim on the 22 × 15 cm tray. The joint lies within the 6 × 6 cm paper. The drop site is 3 cm above the start of the overlap for the main trial and 2 cm above it for the challenge.

The saved scene shows A at 2 cm. Foil thickness and shading aid visibility. The model checks flat layers at the joint and ignores sag elsewhere. Blue drops mark the target. Water flow, physical assembly, print and child trials remain unverified.

## 🧰 Planning estimates

Allow 25 minutes, about CZK 5–15 for foil, paper and water, and no new tools if a tray, block or box, ruler, scissors and dropper or spoon are available to share. These are estimates for household reuse. No purchases or timed trials have been recorded.

## 🔬 Checked science

- Laying the uphill tile over the downhill tile helps water drain off the roof and keeps it from entering the joint. The foil tiles model the direction of the overlap.[^1]
- Spilled water must be cleaned up at once and the floor left dry, because wet floors cause slips.[^2]

## 📝 Changelog

- **v3.1** — Clarify the supplies, step 1 and building steps 2 and 3. Correct the English wording of the adult help and step 4.
- **v3.0** — Add a simpler start and a link to *Tent roof*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Tiled roof* and revise the trial instructions.
- **v1.1** — Document overlapping roof layers using the New York residential code draft.
- **v1.1** — Add a dry napkin for drops, reword the wet-paper steps and extend the overlap reason.
- **v1.0** — Introduce *Tiled roof* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 2024 Residential Code of New York State, March 2025 draft, Chapter 2, Shingle Fashion, International Code Council and New York State Department of State. <https://dos.ny.gov/system/files/documents/2025/03/2024-rcnys-compressed.pdf>. "upper layers of material are placed overlapping lower layers of material to provide drainage and protect against water intrusion" Fetched 2026-12-15.

[^2]: Slips and trips, Health and Safety Executive. <https://www.hse.gov.uk/cleaning/topics/slips.htm>. "Ensure spillages are cleaned up immediately and the floor is left dry." Fetched 2026-12-15.
