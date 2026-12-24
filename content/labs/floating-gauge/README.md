# 💧 Float gauge

How far does a floating cap jump when you add the same pour again? The child guesses each jump with a dot, marks the real height with a line and finds that the lines are evenly spaced. This turns a strip of tape into a scale for volume. The [overflow cup](../overflow-cup/README.md) leads here and the [canal lock](../water-lock/README.md) comes next, where rising water lifts boats.

## 🧪 Family trial

Stand a clear container on a rimmed plastic tray on a level indoor table. It needs straight upright sides, a width of 8–10 cm and a height of at least 11 cm, such as a storage jar or a box for dry food. The child sticks masking tape upright on the dry outside. Pour in 100 ml, put a clean plastic bottle cap on the water with its open side up, and wait until it stops rocking. Bend down until your eyes are level with the top edge of the cap and draw a line there on the tape. This first line is the start, so it has no jump.

Mark a guess for the next pour with a dot and note its distance from the line in millimetres. Pour a further 100 ml beside the cap, wait, draw the new line and measure from line to line. Repeat for the third and fourth pour, then stop at 400 ml. Measuring between lines avoids any error from the end of the ruler and needs no subtraction. Keep the container, cap and reading point the same. To reset, empty the container and stick on a fresh strip of tape.

An adult stays close around water. Wipe up spills at once and start with a fresh fill if water was lost. If the cap takes in water, tip it out and put the cap back. If it leans on the wall, nudge it until it floats level. Empty the container after the activity. Keep caps away from children under three. [CPSC guidance on containers of water](https://www.cpsc.gov/s3fs-public/210.pdf#page=2) and [small parts](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Toys).

Plan about 20 minutes for ages 7–12. The child can do every step alone with an adult nearby. A younger helper names the float and points to where it will rise. Estimate under CZK 50 for tap water and a strip of masking tape. Reuse a clean cap and borrow the container, measuring jug, tray, ruler and marker.

## 📐 Model

The [Blender assembly](scripts/floating_gauge.py) uses an 8 cm internal diameter, an 11 cm rim height and a 3 cm cap. Its [dimensions](dimensions.yaml) assume 0.2 cm of draft. Blender measured the cap-to-wall clearance at 0.528 cm in each pose, and the upper cap rim and the centre of its mark coincide. The final mark is 1.934 cm below the vessel rim. The opening shows the first pose with one mark and a jug holding the next pour, so it does not reveal the spacing.

| Added water (ml) | Water mesh (ml) | Mark above tray floor (cm) | Cap above vessel floor (cm) |
| ---------------- | --------------- | -------------------------- | --------------------------- |
| 100              | 99.91           | 3.098                      | 1.818                       |
| 200              | 199.77          | 5.087                      | 3.807                       |
| 300              | 299.63          | 7.076                      | 5.796                       |
| 400              | 399.49          | 9.066                      | 7.786                       |

All three measured jumps are 1.989 cm. By calculation, a container 10 cm wide gives jumps of about 1.3 cm. The water mesh approximates a cylinder with a recessed pocket for the cap, a curved meniscus and a small wall clearance for rendering. The design has passed geometry checks. Actual draft, reading accuracy, timing, suitability for children and print usability await family trials.

## 🔬 Checked science

- Water supports a floating cap with a force equal to the weight of the displaced water. If the cap stays upright and dry inside, its rim keeps the same offset from the surface.[^1]
- The volume of water in a container with straight upright sides is its base area times its height. Equal pours therefore add equal heights, and a wider container gives smaller jumps.[^2]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Canal lock*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Float gauge* and revise the trial heading.
- **v1.2** — Mark the floating cap after equal pours and compare gaps only between measured heights.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Float gauge* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Archimedes’ Principle, OpenStax. <https://openstax.org/books/college-physics/pages/11-7-archimedes-principle>. "The buoyant force on an object equals the weight of the fluid it displaces." Fetched 2026-12-23.

[^2]: Solve Geometry Applications: Volume and Surface Area, OpenStax. <https://openstax.org/books/prealgebra-2e/pages/9-6-solve-geometry-applications-volume-and-surface-area>. "The formula for the volume of a rectangular solid, V=Bh, can also be used to find the volume of a cylinder." Fetched 2026-12-23.
