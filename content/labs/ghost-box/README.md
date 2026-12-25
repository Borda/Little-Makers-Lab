# 👻 Ghost in a box

## 🔦 Family trial

The child builds and runs everything. Cut two squares, 13 × 13 cm, from the lid of a shoebox. Two folds, each 2.5 cm from an edge, turn a square into a side panel of 10.5 × 10.5 cm with two flaps. The slit follows the diagonal of the panel from its free corner and stops 2 cm before the folds cross. The diagonal of a square sets the tilt at 45°, so nobody measures an angle. The two panels mirror each other.

Lay the box on its long side on an indoor table, with the opening towards the child. Cut a strip 5.5 cm wide from one dark A4 card and tape the rest to the upper part of the back wall. Fold the second card in half lengthways and tape it over the floor and the lower part of the back wall. Tape in the panels 17 cm apart with the flaps pointing outwards. The clear plastic, 18 cm wide, slides into both slits, rests on their closed ends and sticks out a little beside each panel. Nobody has to hold it during the test. It slides out again, so it can be stored flat in the box. If plastic of another width is used, stand the panels 1 cm closer than its width.

Lay a white paper figure 5 cm long in the middle under the plastic, eyes up and head towards the child, with its feet 4 cm from the back wall. Fold 2 cm of the strip as a foot, stand the 3.5 cm high screen in the opening and tape the foot down inside the box. Close the curtains. The child rests the chin on the table edge about 30 cm from the box and looks over the screen. The box should be in view and the figure hidden.

Hold the torch to one side in front of the opening, lower than the plastic, and light only the figure. Compare three rows from the same place: torch off, torch on the figure, torch on with the figure taken away. The last row shows that the ghost comes from the figure and not from the torch. Moving the figure 2 cm away from the child lowers the ghost, which is the surprise kept for the challenges.

If the box stays empty, darken the room and check the aim of the torch. If the paper figure itself is visible, the eyes are too high.

The printed time runs from a quick child of 12 to a slow child of 7 and includes the test and tidying up. Both ends are estimates.

Estimated additional cost is CZK 0–50 with a used shoebox, two sheets of dark card, white paper, masking tape, clear plastic from packaging and a household torch. The plastic should be smooth and flat, without texture in the middle. No purchases recorded.

## 📐 Geometry

The [model](scripts/ghost_box.py) reads the [dimensions](dimensions.yaml) and traces rays from the figure to the lowest and the highest expected eye position. All values assume a flat ideal mirror surface.

| Check                                               | Result                                                |
| --------------------------------------------------- | ----------------------------------------------------- |
| Length of the plastic carried by each slit          | 12.85 cm of 18 cm                                     |
| Plastic sticking out beside each panel              | 0.35 cm                                               |
| Top edge of the plastic                             | 14.14 cm high, 3.24 cm in front of the opening        |
| Position of the reflection                          | 10.90 cm inside the box, 4.10–9.10 cm above the table |
| Eye height covered                                  | 9–13 cm above the table                               |
| Figure hidden behind the screen by                  | at least 1.01 cm                                      |
| Reflection visible above the screen by              | at least 1.90 cm                                      |
| Distance of the reflected rays from the plastic rim | at least 4.31 cm                                      |
| Torch beam below the plastic by                     | at least 2.83 cm                                      |

With the figure moved 2 cm further in, the reflection drops to 2.10–7.10 cm. The figure stays hidden by 0.47 cm and the reflection clears the screen by 0.43 cm.

The opening render shows the finished build with the torch off, from a side where the reflection cannot be seen, so it does not give the answer away. Brightness, the clarity of the plastic, the grip of the slits, cutting the lid with household scissors and the height of a child's eyes above the table still need a family trial.

## 💡 Sources and precautions

The [History of Science Museum’s Pepper’s Ghost](https://www.hsm.ox.ac.uk/files/re-createpeppersghostsmallfilepdf#page=1) demonstrates a reflected figure and a darkened box. This version uses flat clear plastic and compares the same view with the torch off, on and on without the figure. [Ontario Science Centre](https://www.ontariosciencecentre.ca/science-at-home/diy-science-fun/haunted-hologram) explains how clear plastic can reflect light for the illusion.

Use clean plastic, never glass. An adult checks its edges before the child starts. Keep the visible-light torch pointed at the paper and never look into it. Stop if dazzled or if the plastic slips. Turn the room lights on before moving away from the table. [Swiss Federal Office of Public Health guidance on LED torches](https://www.bag.admin.ch/en/light-lighting-and-screens).

## 🔬 Checked science

- A flat clear plate both reflects an image and lets you see an object behind it, so the reflection seems to sit among the things behind the glass.[^1] The clear plastic reflects far less than a half-silvered mirror, so the ghost is faint and the room must be dim.[^2]
- A partially reflecting plate lets some light through and reflects some back.[^2] A shop window works the same way. How strongly you see your reflection depends on the light on either side.[^3]

## 📝 Changelog

- **v4.0** — Rebuild *Ghost in a box* with two slotted side panels cut from the lid. The plastic slides in at 45° and out for storage, and the figure and screen stand inside the box. Lower the screen to 3.5 cm and move the figure away from the child in the first challenge. Extend the picture guide to 8 steps and set the time to 30–65 minutes.
- **v3.0** — Add a simpler start and a link to *Refraction in a bowl*. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Ghost in a box* and revise the trial instructions.
- Source the shop-window transmission and reflection analogy.
- **v1.2** — Add an adult-held lid step, a 20 × 5 cm strip and checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Ghost in a box* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Cold Candle, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/cold-candle/>. "A glass plate reflects the flame of a lit candle so that it appears to coincide with an unlit candle behind the glass." Fetched 2026-12-15.

[^2]: Half-silvered Mirror, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/half-silvered-mirror/>. "A half-silvered mirror simultaneously reflects and transmits light." Fetched 2026-12-15.

[^3]: Learning by Doing: Science Activity Book for Class VIII, Central Board of Secondary Education, p. 25. <https://www.cbse.gov.in/publications/science_activity_class_viii.pdf#page=34>. "If you look into the large windows of a store or office building during the day, you will see a reflection of yourself" Fetched 2026-12-16.
