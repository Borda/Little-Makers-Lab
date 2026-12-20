# 🛥️ Canal lock

When will the two boats reach the same height? The [National Park Service](https://www.nps.gov/articles/000/the-power-of-water-transportation.htm) explains how filling a lock raises a boat and when the upper gates can open. Here an adult pours water into the left cup instead of opening a sluice. The right cup represents the upper canal. The model compares heights using two separate cups and has no gates or passage. The cups stay separate, unlike the [connected vessels](../connected-vessels/README.md). The [foil boat](../foil-boat/README.md) tests load capacity.

## 🧪 Family trial

1. Set two clear plastic cups on a level indoor table. Choose two matching, clean, empty bottle caps without loose rings. Predict which left water level will bring the two rims into line.
2. Have an adult pour slowly down the inside wall while the child checks the levels against a ruler held upright outside each cup. Align zero with the tabletop. Start at 2 cm on the left and 6 cm on the right. Float both caps open side up. Check the levels again with the caps in place.
3. At eye level, read each cap’s upper edge from the same zero once the water settles. Record both heights in centimetres. Raise only the left water level to 4 cm, then 6 cm, repeating both readings. If a cap sticks to the wall, free it gently. Empty and dry a flooded cap before repeating the reading.
4. Compare the height differences with the prediction. For the extension, start again with 5 cm in the right cup and stop when the rims line up.

Keep small caps away from children under three. An adult should stay with the experiment, stop to wipe spills and empty the cups promptly. See the [CPSC advice on small parts](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs), [water containers at home](https://www.cpsc.gov/s3fs-public/5013.pdf) and [family precautions](../../guide/langs/en.md).

Allow about 20 minutes for ages 7–12. Estimate under CZK 10 for tap water with reused caps and a bottle, borrowing the cups and ruler. No purchases recorded.

## 📐 Geometry

The [model](scripts/water_lock.py) uses the [dimensions](dimensions.yaml) in centimetres. The cups measure 8 cm across and 9 cm tall, with 1.5 cm between them. Each centred 3 cm cap has 2.38 cm of side clearance. With an assumed 0.25 cm draft, `make model water-lock` measured left rims at 2.95, 4.95 and 6.95 cm. The right rim stayed at 6.95 cm. The opening shows the middle stage.

These are static placements. The model leaves out threads and surface tension. Actual draft, drift, reading accuracy, printed legibility and child use await physical trials.

## 🔬 Checked science

- In a real lock, admitted water raises a floating boat along with the water level.[^1]
- The upper gates can open for the boat to pass when the level in the chamber matches the upstream level.[^2]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Canal lock* and revise the trial heading.
- **v1.1** — Set water levels with both caps afloat and wait for settling before each height comparison.
- **v1.0** — Introduce *Canal lock* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The Power of Water: Transportation, National Park Service. <https://www.nps.gov/articles/000/the-power-of-water-transportation.htm>. "raise the boat" Fetched 2026-12-20.

[^2]: The Power of Water: Transportation, National Park Service. <https://www.nps.gov/articles/000/the-power-of-water-transportation.htm>. "the water levels, and therefore the water pressure, are equal on either side of the gates, the doors can open." Fetched 2026-12-20.
