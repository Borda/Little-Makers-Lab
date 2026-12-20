# 💧 Float gauge

Can equal pours make evenly spaced marks? A floating cap shows the height of the water, and the tape turns that height into a scale for volume. The [canal lock](../water-lock/README.md) aligns two heights to let boats pass. Here a single vessel is calibrated using three known volumes.

## 🧪 Family trial

Set a clear, straight-sided plastic container of at least 400 ml on a rimmed plastic tray on a level indoor table. Fix masking tape vertically to the dry outside. Predict whether the gaps will match. Pour in 100 ml, set a clean plastic bottle cap open side up, and wait for still water. Look straight across the upper edge of the cap and mark that height on the tape. Measure from the tray floor. Pour a further 100 ml beside the cap, wait and repeat at 200 and 300 ml. Record each mark height. Leave the first gap blank, then subtract the previous height to find each later gap. Keep the vessel, cap and reading point the same. Empty the container and add two further 100 ml pours to see whether the second mark can be read again.

An adult stays close around water. Stop and wipe up spills, then start with a fresh fill if water was lost. If the cap takes on water, empty it and start again. Free the cap if it catches against the wall, then wait for the level to settle. Empty the container after the activity. Keep caps away from children under three. [CPSC guidance on containers of water](https://www.cpsc.gov/s3fs-public/210.pdf#page=2) and [small parts](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Toys).

Plan about 20 minutes for ages 7–12 with an adult. Estimate under CZK 50 for tap water and a strip of masking tape. Reuse a clean cap and borrow the container, measuring jug, tray, ruler and marker. No purchases are needed if those supplies are available.

## 📐 Model

The [Blender assembly](scripts/floating_gauge.py) uses a 7.2 cm internal diameter, a 12 cm rim height and a 3 cm cap. Its [dimensions](dimensions.yaml) assume 0.2 cm of draft. Blender measured the cap-to-wall clearance at 0.949 cm in each pose, and the upper cap rim and the centre of its mark coincide. The final mark is 3.517 cm below the vessel rim. The opening shows the final pose in a clear rolled-rim plastic vessel on a molded tray.

| Added water (ml) | Water mesh (ml) | Mark above tray floor (cm) | Cap above vessel floor (cm) |
| ---------------- | --------------- | -------------------------- | --------------------------- |
| 100              | 99.89           | 3.571                      | 2.291                       |
| 200              | 199.74          | 6.027                      | 4.747                       |
| 300              | 299.59          | 8.483                      | 7.203                       |

Both measured gaps are 2.456 cm. The water mesh approximates a cylinder with a recessed pocket for the cap, a curved meniscus and a small wall clearance for rendering. The design has passed geometry checks. Actual draft, reading accuracy, timing, suitability for children and print usability await family trials.

## 🔬 Checked science

- Water supports a floating cap with a force equal to the weight of the displaced water. If the cap stays upright and dry inside, its rim keeps the same offset from the surface.[^1]
- In a container of constant cross-sectional area, the height added per pour is the volume added divided by that area. This lets equal pours make a scale, as in a straight-sided measuring jug.[^2]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Float gauge* and revise the trial heading.
- **v1.2** — Mark the floating cap after equal pours and compare gaps only between measured heights.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Float gauge* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Archimedes’ Principle, OpenStax. <https://openstax.org/books/college-physics/pages/11-7-archimedes-principle>. "the weight of the fluid displaced by the object." Fetched 2026-12-20.

[^2]: Solve Geometry Applications: Volume and Surface Area, OpenStax. <https://openstax.org/books/prealgebra-2e/pages/9-6-solve-geometry-applications-volume-and-surface-area>. "Earlier in this section, we saw that the volume of a cylinder is". Fetched 2026-12-20.
