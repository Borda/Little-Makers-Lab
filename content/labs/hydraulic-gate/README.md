# 🚗 Hydraulic gate

A needle-free water circuit works a tabletop barrier. The child loads a toy car with bricks and finds the smallest measured push that lets the tall load pass, using one lane and one car. [Hydraulic lift](../hydraulic-lift/README.md) measures linear output, while [Cable round a corner](../corner-cable/README.md) redirects tension and measures the barrier's free tip. This guide measures clearance at the lane and tests actual passage.

## 🧪 Family trial

Work indoors on a level tray at least 32 cm wide. Trace the 14 × 2.5 cm barrier on corrugated cardboard and two 11 × 3 cm strips on thin card. Fold each strip into a square post 3 cm high. Turn the barrier over, stand post C with its left edge on the hinge line and tape the inside corner. The tape is the hinge. Turn both back.

The child fills A and the 28 cm tube over a bowl, leaves 7 ml in A and connects the empty B under water, as in Hydraulic lift. An adult checks both joints. Lay the box on its back and tape A 4 cm from its left edge with the wings on the top edge. Stand the box on the tray, tape the paper mat against its front and tape post C at its right corner. Post D props the short end level while B is fitted. Press A to 6 ml, rest the pad of B on the cross 4 cm from the hinge and tape its barrel to the box. Then move D under the long end and tape a coin on top, so the barrier closes by its own weight when A is pulled back.

The closed barrier is 3 cm high, so a bare toy car may pass under it. Bricks raise the car to 4–5 cm and give the child a choice that changes the result. Hold A at 5, 4 and 3 ml. Measure from the tray to the underside of the barrier at the lane edge nearer the hinge, move the ruler away and try to pass without touching. The plungers normally stay where they are left. The short end meeting the tray is the stop. Stop pushing too if a plunger sticks or water escapes. Use clean needle-free oral syringes and cold water, keep eyes clear of the tube and wipe up spills.

The family previously approved borrowing the dedicated syringes and tubing for Hydraulic lift. Estimate CZK 5–30 for reused cardboard, tape and water if a matching longer tube is available. A physical trial must still establish that the tape hinge, the coin and the fluid circuit work as described and that friction holds the plungers during a measurement.

## 📐 Geometry

The [geometry model](scripts/hydraulic_gate.py) reads [centimetres](dimensions.yaml). The flat pad of B meets the tilted barrier at its edge nearest the hinge, 3.08 cm away instead of 4 cm, so the model uses that contact. It assumes a 15 mm bore, a stiff barrier and an ideal liquid stroke.

| Pressed from A (ml) | A shows (ml) | Gap at the lane edge (mm) | Short end above the tray (mm) |
| ------------------: | -----------: | ------------------------: | ----------------------------: |
|                   1 |            5 |                      38.3 |                          20.5 |
|                   2 |            4 |                      46.5 |                          10.9 |
|                   3 |            3 |                      54.8 |                           2.1 |

The short end meets the tray after 3.27 ml. A load of 4–4.6 cm should clear at 2 ml and one up to 5 cm at 3 ml. The tube measures 28.00 cm with a 2.5 cm bend radius and stays on the face of the box. A narrower bore, trapped air, friction, a flexible tube and a bending barrier change these values. Below a bore of about 14.4 mm the short end meets the tray before 3 ml. The guide prints no expected height.

## 🔬 Checked science

- In a liquid-filled hydraulic system a push at one piston changes the pressure at the other piston. An output piston can press on a lever to lift a barrier.[^1]
- Car brakes use fluid to transmit pressure from an input piston to wheel cylinders.[^2]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Hydraulic dump truck*. Set the time to 45 minutes instead of 40. Redraw the illustrations in the shared style. Rearrange the picture guide into 11 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Barrier and lane* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Hydraulic gate* and revise the construction steps.
- **v1.0** — Introduce *Hydraulic gate* with a taped pivot, syringe setup and a marked lane for clearance readings.

[^1]: Pascal’s Principle and Hydraulics, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "A change in pressure applied to an enclosed fluid is transmitted undiminished to all portions of the fluid and to the walls of its container." Fetched 2026-12-20.

[^2]: Pascal's Principle and Hydraulics, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "Pressure created in the pedal cylinder is transmitted to the four wheel cylinders." Fetched 2026-12-20.
