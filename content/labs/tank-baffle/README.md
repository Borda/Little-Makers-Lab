# 💧 A baffle in a tank

How long does water keep rocking after a tub stops, with and without a divider? In this tabletop tank, a smaller plastic lid stands upright as a baffle. Two clay rolls hold its foot and its edges leave two passages. The clear side makes it possible to watch the water surface against a tape mark.

## 🧪 Family trial

1. Use a level indoor table and a straight-sided plastic tub with a flat base. Tape the start under the right front corner and the finish 20 cm to the right, measured between the right edges. Stick the third strip outside the front wall near the right corner, with its lower edge 2 cm above the inside floor. This edge is both the fill line and the place to watch.
2. Roll two clay sausages, 12 cm long and 1 cm thick. Stand the lid on its longer edge across the middle of the dry tub. Leave 1 cm at either side. Press one roll along each face of the lid. Clay does not stick to a wet base, so the runs with the lid come first.
3. With an adult, pour in water up to the mark, about 0.7 l. Write a guess in seconds for both setups. Let the water settle before every run.
4. The child holds both short walls, slides the tub to the finish while saying “twenty-one”, about one second, and stops. Start the stopwatch at the stop. Stop timing when the water at the mark no longer rocks up and down. Do two runs.
5. Take out the lid with its clay and leave the water in. Do two more runs and compare the seconds with the guesses.
6. Keep an adult beside the child throughout. Wipe up spills at once. Empty the tub as soon as the activity ends.

The child does every job. The adult helps with pouring and stays near the water. For ages 10–12 the lid moves 6 cm towards the mark, after emptying and drying the tub. For ages 7–9 half the water stays in the tub.

The earlier version asked whether the first wave reached a mark 2 cm high. A rough shallow-water calculation gave nearly the same first wave with and without the lid at some speeds, while the time to calm differed clearly at every speed tried. The calculation chose the measurement. It is not evidence of what a real tub does.

## 📐 Geometry

The [Blender model](scripts/tank_baffle.py) checked the [dimensions](dimensions.yaml) for all three arrangements. The open tank measured 24 × 14 cm between the straight inside walls, with a 6 cm rim and a 2 cm water depth. The surface area is 336 cm² before the small molded corners are rounded. The lower edge of the mark was 2 cm above the floor, level with the water. The two track marks were 20 cm apart. The opening shows the tub at the start mark, before the slide.

With the 12 × 10 cm lid centred or shifted 6 cm to the right, the mesh rested on the floor, projected 4 cm above the wall and left a 1 cm gap at each side. Its modelled thickness of 0.22 cm left 333.36 cm² exposed. The two clay rolls, 12 cm long and 1 cm high, touched the floor and the faces of the centred lid. Taking out the lid and clay lowers the still level by less than 1 mm, from the ratio of volume to surface area.

Only the geometry has been checked. The hold of the clay under water, the visibility of the last ripples, splashing and repeatability need a physical trial. The 25 minute duration and ages 7–12 are estimates pending a family trial.

## 📚 Sources and supplies

- The [California Commercial Driver Handbook, sections 8.2.2–8.2.5](https://dmv.ca.gov/web/eng_pdf/comlhdbk.pdf#page=140) describes liquid surge during a stop and the use of baffles in road tankers. The model routes water around the sides of a removable lid instead of through holes. The trial dimensions and timing are design choices.
- The [US Consumer Product Safety Commission](https://www.cpsc.gov/s3fs-public/PreventChildInHomeDrowningDeaths.pdf) recommends emptying water containers immediately after use. Follow the [family water guidance](../../guide/langs/en.md) on adult assistance and spills.
- Reuse the tub, lid, ruler, pencil and stopwatch. With tap water, a cup, a towel, a little modelling clay and three short pieces of tape already at home, the estimated additional purchase cost is CZK 0. No purchases are recorded.

## 🔬 Checked science

- In a partly filled tank the liquid keeps moving when the tank stops, and it surges back and forth.[^1][^2] The card’s bucket example is the same effect.
- Baffles inside a tank slow the forward and backward surge.[^3] Road-tanker baffles are walls with holes; the card’s lid leaves gaps at its edges instead, a simplified model.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Water vortex*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *A baffle in a tank* and revise the trial heading.
- **v1.1** — Tape the lid to the tub walls, update the tape count and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for length checks and mesh measurements after modifiers.
- **v1.0** — Introduce *A baffle in a tank* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: California Commercial Driver Handbook, section 8.2.2 Danger of Surge, California Department of Motor Vehicles. <https://dmv.ca.gov/web/eng_pdf/comlhdbk.pdf#page=140>. "Liquid surge results from movement of the liquid in partially filled tanks." Fetched 2026-12-15. Quote checked against the text extracted from the PDF.

[^2]: California Commercial Driver Handbook, section 8.2.2 Danger of Surge, California Department of Motor Vehicles. <https://dmv.ca.gov/web/eng_pdf/comlhdbk.pdf#page=140>. "when coming to a stop, the liquid will surge back and forth." Fetched 2026-12-15. Quote checked against the text extracted from the PDF.

[^3]: California Commercial Driver Handbook, section 8.2.4 Baffled Tanks, California Department of Motor Vehicles. <https://dmv.ca.gov/web/eng_pdf/comlhdbk.pdf#page=140>. "The baffles help to control the forward and backward liquid surge." Fetched 2026-12-15. Quote checked against the text extracted from the PDF.
