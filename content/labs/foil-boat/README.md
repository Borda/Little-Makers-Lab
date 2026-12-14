# ⛵ Aluminium foil boat

How does the width of a square hull affect the number of blocks it can carry before water comes over the rim? [NOAA’s boat activity](https://www.noaa.gov/office-education/outreach-communication/hands-on-science-activities/build-a-boat) explains the upward force from displaced water. [Science Buddies](https://www.sciencebuddies.org/stem-activities/aluminum-foil-boats-float) compares foil boats with coins. Here the child keeps the side height constant, stacks wooden cubes and stops at the first water inside. The [raft rudder](../raft-rudder/README.md) explores steering instead.

## 🧪 Family trial

1. Have an adult cut 8, 10 and 12 cm squares from the same roll. Turn up a 1 cm strip on each edge. Pinch the excess foil into triangular flaps and flatten them against the outer walls. Leave the corners uncut.
2. On a stable indoor table, fill a deep plastic basin with 3 cm of water. Supervise throughout, stop to wipe spills and empty the basin immediately afterwards. See the [CPSC guidance on containers of water](https://www.cpsc.gov/s3fs-public/210.pdf#page=2) and the [family water precautions](../../guide/langs/en.md).
3. Predict a block count for each base. Float each empty boat in still water away from the walls. Remake a leaking hull. Stack the same dry wooden cubes in the centre one at a time, waiting three seconds after each. Record the last count with a dry interior. Write zero if the first cube lets water in. If six stay dry, record at least six.
4. Dry the blocks and let the water settle before the next boat. Repeat a spoiled trial if a block slips or the boat touches the basin. Note if the boat tips before it fills. Compare the counts with the predictions. A taller stack can affect stability, and the wider boats also use slightly more foil.

Plan for ages 7–12 and about 25 minutes with adult help. Allow under CZK 50 for foil and tap water with borrowed tools, a plastic basin and matching blocks from an existing set. These are estimates with no recorded purchases.

## 📐 Model

The [Blender script](scripts/foil_boat.py) checked all three [square sizes](dimensions.yaml) with a 4 cm cube centred in contact with each base. The measured base widths were 6, 8 and 10 cm with 1 cm sides. The opening shows the 8 cm base in an illustrative 22 × 16 × 5 cm molded plastic basin. With an assumed 0.5 cm draft, each bottom cleared the basin floor by 2.5 cm.

The model treats the foil as a thin surface and shows the outside of each corner pleat. Waterline and pose are illustrative. Leaks, stability, load capacity, printed readability and child use await physical trials.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Aluminium foil boat* with Czech and English instructions, printable illustrations and a 3D assembly model.
