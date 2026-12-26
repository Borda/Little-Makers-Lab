# 💧 Air or water drive

The child lifts the same 50 g of rice with the same 3 ml push, first with air and then with water in one pair of syringes, and compares how high the arm rises in millimetres. [Air spring in a syringe](../syringe-spring/README.md) shows the rebound of one sealed plunger. [Hydraulic lift](../hydraulic-lift/README.md) measures an unloaded water stroke. Here the load makes the difference between the two fillings visible. The trail goes on to [Hydraulic gate](../hydraulic-gate/README.md), which uses the same syringes.

## 🧪 Family trial

The syringes stand in a box without its front wall. Two slots in its top and two in a shelf 11 cm above the floor open at the front edge, so A and B slide in with the tube already on them. Their wings rest on the top of the box and the shelf keeps the barrels upright. Nothing is taped to a syringe, so both come out for filling and go back to the same place. The slots are 18 mm wide for a barrel about 17 mm across. A family with other syringes traces its own barrel.

The arm is a strip of cardboard, 25 × 5 cm, folded in half round a skewer and glued to itself. The last centimetre by the skewer stays free of glue, so the arm turns on the skewer. A folded holder glued and taped between the slots carries the skewer, and two balls of modelling clay keep it in. A folded card scale with a line every 5 mm stands behind the end of the arm. The shelf, scale and holder can be cut from the printed sheet or drawn with a ruler from the sizes in the stages. The finished rig stays in one piece and can be used again with any filling.

Every run starts with A at 7 ml and B pushed fully in at 0 ml. The closed plunger of B carries the rice before the push, so the start needs no shims and the arm returns to the same zero with either filling. The child holds the box, presses A slowly to 4 ml and reads the line at the lower edge of the arm’s end. Pulling A back to 7 ml resets the arm.

For the water run the child lifts the arm, slides both syringes out, fills A over the tray, purges the tube, refills A to 7 ml with the tube end under water and joins the empty B under water. An adult checks both joints. The dried syringes go back into the same slots. Use the same bag of rice, start mark and push. Keep faces away from the tube, stop at resistance or a leak, and wipe spills.

The family previously approved borrowing the two oral dosing syringes and the tubing for the lift. Kitchen scales for the rice are borrowed. The extra cardboard, glue, skewer, modelling clay, tape and rice are estimated at CZK 20–60 with a reused box. An adult cuts out the front wall, pierces two holes, trims the skewer and checks the joints. No wet trial has been made. Plunger friction, the grip of the tube, the fit of the slots, the turn of the arm on the skewer and the real difference between the fillings still need one.

## 📐 Geometry

The [geometry model](scripts/air_or_water_drive.py) uses the [dimensions](dimensions.yaml), including the nominal 15 mm syringe bore from Hydraulic lift. The barrels leave 1 mm in each slot and at least 12 mm of cardboard stands beside it. The measured start pose has the pad of B 4.6 mm above the box and the arm at −2.3°. The arm then clears the edge of the box by 3.8 mm, so it rests on B alone. The zero line is 16.2 cm above the tray and the arm covers the whole pad. The 24 cm tube hangs 2.4 mm above the floor of the box. Two bags of rice beyond the right edge tip with 170 g cm against 540 g cm from an empty box estimated at 60 g. The model holds only for the start pose. The two rises below are calculated.

| Filling | B rises (mm) | Arm end rises (mm) | Arm angle (°) |
| ------- | ------------ | ------------------ | ------------- |
| Water   | 17.0         | 47                 | 20.1          |
| Air     | 14.6         | 41                 | 17.0          |

The water row is an ideal 3 ml transfer. The air row subtracts 0.4 ml, the amount by which the weight of the rice alone would squeeze the 10 ml of air in A and the tube at room pressure. Friction in B adds to the pressure that the air needs and should lower the air reading further. The 20 mm in the picture of stage 7 is a reading example, not a prediction.

## 🔬 Checked science

- Air under a push occupies less volume and its pressure increases. It can expand again when the opposing pressure falls.[^1]
- Hydraulic systems work through liquid that is treated as incompressible. Water in real tubing compresses far less readily than air, and the size of the difference here depends on load and friction.[^2]
- The air in a hollow ball compresses when the ball strikes the floor and expands again while it rebounds.[^3]

## 📝 Changelog

- **v5.1** — Rest the loaded arm on the edge of the box in the first walkthrough picture.
- **v5.0** — Rebuild the drive as an open frame that children can keep. The syringes slide into slots without tape and the loaded arm turns on a skewer. Replace the printed arm with a shelf and a holder. Rearrange the picture guide into 11 steps. Set the time to 55–95 minutes.
- **v4.0** — Add a simpler start and a link to *Hydraulic gate*. Set the time to 45 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 10 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Arm and angle scale* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Air or water drive* and revise the trial heading.
- **v1.0** — Introduce *Air or water drive* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: Boyle's Law, University of Texas at Austin. <https://ch301.cm.utexas.edu/gases/gas-laws/boyles-law.html>. "the pressure (P) of a gas is inversely proportional to the volume (V)." Fetched 2026-12-20.

[^2]: Pascal's Principle and Hydraulics, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "It consists of an incompressible fluid in a U-tube fitted with a movable piston on each side." Fetched 2026-12-20.

[^3]: Play Ball, Bouncing the Ball, Houston Teachers Institute, University of Houston. <https://www.uh.edu/honors/resources-for-teachers/houston-teachers-institute/other-resources/pdfs/2003/the-science-in-science-fiction/barnwell.03.science-in-sci-fi.pdf#page=14>. "the more its original energy will be stored in the compressed air inside." Fetched 2026-12-20.
