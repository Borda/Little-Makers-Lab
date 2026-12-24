# 🚚 Hydraulic dump truck

Predict which of three equal doses of water tilts the empty bed the most, then read each tilt on an upright scale. The [Tipper lorry](../tipping-truck/) measures the height at which a load first slides while the child lifts the bed by hand. Here water does the lifting, and the pad of B meets the bed farther from the hinge as the bed rises. Afterwards the child reads the angle at which a coin slides and compares it with an eraser. The challenge moves B from 5 cm to 9 cm from the hinge.

## 🧰 Build and trial

Work indoors on a plastic tray. Glue the sheet to stiff cardboard and cut out the bed and the scale. Without a printer, draw the 15 × 10 cm bed and tape on a school protractor. The bed sticks out 25 mm on one side only, over the pad of B. Its other long edge stays 5 mm inside the box, so it swings past the scale on the far side without rubbing. The child reads the scale, B and A from one seat.

Fill A from a bowl, purge the 35 cm tube, refill A with the end of the tube under water and press it to 7 ml. Connect B under water with its plunger fully in. An adult checks both joints. Slide B up until its pad touches the level bed without lifting it. A gap there wastes part of the first dose and can change which dose looks biggest. The marks on A replace a separate ruler. The plunger stays put by friction, so the child can stop at 5, 3 and 1 ml and read at leisure.

Use only clean, needle-free oral syringes, a snug tube and cold water, with an adult nearby. Keep fingers off the bed and the hinge. Stop if a plunger sticks or a joint drips. Snug-fit tubing follows the [TeachEngineering material guidance](https://www.teachengineering.org/activities/viewmaterials/wpi_hydraulic_arm_challenge). The coin slides off the rear edge onto the tray. An eraser still on the bed at 1 ml is a valid result.

Material estimate is CZK 10–30 for tape and tubing with reclaimed boxes and caps and borrowed tools. No purchase or family trial was recorded.

## 📐 Geometry

The model uses 15 mm bores, a 1.84 cm pad and a bed resting on the rim of the pad nearer to the hinge. `make model hydraulic-dump-truck` measures both positions of B. Each dose is 2 ml and lifts the pad 1.13 cm.

| B from the hinge (cm) | Water moved (ml) | Tilt (°) | Added by this dose (°) | Contact from the hinge along the bed (cm) |
| --------------------: | ---------------: | -------: | ---------------------: | ----------------------------------------: |
|                     5 |                2 |     15.5 |                   15.5 |                                      4.23 |
|                     5 |                4 |     29.0 |                   13.5 |                                      4.67 |
|                     5 |                6 |     39.8 |                   10.7 |                                      5.31 |
|                     9 |                2 |      8.0 |                    8.0 |                                      8.16 |
|                     9 |                4 |     15.6 |                    7.7 |                                      8.39 |
|                     9 |                6 |     22.8 |                    7.1 |                                      8.76 |

The scale has a mark for every degree at a radius of 10 cm. Its zero sits level with the top of the bed, 3 mm above the hinge, which shifts a reading by less than 0.5°. The tip of B ends 3.95 cm above the tray. The bed covers the pad with 5.6 mm to spare and passes the cab, which stands 5 mm in front of it. The 35 cm tube makes one loop on the tray.

The guide prints none of these angles. The first and second dose differ by only about 2° in the model, so a careless zero, a twisted bed or a sticky plunger can swap them. The first and third differ by about 5°. At 9 cm the doses differ by less than 1° and the child compares the size of the tilts instead. Real tilts, grip of the tube and the sliding angles remain pending physical trials.

## 🔬 Checked science

- Pressure applied to an enclosed liquid reaches a second piston, as in hydraulic brakes.[^pressure]
- Two equal bores move equal volumes over equal travel in the ideal calculation, without leaks or trapped air. The real model may show small differences.[^model]
- The falling gain per dose and the shift of the contact point are right-triangle geometry of this model, calculated above. The door on the card follows the same rule: moving it by the same 10 cm turns it more when the hand is nearer the hinge.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Mirror arm*. Redraw the illustrations in the shared style. Rearrange the picture guide into 10 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Bed, ridge and angle scale* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Hydraulic dump truck* and revise the trial heading.
- **v1.0** — Introduce *Hydraulic dump truck* as a Czech and English activity card with illustrations, a checked 3D model.

[^pressure]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "Hydraulic brakes use Pascal’s principle." Fetched 2026-12-20.

[^model]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "an incompressible fluid in a U-tube fitted with a movable piston on each side." Fetched 2026-12-20.
