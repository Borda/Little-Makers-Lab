# 📚 Wedge under a book

How far does the edge of a light pocket book rise as the same wedge slides farther underneath? [OpenStax’s simple machines chapter](https://openstax.org/books/physics/pages/9-3-simple-machines) relates wedges to inclined planes. The [Yale-New Haven Teachers Institute lesson](https://teachersinstitute.yale.edu/curriculum/units/2003/4/03.04.08/3) describes a wedge as a moving incline. Here the incline moves on the table and raises the near edge of a book. In the [loading ramp lab](../loading-ramp/README.md), a box moves up a stationary incline and the child compares the pull at different slopes.

## 🧪 Family trial

Work indoors on a level table. An adult cuts an 18 × 14 cm rectangle from a flat panel of an empty cereal box. The child does everything else. Draw fold lines across the full width at 8 and 10 cm from one short edge. Fold both 8 cm panels up along the ruler until their free edges meet, then open them again. The 2 cm panel forms the heel.

Two ribs inside keep the wedge stiff enough to use again. Cut two 6 × 6 cm squares from the rest of the box and fold each in half. With the fold at the top, draw a line from 18 mm below it on the left to 3 mm below it on the right. Fold both layers outwards along that line, so the rib stands on two feet. Glue only the feet to the right panel, with the taller end 5 mm from the fold line and each rib 4 cm from a long edge. Wait 5 minutes, fold the left panel over the ribs without glue and tape the free edges together across the width. Lay one long panel flat on the table and draw lines across the other 2, 4 and 6 cm from the taped tip, measuring along the slope.

Use the same closed, light pocket paperback narrower than 14 cm for each trial, so the lines stay visible on both sides. Point the tip at the middle of the shorter book edge. Press the far edge to the table with one hand and push the heel with the other until the book edge lies on a line. Read the vertical gap from the table to the underside of that edge in millimetres, looking from table height. If the ruler has a blank margin before zero, mark the height on an upright strip of leftover card and measure the strip lying flat. Keep fingers outside the gap.

The two likely faults have their own pictures. If the book slides away, press its far edge harder. If the wedge sags, stop, open the tip, straighten the ribs, tape it again and repeat all three trials. Compare the three readings with the predictions. The challenges ask for a rise of exactly 8 mm and for a prediction at a fourth line at 5 cm.

The finished wedge can stay in use as a doorstop. Whether light card holds a real door is an open question for the family to try. An adult pushes the wedge under the door while the child holds the handle, away from the gap at the hinges.

Allow an estimated 25 minutes for a quick child of 12 and 45 minutes for a slow child of 7, with the drying, all three trials and tidying up. Estimate CZK 0–10 for reused carton, glue and the tape used. Use household or borrowed scissors, ruler, pencil and paperback. No purchases are recorded.

## 📐 Geometry

`make model cardboard-wedge` checked the [folded shell and book contacts](scripts/cardboard_wedge.py) using the [centimetre dimensions](dimensions.yaml). The model measured 4.96, 9.92 and 14.88 mm from table to the book underside at 2, 4 and 6 cm along the slope. The 5 cm line of the last challenge gave 12.40 mm. By the same slope, a rise of 8 mm needs a depth of about 3.2 cm. The ribs end 0.49 mm below the slope at the tall end and 0.13 mm at the low end, so they carry the slope as soon as it gives and do not lift it. They stand clear of the heel and of the taped tip, and both lie under the book. The opposite book edge stayed on the table in all four poses. The opening shows the 4 cm position.

Ideal folds and rigid surfaces determine the model gaps. Actual card stiffness, the support from the ribs, glue and tape adhesion, friction, measurement precision and child usability require a physical trial.

## 🔬 Checked science

- A wedge is two inclined planes back to back, so the part under the book gets taller the deeper the wedge goes.[^1] The source states only that a wedge is two inclined planes. The rise for each depth comes from the wedge’s own geometry and is measured in the trial.
- A doorstop is a wedge.[^2]
- On a wedge the load stays and the machine moves, while on a ramp the load moves.[^3] This is the reason to continue with the [loading ramp](../loading-ramp/README.md).

## 📝 Changelog

- **v4.0** — Glue two folded ribs into *Wedge under a book* so the slope stays stiff and the wedge can stay in use. Extend the picture guide to 8 steps, redraw the opening and revise the supplies and the remedy for a sagging wedge. Suggest trying the wedge as a doorstop with an adult. Set the time to 30–50 minutes.
- **v3.0** — Add a simpler start and a link to *Loading ramp*. Redraw the illustrations in the shared style. Add a picture guide of 6 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.1** — Clarify the fold marks, insertion depth and fixed edge.
- **v2.0** — Add family play and discovery tasks to *Wedge under a book* and revise the trial instructions.
- **v1.2** — Add checked-science source and shorten the step text and card cut instructions.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Wedge under a book* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "A wedge is simply two inclined planes back to back." Fetched 2026-12-15.

[^2]: Wedge, Simple Machines lesson, TeachEngineering, University of Colorado Boulder. <https://www.teachengineering.org/lessons/view/cub_simple_lesson01>. "Everyday examples of wedges include an axe (see Figure 1), nail, doorstop, chisel, saw, jackhammer". Fetched 2026-12-23.

[^3]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "when using an inclined plane the load moves, but when using a wedge the load is stationary and the machine moves." Fetched 2026-12-23.
