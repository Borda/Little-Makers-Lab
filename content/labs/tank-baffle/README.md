# 💧 A baffle in a tank

Does a wave reach the same mark as often when a moving tub carries a divider? In this tabletop tank, a smaller plastic lid stands upright as a baffle. Its edges leave two passages. The clear side makes it possible to watch a moving water surface against a fixed mark.

## 🧪 Family trial

1. Work near the centre of a level indoor table. Use a straight-sided plastic tub with a flat base and a clean, flat lid from a smaller box. Check the fit dry. Leave 1 cm on either side of the lid. Set it aside for the first three runs.
2. Place tape marks 20 cm apart beside the path. Stick the third strip outside the long wall near the right corner, with its bottom edge 2 cm above the inside floor. Predict which set of runs will reach that edge more often, allowing for a tie.
3. With an adult, fill to a depth of 1 cm. Line up the marked corner with the start. Let the water settle before every run. The same adult slides the tub to the right in about one second, stops at the finish and holds still. Watch from the side. Count a yes if the first wave after stopping reaches the tape’s lower edge. Ignore individual droplets. Record three runs.
4. Stand the lid on its longer edge across the centre. Tape it to both long walls above the rim with two strips, so it cannot slip or put fingers into the water. The adult slides the tub with both hands. Keep the same water, distance, timing and stop. Record three more runs. Compare the yes counts with the prediction. For the extension, shift only the divider 6 cm towards the marked end.
5. Keep an adult beside the child throughout. Stop and dry spills immediately. Restore the initial depth before repeating a spoiled run. Empty the tub as soon as the activity ends.

## 📐 Geometry

The [Blender model](scripts/tank_baffle.py) checked the [dimensions](dimensions.yaml) for all three arrangements. The open tank measured 24 × 14 cm between the straight inside walls, with a 6 cm rim and a 1 cm water depth. The nominal rectangular surface area is 336 cm² before the small molded corners are rounded. The marker’s lower edge was 2 cm above the floor. The two track marks were 20 cm apart.

With the 12 × 10 cm lid centred or shifted 6 cm to the right, the mesh rested on the floor, projected 4 cm above the wall and left a 1 cm gap at each side. Its modelled thickness of 0.22 cm left 333.36 cm² exposed in the rectangular footprint. The illustration uses a fixed level. Inserting that lid into the same water would raise the still level by about 0.08 mm, from the ratio of the two surface areas.

Only the geometry has been checked. The stopping action, visibility of the first crest, usefulness of the 2 cm threshold and repeatability need a physical trial. Identical counts are possible. The 20 minute duration and ages 7–12 are estimates pending a family trial.

## 📚 Sources and supplies

- The [California Commercial Driver Handbook, sections 8.2.2–8.2.5](https://dmv.ca.gov/web/eng_pdf/comlhdbk.pdf#page=140) describes liquid surge during a stop and the use of baffles in road tankers. The model routes water around the sides of a removable lid instead of through holes. The trial dimensions and timing are design choices.
- The [US Consumer Product Safety Commission](https://www.cpsc.gov/s3fs-public/PreventChildInHomeDrowningDeaths.pdf) recommends emptying water containers immediately after use. Follow the [family water guidance](../../guide/langs/en.md) on adult assistance and spills.
- Reuse the tub, lid, ruler and pencil. With tap water and three short pieces of tape already at home, the estimated additional purchase cost is CZK 0. No purchases are recorded.

## 🔬 Checked science

- In a partly filled tank the liquid keeps moving when the tank stops, and it surges back and forth.[^1][^2] The card’s bucket example is the same effect.
- Baffles inside a tank slow the forward and backward surge.[^3] Road-tanker baffles are walls with holes; the card’s lid leaves gaps at its edges instead, a simplified model.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *A baffle in a tank* and revise the trial heading.
- **v1.1** — Tape the lid to the tub walls, update the tape count and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for length checks and mesh measurements after modifiers.
- **v1.0** — Introduce *A baffle in a tank* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: California Commercial Driver Handbook, section 8.2.2 Danger of Surge, California Department of Motor Vehicles. <https://dmv.ca.gov/web/eng_pdf/comlhdbk.pdf#page=140>. "Liquid surge results from movement of the liquid in partially filled tanks." Fetched 2026-12-15. Quote checked against the text extracted from the PDF.

[^2]: California Commercial Driver Handbook, section 8.2.2 Danger of Surge, California Department of Motor Vehicles. <https://dmv.ca.gov/web/eng_pdf/comlhdbk.pdf#page=140>. "when coming to a stop, the liquid will surge back and forth." Fetched 2026-12-15. Quote checked against the text extracted from the PDF.

[^3]: California Commercial Driver Handbook, section 8.2.4 Baffled Tanks, California Department of Motor Vehicles. <https://dmv.ca.gov/web/eng_pdf/comlhdbk.pdf#page=140>. "The baffles help to control the forward and backward liquid surge." Fetched 2026-12-15. Quote checked against the text extracted from the PDF.
