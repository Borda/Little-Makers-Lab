# ⛵ Aluminium foil boat

How does the width of a square hull affect the number of coins it can carry before water comes over the rim? [NOAA’s boat activity](https://www.noaa.gov/office-education/outreach-communication/hands-on-science-activities/build-a-boat) explains the upward force from displaced water and tests foil boats with small weights such as pennies. Here the child keeps the side height constant, adds coins one by one and stops at the first water inside. The [raft rudder](../raft-rudder/README.md) explores steering instead. The [overflow cup](../overflow-cup/README.md) comes next and measures the water that is pushed aside.

## 🧪 Family trial

1. The child draws 12, 10 and 8 cm squares from the straight edges of a 30 × 30 cm piece of foil with a blunt pencil and cuts them out. Two dots and a ruler give each fold line 1 cm from the edge. Raise all four sides, pinch the excess foil at each corner into a triangular point and press it flat against the outer wall. Leave the corners uncut.
2. An adult helps to stand a plastic bowl on an indoor table and pour in 3 cm of water. Stay beside it throughout, stop to wipe spills and empty the bowl immediately afterwards. See the [CPSC guidance on containers of water](https://www.cpsc.gov/s3fs-public/210.pdf#page=2) and the [family water precautions](../../guide/langs/en.md).
3. Float each empty boat in still water away from the walls and wait ten seconds. Remake a leaking hull. Predict a count for each base. Lay identical coins one by one from the middle outwards, then on top, equally on all sides. Stop when water first comes over the rim and leave out the coin that let it in. If all 30 stay dry, record 30+.
4. Dry the coins and hands before the next boat. If a boat leans over, take the coins out and load it again from the middle. Compare the counts with the predictions. The wider boats also use slightly more foil.

Plan for ages 7–12 and about 35 minutes. The adult only helps with the water. A younger child can name the boat and call out the first water, away from the loose coins. Allow under CZK 50 for foil and tap water with a borrowed bowl and coins. These are estimates with no recorded purchases.

## 🪙 Choice of cargo

Earlier drafts used 4 cm wooden cubes. One such cube has a volume of 64 cm³, so a beech cube weighs roughly 45 g. The smallest hull encloses only 6 × 6 × 1 = 36 cm³ and can hold up about 36 g. That boat would sink under the first cube, and a tower would tip the others. Coins are small, lie low and give a finer count.

The example is the Czech 5 CZK coin, 4.8 g and 23 mm across.[^4] With flat sides 1 cm high the enclosed water would weigh about 36, 64 and 100 g, which allows at most about 7, 13 and 20 of these coins. The estimate ignores the foil, bulging and leaks. A trial has not confirmed it, so it stays out of the card. Any identical coins of a similar size serve the comparison.

## 📐 Model

The [Blender script](scripts/foil_boat.py) checked all three [square sizes](dimensions.yaml). The measured base widths were 6, 8 and 10 cm with 1 cm sides. The opening shows the 8 cm base with three coins in a balanced row through the middle, flat and without overlapping, in an illustrative 22 × 16 × 5 cm molded plastic basin. With an assumed 0.25 cm draft, each bottom cleared the basin floor by 2.75 cm.

The model treats the foil as a thin surface and shows the outside of each corner pleat. Waterline and pose are illustrative. Leaks, stability, load capacity and child use await physical trials.

## 🔬 Checked science

- A floating object gets an upward push equal to the weight of the water it pushes aside.[^1]
- A wide, flat shape pushes aside more water, so at the same depth the wider boat is pushed up harder.[^2] The source speaks of hull shapes in general; the card compares only the base width and ignores that wider boats also weigh a little more.
- A boat floats while the upward push is at least the weight of the boat and its load.[^3] The card stops at the first water inside, which is where this floating model ends.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Overflow measure*. Set the time to 35 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Aluminium foil boat* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Aluminium foil boat* and update the supporting notes.
- **v1.1** — Add checked-science sources behind each buoyancy claim.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Aluminium foil boat* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^4]: 5 CZK coin, Czech National Bank. <https://www.cnb.cz/en/banknotes-and-coins/coins/5-czk/>. "weight 4.8 g, diameter 23 mm, thickness 1.85 mm." Fetched 2026-12-23.

[^1]: 14.4 Archimedes’ Principle and Buoyancy, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-4-archimedes-principle-and-buoyancy>. "The buoyant force on an object equals the weight of the fluid it displaces." Fetched 2026-12-15.

[^2]: Build a Boat, NOAA. <https://www.noaa.gov/office-education/outreach-communication/hands-on-science-activities/build-a-boat>. "Flat, wide shapes displace more water, increasing buoyancy." Fetched 2026-12-15.

[^3]: Build a Boat, NOAA. <https://www.noaa.gov/office-education/outreach-communication/hands-on-science-activities/build-a-boat>. "If the upward buoyant force is greater than or equal to the weight of the boat and its load, it will float." Fetched 2026-12-15.
