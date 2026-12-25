# 🚗 Hydraulic gate

A needle-free water circuit works a tabletop barrier that turns on a skewer through a gatehouse box. The child loads a toy car with bricks and finds the smallest measured push that lets the tall load pass, using one lane and one car. [Hydraulic lift](../hydraulic-lift/README.md) measures linear output, while [Cable round a corner](../corner-cable/README.md) redirects tension and measures the barrier's free tip. This guide measures clearance at the lane and tests actual passage.

## 🏗️ Construction

- **Base.** One 30 × 21 cm piece of corrugated board carries the box, rest D and the lane, so the finished gate lifts in one piece. It also reaches in front of the box, so pressing A does not tip it.
- **Axle.** A 3 mm skewer runs through both walls of the box, 8 cm apart, and stays still. A piece of paper straw in the barrier turns on it. Rings of tape at both ends keep it in place. This replaces the split pin considered first: a pin through one wall wobbles, needs an awl and holds the barrier on edge, where the flat plunger end has nothing to land on.
- **Barrier.** One folded strip makes a closed tube, 16 cm long and 2.5 × 1 cm in section. It is stiffer than a flat strip and hides the coin that closes the gate.
- **Mount.** The push of B acts upwards. Its wings hook under two blocks of doubled corrugated board glued to the box. The tapes only keep the barrel close. One wing of A rests on the top edge of the box, which carries the push of the hand.
- **Rest D.** Four glued feet hold it on the base.

These are design reasons. Nobody has measured strength or wear.

### Joints that can get wet

- Both tube joints sit in front of the box. Drips fall on the plastic tape that covers the near corner of box and base.
- Syringes are filled and joined away from the model, over the tray. The child wipes everything dry before the base goes on it.
- Glue is used only on dry card before filling. The syringes are held by plastic tape and peel off for emptying and drying.
- The barrier, rest D and the far part of the base are bare card. Wipe a drip at once and never leave the base in a puddle. If the base is to be kept for long, cover all of it with plastic tape.

## 🧪 Family trial

Work indoors on a level tray at least 32 × 23 cm. The child builds the dry gate first and hangs the barrier so it rocks freely. B is fitted dry with its plunger at 1 ml on the cross, and a line above its wings sets the place of the two blocks. This suits syringes of other lengths as long as B fits on the box.

The child fills A and the 28 cm tube over a bowl, leaves 7 ml in A and connects the empty B under water, as in Hydraulic lift. An adult checks both joints. The child tapes A 2 cm from the left edge of the box, presses it to 6 ml and mounts B under its blocks with the pad on the cross. Folded paper fills a small gap. If B stands too far out, pull A until the barrier rests on D and count 1, 2 and 3 ml from there.

The closed barrier is 3 cm high, so a bare toy car may pass under it. Bricks raise the car to 4–5 cm and give the child a choice that changes the result. Hold A at 5, 4 and 3 ml. Measure from the base to the underside of the barrier at the lane edge nearer the axle, move the ruler away and try to pass without touching. The plungers normally stay where they are left. The short end meeting the base is the stop. Stop pushing too if a plunger sticks or water escapes. Use clean needle-free oral syringes and cold water, keep eyes clear of the tube and wipe up spills.

Allow 60–95 minutes. An earlier desk estimate was shorter: parts 8, barrier 8, gatehouse 8, axle and rest 6, place for B 5, filling and joining 11, mounting 5, loading and trial 9. This is an estimate, not a timed build. The blocks dry while the child fills A. The adult checks two joints and stays near the water, about 5 minutes. The child does all the cutting and piercing. The hardest cut is the outline of the base in corrugated board, which a parcel lid of about the same size saves.

The `easier` line keeps the dry gate: a finger on the short end replaces the water.

The family previously approved borrowing the dedicated syringes and tubing for Hydraulic lift. Estimate CZK 10–40 for reused cardboard, thin card, a skewer, a straw, tape and water if a matching longer tube is available. A physical trial must still establish that the straw turns freely, the coin closes the gate, the glued blocks hold and friction keeps the plungers still during a measurement.

## 📐 Geometry

The [geometry model](scripts/hydraulic_gate.py) reads [centimetres](dimensions.yaml). The flat pad of B meets the tilted barrier at its edge nearest the axle, 3.08 cm away instead of 4 cm, so the model uses that contact. It assumes a 15 mm bore, a stiff barrier and an ideal liquid stroke. Heights start at the top of the base.

| Pressed from A (ml) | A shows (ml) | Turn of the barrier (°) | Gap at the lane edge (mm) | Short end above the base (mm) |
| ------------------: | -----------: | ----------------------: | ------------------------: | ----------------------------: |
|                   1 |            5 |                    10.6 |                      38.3 |                          20.9 |
|                   2 |            4 |                    20.7 |                      46.7 |                          12.6 |
|                   3 |            3 |                    30.0 |                      55.2 |                           5.7 |

The short end meets the base after 4.08 ml. A load of 4–4.6 cm should clear at 2 ml and one up to 5 cm at 3 ml. The tube measures 28.00 cm with a 2.5 cm bend radius and stays on the face of the box. The wings of B, 3 cm across in the model, hook 0.5 cm under each block. The plunger pad clears the box by 0.3 mm, so a larger pad may rub on it lightly. A narrower bore, trapped air, friction, a flexible tube and a bending barrier change these values. The guide prints no expected height.

Only geometry has been checked.

## 🔬 Checked science

- In a liquid-filled hydraulic system a push at one piston changes the pressure at the other piston. An output piston can press on a lever to lift a barrier.[^1]
- Car brakes use fluid to transmit pressure from an input piston to wheel cylinders.[^2]

## 📝 Changelog

- **v5.0** — Turn *Hydraulic gate* into a toy that lifts in one piece. The barrier is a folded tube with a hidden coin and turns on a skewer through a gatehouse box. The wings of B hook under two glued blocks. Box, rest and lane share one base. Replace the template, redraw the pictures in 10 steps instead of 11 and set the time to 60–95 minutes.
- **v4.0** — Add a simpler start and a link to *Hydraulic dump truck*. Set the time to 45 minutes instead of 40. Redraw the illustrations in the shared style. Rearrange the picture guide into 11 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Barrier and lane* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Hydraulic gate* and revise the construction steps.
- **v1.0** — Introduce *Hydraulic gate* with a taped pivot, syringe setup and a marked lane for clearance readings.

[^1]: Pascal’s Principle and Hydraulics, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "A change in pressure applied to an enclosed fluid is transmitted undiminished to all portions of the fluid and to the walls of its container." Fetched 2026-12-20.

[^2]: Pascal's Principle and Hydraulics, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "Pressure created in the pedal cylinder is transmitted to the four wheel cylinders." Fetched 2026-12-20.
