# ⛵ Aluminium foil boat

How does the width of a square hull affect the number of blocks it can carry before water comes over the rim? [NOAA’s boat activity](https://www.noaa.gov/office-education/outreach-communication/hands-on-science-activities/build-a-boat) explains the upward force from displaced water and tests foil boats with small weights such as pennies. Here the child keeps the side height constant, stacks wooden cubes and stops at the first water inside. The [raft rudder](../raft-rudder/README.md) explores steering instead.

## 🧪 Family trial

1. Have an adult cut 8, 10 and 12 cm squares from the same roll. Turn up a 1 cm strip on each edge. Pinch the excess foil into triangular flaps and flatten them against the outer walls. Leave the corners uncut.
2. On a stable indoor table, fill a deep plastic basin with 3 cm of water. Supervise throughout, stop to wipe spills and empty the basin immediately afterwards. See the [CPSC guidance on containers of water](https://www.cpsc.gov/s3fs-public/210.pdf#page=2) and the [family water precautions](../../guide/langs/en.md).
3. Predict a block count for each base. Float each empty boat in still water away from the walls. Remake a leaking hull. Stack the same dry wooden cubes in the centre one at a time, waiting three seconds after each. Record the last count with a dry interior. Write zero if the first cube lets water in. If six stay dry, record at least six.
4. Dry the blocks and let the water settle before the next boat. Repeat a spoiled trial if a block slips or the boat touches the basin. Note if the boat tips before it fills. Compare the counts with the predictions. A taller stack can affect stability, and the wider boats also use slightly more foil.

Plan for ages 7–12 and about 25 minutes with adult help. Allow under CZK 50 for foil and tap water with borrowed tools, a plastic basin and matching blocks from an existing set. These are estimates with no recorded purchases.

## 📐 Model

The [Blender script](scripts/foil_boat.py) checked all three [square sizes](dimensions.yaml) with a 4 cm cube centred in contact with each base. The measured base widths were 6, 8 and 10 cm with 1 cm sides. The opening shows the 8 cm base in an illustrative 22 × 16 × 5 cm molded plastic basin. With an assumed 0.5 cm draft, each bottom cleared the basin floor by 2.5 cm.

The model treats the foil as a thin surface and shows the outside of each corner pleat. Waterline and pose are illustrative. Leaks, stability, load capacity, printed readability and child use await physical trials.

## 🔬 Checked science

- A floating object gets an upward push equal to the weight of the water it pushes aside.[^1]
- A wide, flat shape pushes aside more water, so at the same depth the wider boat is pushed up harder.[^2] The source speaks of hull shapes in general; the card compares only the base width and ignores that wider boats also weigh a little more.
- A boat floats while the upward push is at least the weight of the boat and its load.[^3] The card stops at the first water inside, which is where this floating model ends.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Aluminium foil boat* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Aluminium foil boat* and update the supporting notes.
- **v1.1** — Add checked-science sources behind each buoyancy claim.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Aluminium foil boat* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 14.4 Archimedes’ Principle and Buoyancy, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-4-archimedes-principle-and-buoyancy>. "The buoyant force on an object equals the weight of the fluid it displaces." Fetched 2026-12-15.

[^2]: Build a Boat, NOAA. <https://www.noaa.gov/office-education/outreach-communication/hands-on-science-activities/build-a-boat>. "Flat, wide shapes displace more water, increasing buoyancy." Fetched 2026-12-15.

[^3]: Build a Boat, NOAA. <https://www.noaa.gov/office-education/outreach-communication/hands-on-science-activities/build-a-boat>. "If the upward buoyant force is greater than or equal to the weight of the boat and its load, it will float." Fetched 2026-12-15.
