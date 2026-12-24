# 📚 Wedge under a book

How far does the edge of a light pocket book rise as the same wedge slides farther underneath? [OpenStax’s simple machines chapter](https://openstax.org/books/physics/pages/9-3-simple-machines) relates wedges to inclined planes. The [Yale-New Haven Teachers Institute lesson](https://teachersinstitute.yale.edu/curriculum/units/2003/4/03.04.08/3) describes a wedge as a moving incline. Here the incline moves on the table and raises the near edge of a book. In the [loading ramp lab](../loading-ramp/README.md), a box moves up a stationary incline and the child compares the pull at different slopes.

## 🧪 Family trial

Work indoors on a level table. An adult cuts an 18 × 14 cm rectangle from a flat panel of an empty cereal box. The child does everything else. Draw fold lines across the full width at 8 and 10 cm from one short edge. Fold both 8 cm panels up along the ruler until their free edges meet, and tape those edges together across the width. The 2 cm panel forms the heel. Lay one long panel flat on the table and draw lines across the other 2, 4 and 6 cm from the taped tip, measuring along the slope.

Use the same closed, light pocket paperback narrower than 14 cm for each trial, so the lines stay visible on both sides. Point the tip at the middle of the shorter book edge. Press the far edge to the table with one hand and push the heel with the other until the book edge lies on a line. Read the vertical gap from the table to the underside of that edge in millimetres, looking from table height. If the ruler has a blank margin before zero, mark the height on an upright strip of leftover card and measure the strip lying flat. Keep fingers outside the gap.

The two likely faults have their own pictures. If the book slides away, press its far edge harder. If the wedge sags, stop, use a lighter book and repeat all three trials. Compare the three readings with the predictions. The challenges ask for a rise of exactly 8 mm and for a prediction at a fourth line at 5 cm.

Allow an estimated 20 minutes for ages 7–12. Estimate CZK 0–10 for reused carton and the tape used. Use household or borrowed scissors, ruler, pencil and paperback. No purchases are recorded.

## 📐 Geometry

`make model cardboard-wedge` checked the [folded shell and book contacts](scripts/cardboard_wedge.py) using the [centimetre dimensions](dimensions.yaml). The model measured 4.96, 9.92 and 14.88 mm from table to the book underside at 2, 4 and 6 cm along the slope. The 5 cm line of the last challenge gave 12.40 mm. By the same slope, a rise of 8 mm needs a depth of about 3.2 cm. The opposite book edge stayed on the table in all four poses. The opening shows the 4 cm position.

Ideal folds and rigid surfaces determine the model gaps. Actual card stiffness, tape adhesion, friction, measurement precision and child usability require a physical trial.

## 🔬 Checked science

- A wedge is two inclined planes back to back, so the part under the book gets taller the deeper the wedge goes.[^1] The source states only that a wedge is two inclined planes. The rise for each depth comes from the wedge’s own geometry and is measured in the trial.
- A doorstop is a wedge.[^2]
- On a wedge the load stays and the machine moves, while on a ramp the load moves.[^3] This is the reason to continue with the [loading ramp](../loading-ramp/README.md).

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Loading ramp*. Redraw the illustrations in the shared style. Add a picture guide of 6 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.1** — Clarify the fold marks, insertion depth and fixed edge.
- **v2.0** — Add family play and discovery tasks to *Wedge under a book* and revise the trial instructions.
- **v1.2** — Add checked-science source and shorten the step text and card cut instructions.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Wedge under a book* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "A wedge is simply two inclined planes back to back." Fetched 2026-12-15.

[^2]: Wedge, Simple Machines lesson, TeachEngineering, University of Colorado Boulder. <https://www.teachengineering.org/lessons/view/cub_simple_lesson01>. "Everyday examples of wedges include an axe (see Figure 1), nail, doorstop, chisel, saw, jackhammer". Fetched 2026-12-23.

[^3]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "when using an inclined plane the load moves, but when using a wedge the load is stationary and the machine moves." Fetched 2026-12-23.
