# 👻 Ghost in a box

## 🔦 Family trial

The child builds and runs everything. Lay a shoebox on its long side on an indoor table, with the opening towards the child. Lean one dark A4 card against the back wall. Cut a strip 7 cm wide from the second card and lay the rest in front of the opening. Tape one edge of a flat piece of clear plastic to the box floor, 2 cm inside, so the tape works as a hinge. Half a sheet of A4 with one corner folded sets the tilt at 45° and carries the plastic while two tapes, each 20 cm long, are stuck from its top edge to the roof of the box. Pull the paper out. Nobody has to hold the plastic during the test.

Lay a white paper figure 5 cm long under the plastic, eyes up and head towards the child, about a finger's width from the box. Fold 2 cm of the strip as a foot and stand the 5 cm high screen on the front edge of the dark card. Close the curtains. The child rests the chin on the table edge about 30 cm from the box and looks over the screen. The box should be in view and the figure hidden.

Hold the torch beside the box, lower than the plastic, and light only the figure. Compare three rows from the same place: torch off, torch on the figure, torch on with the figure taken away. The last row shows that the ghost comes from the figure and not from the torch. Moving the figure 2 cm towards the child changes the height of the ghost, which is the surprise kept for the challenges.

If the box stays empty, darken the room and check the aim of the torch. If the paper figure itself is visible, the eyes are too high.

Estimated additional cost is CZK 0–50 with a used shoebox, two sheets of dark card, white paper, masking tape, clear plastic from packaging and a household torch. The plastic should be smooth and flat, without texture in the middle. No purchases recorded.

## 📐 Geometry

The [model](scripts/ghost_box.py) reads the [dimensions](dimensions.yaml) and traces rays from the figure to the lowest and the highest expected eye position. All values assume a flat ideal mirror surface.

| Check                                               | Result                                               |
| --------------------------------------------------- | ---------------------------------------------------- |
| Hanging tape between the plastic and the box        | 12.04 cm of each 20 cm strip                         |
| Position of the reflection                          | 1.90 cm inside the box, 3.00–8.00 cm above the table |
| Eye height covered                                  | 9–13 cm above the table                              |
| Figure hidden behind the screen by                  | at least 0.53 cm                                     |
| Reflection visible above the screen by              | at least 0.36 cm                                     |
| Distance of the reflected rays from the plastic rim | at least 4.61 cm                                     |
| Torch beam below the plastic by                     | at least 1.42 cm                                     |

The opening render shows the finished build with the torch off, from a side where the reflection cannot be seen, so it does not give the answer away. Brightness, the clarity of the plastic, the grip of the tape and the height of a child's eyes above the table still need a family trial.

## 💡 Sources and precautions

The [History of Science Museum’s Pepper’s Ghost](https://www.hsm.ox.ac.uk/files/re-createpeppersghostsmallfilepdf#page=1) demonstrates a reflected figure and a darkened box. This version uses flat clear plastic and compares the same view with the torch off, on and on without the figure. [Ontario Science Centre](https://www.ontariosciencecentre.ca/science-at-home/diy-science-fun/haunted-hologram) explains how clear plastic can reflect light for the illusion.

Use clean plastic, never glass. An adult checks its edges before the child starts. Keep the visible-light torch pointed at the paper and never look into it. Stop if dazzled or if the plastic slips. Turn the room lights on before moving away from the table. [Swiss Federal Office of Public Health guidance on LED torches](https://www.bag.admin.ch/en/light-lighting-and-screens).

## 🔬 Checked science

- A flat clear plate both reflects an image and lets you see an object behind it, so the reflection seems to sit among the things behind the glass.[^1] The clear plastic reflects far less than a half-silvered mirror, so the ghost is faint and the room must be dim.[^2]
- A partially reflecting plate lets some light through and reflects some back.[^2] A shop window works the same way. How strongly you see your reflection depends on the light on either side.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Refraction in a bowl*. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Ghost in a box* and revise the trial instructions.
- Source the shop-window transmission and reflection analogy.
- **v1.2** — Add an adult-held lid step, a 20 × 5 cm strip and checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Ghost in a box* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Cold Candle, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/cold-candle/>. "A glass plate reflects the flame of a lit candle so that it appears to coincide with an unlit candle behind the glass." Fetched 2026-12-15.

[^2]: Half-silvered Mirror, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/half-silvered-mirror/>. "A half-silvered mirror simultaneously reflects and transmits light." Fetched 2026-12-15.

[^3]: Learning by Doing: Science Activity Book for Class VIII, Central Board of Secondary Education, p. 25. <https://www.cbse.gov.in/publications/science_activity_class_viii.pdf#page=34>. "If you look into the large windows of a store or office building during the day, you will see a reflection of yourself" Fetched 2026-12-16.
