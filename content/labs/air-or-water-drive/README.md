# 💧 Air or water drive

The child lifts the same 50 g of rice with the same 3 ml push, first with air and then with water in one pair of syringes, and compares how high the arm rises in millimetres. [Air spring in a syringe](../syringe-spring/README.md) shows the rebound of one sealed plunger. [Hydraulic lift](../hydraulic-lift/README.md) measures an unloaded water stroke. Here the load makes the difference between the two fillings visible. The trail goes on to [Hydraulic gate](../hydraulic-gate/README.md), which uses the same box and syringes.

## 🧪 Family trial

The arm is one strip of cardboard, 17 × 5 cm, with a fold 5 cm from one end. The short part is taped to the top of the box and the long part rests on the plunger of B. A folded card scale with a line every 5 mm stands behind its end. Both can be cut from the printed sheet or drawn with a ruler from the sizes in the first two stages.

Every run starts with A at 7 ml and B pushed fully in at 0 ml. The closed plunger of B carries the rice before the push, so the start needs no shims and the arm returns to the same zero with either filling. The child holds the box, because the push lands in front of its base, presses A slowly to 4 ml and reads the line at the lower edge of the arm’s end. Pulling A back to 7 ml resets the arm.

For the water run the child peels off both syringes, fills A over the tray, purges the tube, refills A to 7 ml with the tube end under water and joins the empty B under water. An adult checks both joints. The syringes go back to the same two marks with their wings on the top edge of the box. Use the same bag of rice, start mark and push. Keep faces away from the tube, stop at resistance or a leak, and wipe spills.

The family previously approved borrowing the two oral dosing syringes and the tubing for the lift. Kitchen scales for the rice are borrowed. The extra cardboard, tape and rice are estimated at CZK 5–30 with a reused box. No wet trial has been made. Plunger friction, the grip of the tube, the stiffness of the fold and the real difference between the fillings still need one.

## 📐 Geometry

The [geometry model](scripts/air_or_water_drive.py) uses the [dimensions](dimensions.yaml), including the nominal 15 mm syringe bore from Hydraulic lift. The measured start pose has the pad of B 6.4 mm above the box and the arm at 9.0°. The zero line is then 17.9 cm above the tray, the arm covers the whole pad and the flap clears the pad of A. The 24 cm tube hangs 7 mm above the tray. The model holds only for the start pose. The two rises below are calculated.

| Filling | B rises (mm) | Arm end rises (mm) | Arm angle (°) |
| ------- | ------------ | ------------------ | ------------- |
| Water   | 17.0         | 41                 | 30.1          |
| Air     | 13.5         | 34                 | 26.3          |

The water row is an ideal 3 ml transfer. The air row subtracts 0.6 ml, the amount by which the weight of the rice alone would squeeze the 10 ml of air in A and the tube at room pressure. Friction in B adds to the pressure that the air needs and should lower the air reading further. The 20 mm in the picture of stage 6 is a reading example, not a prediction.

## 🔬 Checked science

- Air under a push occupies less volume and its pressure increases. It can expand again when the opposing pressure falls.[^1]
- Hydraulic systems work through liquid that is treated as incompressible. Water in real tubing compresses far less readily than air, and the size of the difference here depends on load and friction.[^2]
- The air in a hollow ball compresses when the ball strikes the floor and expands again while it rebounds.[^3]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Hydraulic gate*. Set the time to 45 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 10 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Arm and angle scale* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Air or water drive* and revise the trial heading.
- **v1.0** — Introduce *Air or water drive* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: Boyle's Law, University of Texas at Austin. <https://ch301.cm.utexas.edu/gases/gas-laws/boyles-law.html>. "the pressure (P) of a gas is inversely proportional to the volume (V)." Fetched 2026-12-20.

[^2]: Pascal's Principle and Hydraulics, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "It consists of an incompressible fluid in a U-tube fitted with a movable piston on each side." Fetched 2026-12-20.

[^3]: Play Ball, Bouncing the Ball, Houston Teachers Institute, University of Houston. <https://www.uh.edu/honors/resources-for-teachers/houston-teachers-institute/other-resources/pdfs/2003/the-science-in-science-fiction/barnwell.03.science-in-sci-fi.pdf#page=14>. "the more its original energy will be stored in the compressed air inside." Fetched 2026-12-20.
