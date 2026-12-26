# 🚚 Hydraulic dump truck

Predict which of three equal doses of water tilts the empty bed the most, then read each tilt on an upright scale. The [Tipper lorry](../tipping-truck/) measures the height at which a load first slides while the child lifts the bed by hand. Here water does the lifting, and the pad of B meets the bed farther from the hinge as the bed rises. Afterwards the child reads the angle at which a coin slides and compares it with an eraser. The challenge moves B from 5 cm to 9 cm from the hinge, into the second arm of its holder.

## 🧰 Build and trial

Work indoors on a plastic tray. The finished truck stays together and can be played with again.

- **Body.** A closed box carries the bed. A rinsed one litre drink carton stands in front of it as the cab. Double-sided tape joins them and two long strips of wide plastic tape cover the whole underside, so the tape ties both parts together and the box can stand in a splash. Drink cartons differ. One about 16 cm tall and 9 cm wide looks right.
- **Bed and hinge.** The bed is a low box or lid with one short wall cut free at both corners and folded down. The folded wall is glued to the left end of the box, so the hinge is one single-layer fold along the lower edge of the bed. No glue crosses the fold and no tape lies in the path of the load. The low walls stiffen the floor. An earlier version used a flat board and a strip of tape.
- **Overhang.** The bed sticks out 25 mm on one side only, over the pad of B. Its other long side stays 5 mm inside the box, so it swings past the scale without rubbing.
- **Holder for B.** One folded strip of card has a glued field in the middle and an arm on each side. The wings of B rest on the top edge of the arm, so the card carries the push. Before, tape did. The child sets the height with the real, dry syringe before any water is used. The arm opens, so B lifts out for emptying and drying, and the other arm puts B at 9 cm without measuring or gluing again. The channel is 18 mm wide for a barrel of 17 mm. For a thicker syringe fold the strip round the barrel and ignore the printed lines. The wings have to be longer than the channel is wide.
- **Wet joints.** Both ends of the tube stay in the open above the tray, 4 cm below the holder. Glue is used only on parts that stay dry. The wheels hold with double-sided tape.
- **Wheels.** The four caps are fixed on purpose. The child reads a scale beside a truck joined to a tube, so it must not roll away. Choose equal caps about 4 cm wide.

The child reads the scale, B and A from one seat. The scale starts at the hinge, so its line lies on the top edge of the box and the angle is read at the lower edge of the bed. The walls hide the marks above that edge, so the child counts up from the nearest number below it. Without a printer, tape on a school protractor and draw the holder from the sizes in step 1.

Fill A from a bowl, purge the 35 cm tube, refill A with the end of the tube under water and press it to 7 ml. Connect B under water with its plunger fully in. An adult checks both joints. Dry B before it goes into the card holder. Its pad must touch the level bed without lifting it. A gap there wastes part of the first dose and can change which dose looks biggest. A strip of card under the wings closes it. The marks on A replace a separate ruler. The plunger stays put by friction, so the child can stop at 5, 3 and 1 ml and read at leisure.

Allow 45–70 minutes. An earlier desk estimate was shorter: parts 10, body 5, windows and wheels 7, bed 4, scale 3, holder 5, filling and joining 10, putting B in 2, three doses 9 and two loads 5. This is an estimate, not a timed build. The adult checks two joints and stays near the water, about 5 minutes of work. A child of 10 does everything else alone with scissors. No awl or knife is needed.

Use only clean, needle-free oral syringes, a snug tube and cold water, with an adult nearby. Keep fingers off the bed and the hinge. Stop if a plunger sticks or a joint drips. Snug-fit tubing follows the [TeachEngineering material guidance](https://www.teachengineering.org/activities/viewmaterials/wpi_hydraulic_arm_challenge). The coin slides off the open left end onto the tray. An eraser still on the bed at 1 ml is a valid result. After play empty the syringes over a sink and dry them apart from the truck.

Material estimate is CZK 10–30 for tape and tubing with reclaimed boxes, carton and caps and borrowed tools. No purchase or family trial was recorded.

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

The scale has a mark for every degree at a radius of 10 cm. Its zero sits level with the hinge and the top of the box. The tip of B ends 3.95 cm above the tray. Each wing rests 0.35 cm on the holder, whose top edge lies 0.60 cm below the bed. The holder ends 4.45 cm above the tip. The bed covers the pad with 5.6 mm to spare and passes the carton with 0.87 cm to spare. The 35 cm tube leaves B away from the wheels and makes one loop on the tray.

The guide prints none of these angles. The first and second dose differ by only about 2° in the model, so a careless zero, a twisted bed or a sticky plunger can swap them. The first and third differ by about 5°. At 9 cm the doses differ by less than 1° and the child compares the size of the tilts instead. Real tilts, wear of the folded hinge, strength of the holder, grip of the tube and the sliding angles remain pending physical trials.

## 🔬 Checked science

- Pressure applied to an enclosed liquid reaches a second piston, as in hydraulic brakes.[^pressure]
- Two equal bores move equal volumes over equal travel in the ideal calculation, without leaks or trapped air. The real model may show small differences.[^model]
- The falling gain per dose and the shift of the contact point are right-triangle geometry of this model, calculated above. The door on the card follows the same rule: moving it by the same 10 cm turns it more when the hand is nearer the hinge.

## 📝 Changelog

- **v5.1** — Show one coin on the bed instead of a stack.
- **v5.0** — Give *Hydraulic dump truck* a cab from a juice carton with printed windows, a bed with walls and a folded hinge. Rest syringe B in a folded double holder and move it to the second arm for the challenge. Tape the underside against water. Read the tilt at the lower edge of the bed. Redraw the pictures and the template and set the time to 45–70 minutes.
- **v4.0** — Add a simpler start and a link to *Mirror arm*. Redraw the illustrations in the shared style. Rearrange the picture guide into 10 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Bed, ridge and angle scale* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Hydraulic dump truck* and revise the trial heading.
- **v1.0** — Introduce *Hydraulic dump truck* as a Czech and English activity card with illustrations, a checked 3D model.

[^pressure]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "Hydraulic brakes use Pascal’s principle." Fetched 2026-12-20.

[^model]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "an incompressible fluid in a U-tube fitted with a movable piston on each side." Fetched 2026-12-20.
