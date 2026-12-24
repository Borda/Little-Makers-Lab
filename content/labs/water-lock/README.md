# 🛥️ Canal lock

How high will the left boat rise as the lock fills, and when does it draw level with the right one? The [National Park Service](https://www.nps.gov/articles/000/the-power-of-water-transportation.htm) explains how filling a lock raises a boat and when the upper gates can open. Here the child pours water into the left cup instead of opening a sluice. The right cup represents the upper canal. The model compares heights using two separate cups and has no gates or passage. When the rims line up, the child calls for the gates to open and moves the boat across by hand. The cups stay separate, unlike the [connected vessels](../connected-vessels/README.md), which come next. The [foil boat](../foil-boat/README.md) tests load capacity.

## 🧪 Family trial

1. Set two clear plastic cups on a level indoor table. Choose two matching, clean, empty bottle caps without loose rings. Stick an 8 cm strip of paper tape upright on the front of each cup. Stand the ruler on the table beside it and mark 2, 4 and 6 cm on the left cup and 6 cm on the right.
2. The child scoops cold water from a large bowl with a small cup and pours it, a little at a time, and stops at the 2 cm mark on the left and the 6 cm mark on the right. An adult stays at the table. Float both caps open side up. Draw a guess for the left boat into the three pictures on the card.
3. At eye level, read each cap’s upper edge from the table once the water settles. Record both heights in millimetres. Raise only the left water level to 4 cm, then 6 cm, repeating both readings. If a cap leans on the wall, push it gently to the middle. Empty and dry a flooded cap before repeating the reading.
4. Compare the heights with the guess. Compare the two rises of the left boat. For the older challenge, choose another canal level of at most 7 cm and predict the rim height first.

The same ruler sets the marks and reads the rims, so a gap before its zero shifts both readings equally. A floating cap raises the water only slightly. A 3 g cap pushes aside about 3 ml, or 0.6 mm in a cup 8 cm across, which is less than a child can read reliably. The marks can therefore be filled before the caps go in.

The child pours small amounts of cold water from a light cup, so no adult has to pour. A younger helper names the boats and calls out at every mark.

Keep small caps away from children under three. An adult should stay with the experiment, wipe spills at once and empty the cups promptly. See the [CPSC advice on small parts](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs), [water containers at home](https://www.cpsc.gov/s3fs-public/5013.pdf) and [family precautions](../../guide/langs/en.md).

Allow about 20 minutes for ages 7–12. Estimate under CZK 10 for tap water and tape with reused caps, borrowing the cups, bowl, ruler, pen and sponge. The base route takes about 560 ml of water and the 7 cm challenge about 660 ml. No purchases recorded.

## 📐 Geometry

The [model](scripts/water_lock.py) uses the [dimensions](dimensions.yaml) in centimetres. The cups measure 8 cm across and 9 cm tall, with 1.5 cm between them. Each centred 3 cm cap has 2.38 cm of side clearance. With an assumed 0.25 cm draft, `make model water-lock` measured left rims at 2.95, 4.95 and 6.95 cm. The right rim stayed at 6.95 cm. The tapes run from 0.1 to 8.1 cm above the table, with marks at 2, 4 and 6 cm on the left cup and at 6 cm on the right. The opening shows the first stage, before the lock is filled.

These are static placements. The model leaves out threads and surface tension. Actual draft, drift, reading accuracy, printed legibility and child use await physical trials.

## 🔬 Checked science

- In a real lock, admitted water raises a floating boat along with the water level.[^1]
- The upper gates can open for the boat to pass when the level in the chamber matches the upstream level.[^2]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Connected vessels*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Canal lock* and revise the trial heading.
- **v1.1** — Set water levels with both caps afloat and wait for settling before each height comparison.
- **v1.0** — Introduce *Canal lock* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The Power of Water: Transportation, National Park Service. <https://www.nps.gov/articles/000/the-power-of-water-transportation.htm>. "raise the boat" Fetched 2026-12-20.

[^2]: The Power of Water: Transportation, National Park Service. <https://www.nps.gov/articles/000/the-power-of-water-transportation.htm>. "the water levels, and therefore the water pressure, are equal on either side of the gates, the doors can open." Fetched 2026-12-20.
