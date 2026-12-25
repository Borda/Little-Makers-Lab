# 💧 Connected vessels

Can the water stand higher on one side when that end of the tube is higher? Each upright arm acts as a vessel. The bend connects them without joints. Compare the two water surfaces at rest, measuring from the same tray floor. This separates the height of each opening from the height of the water beneath it.

## 🧪 Family trial

1. Lay a sturdy box with its largest face up and cover its lower edge with plastic tape. Draw two upright lines 16 cm apart, the first one 5 cm from the left edge.
2. Fold a 6 × 8 cm piece of thin card over both edges of the wide cardboard strip. This is the slider, and folding it round the real strip needs no measuring. Glue the 2 × 18 cm strip on the right line and the 5 × 18 cm strip on top of it, both level with the top of the box. The overhanging edges stay free of glue, so the slider can hook behind them.
3. Measure from the bottom edge of the box and mark 15 and 24 cm on the left and on the rail, then 25, 26, 27 and 28 cm on the rail. The marks are 4 cm wide, so they stay visible behind the tube.
4. Slip the slider on from the top. Line up its top edge with each mark from 24 to 28 cm and push the skewer through the rail and the box just below it. The box lies on its back, and nobody reaches inside. The skewer becomes the peg.
5. Use a clean, flexible 54 cm tube with an 8 mm bore. Tape one end to the slider with its rim level with the top edge. Lay a full, closed 0.5 l bottle in the box and stand it on a level plastic spill tray indoors. Rest the slider on the peg at 24 cm and tape the left rim to the box at the 24 cm mark. Check that the U bends smoothly without flattening and hangs clear of the tray.
6. Tint the water with a little watercolour paint so the levels show up. With an adult beside them, the child drips it into the left opening until it reaches the 15 cm marks. The slider and the rail at the right stay dry. The 30 ml supply includes spare water. Tap out bubbles. If the water ends up above the marks, draw new marks at the two levels and measure from those.
7. Draw a guess in the empty tubes on the card. Hold the slider from below, move the peg and rest the slider on it, first at 26 cm and then at 28 cm. Keep the same water and the left rim. Moving the peg back to 24 cm resets the test.
8. Wait until the water is still. Put the ruler's zero at the 15 cm mark, to the left of the right-hand tube because the peg is on its other side. Read both surfaces at eye level in millimetres. Measuring from a pencil mark avoids the blank strip before zero on many rulers. In the first position both readings are 0.
9. Stop on spills and wipe up at once. If water is lost, return the slider to 24 cm and refill to the marks. Empty the tube and tray after the activity. The rail, slider and peg stay on the box for the next time.

The simpler start leaves out the rail. The right end is taped to the box and retaped once.

The card does not show the result before the test. The opening picture shows the starting position, the small pictures leave out the water after the lift, and the row of tubes under the explanation is left empty for a drawn guess. Construction step 8 shows a reading of 5 mm as an example of using the ruler. It belongs to a right rim at 25 cm, so it gives away neither tested height.

## 📐 Model

The [model](scripts/connected_vessels.py) uses a bend of radius 8 cm that comes forward by the thickness of the rail and the slider. Its [dimensions](dimensions.yaml) leave a 36 cm water column measured along the bore, or about 18 ml. The model fixes the surfaces at the same height and preserves the filled length as the bend rises. Real tubing may bend differently.

The Blender fit check measured the following clearances to the tray floor. For each pose, the measured centreline lengths of tube and water were within 0.001 cm of 54 and 36 cm. The saved view uses the starting position with both rims at 24 cm. The pencil lines and marks are part of the model. Blue distinguishes the water in the illustrations.

| Right rim height (cm) | Slider from–to (cm) | Drawn water height (cm) | Clearance under bend (cm) |
| --------------------- | ------------------- | ----------------------- | ------------------------- |
| 24                    | 18–24               | 15                      | 1.071                     |
| 26                    | 20–26               | 16                      | 2.071                     |
| 28                    | 22–28               | 17                      | 3.071                     |
| 25                    | 19–25               | 15.5                    | 1.571                     |

The folded edges of the slider reach 1.07 cm behind the rail and stay 0.53 cm from its foot. The holes are 1 cm apart, 1.2 cm to the right of the tube wall. The skewer passes the rail and the wall of the box, so it rests at two points. In every pose the slider stays above the water level.

The model also weighs the stand. An empty box of about 130 g would tip forward when pulled with about 25 g at a height of 28 cm. With the closed 0.5 l bottle on its floor, it takes about 137 g forward and 302 g sideways. The full tube is included. The weight of the box is an estimate.

Only geometry has been checked. Kinking, sliding, the grip of the glue and the peg, tape adhesion, the tint, visibility, settling, the estimated 30–55 minutes and suitability for ages 7–12 need a family trial.

## 📚 Sources and supplies

- [Stony Brook University’s equilibrium tubes](https://labdemos.physics.sunysb.edu/f.-fluid-mechanics/f1.-pressure-in-static-fluids/water-seeks-its-own-level) illustrate how depth determines water pressure. We vary one rim of a single tube with both surfaces open to air.
- [Louisiana State University’s teaching lab safety rules](https://apa.lsu.edu/ehs/safety/research/general_teaching_labs_safety_rules.php) call for reporting spills immediately and prohibit mouth suction when pipetting. Follow the [family water guidance](../../guide/langs/en.md) and have an adult beside the child who fills the tube from above with a dropper. Never use mouth suction.
- Clear 8 × 10 mm tubing was listed at CZK 35 per metre. Allow about CZK 40 with tape if buying a metre and reusing a box, cardboard, thin card, skewer, glue, bottle, tray, cup, ruler, pencil, scissors and dropper. Ask for a 54 cm offcut or have an adult prepare it beforehand. An adult also cuts the two cardboard strips and a 6 cm piece from the pointed end of a skewer. This estimate excludes delivery. No purchase or physical test is recorded.

## 🔬 Checked science

- Water in connected open tubes stands at the same level whatever their shape.[^1]
- In still water the pressure depends only on depth, not on the shape of the container.[^2]
- The pressure at a depth is the air pressure plus the pressure from the weight of the water above, so a taller column pushes harder below.[^3]
- Connected tubes of different shapes settle at the same water level.[^4] The watering can is an application of this rule. The body and spout must both be open to the air and connected below the water surface.

## 📝 Changelog

- **v4.0** — Rebuild the holder in *Connected vessels*. The right end of the tube sits on a card slider that moves on a cardboard rail and rests on a skewer peg at every centimetre from 24 to 28 cm. Weigh the box down with a bottle and cover its lower edge. Redraw the pictures and add a building step. Set the time to 40–65 minutes. Let an adult pierce the peg holes with an awl.
- **v3.0** — Add a simpler start and a link to *Siphon over the rim*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Connected vessels* and revise the trial instructions.
- **v1.1** — Cite Stony Brook’s demonstration of equal water levels and pressure at depth.
- Drop shop and craft supervision links and keep the practical notes.
- Source liquid levels and explain the open watering-can analogy.
- **v1.1** — Cite LSU’s rules on spills and pipetting.
- **v1.1** — Add checked-science sources, reword the question and steps, and flag the unverified watering-can example.
- **v1.0** — Introduce *Connected vessels* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: F1-06 Water Seeks Its Own Level, Stony Brook University Physics Lab Demo. <https://labdemos.physics.sunysb.edu/f.-fluid-mechanics/f1.-pressure-in-static-fluids/water-seeks-its-own-level>. "The water level in the four different tubes is the same" Fetched 2026-12-20.

[^2]: F1-06 Water Seeks Its Own Level, Stony Brook University Physics Lab Demo. <https://labdemos.physics.sunysb.edu/f.-fluid-mechanics/f1.-pressure-in-static-fluids/water-seeks-its-own-level>. "pressure is dependent only on depth, not the shape of the container." Fetched 2026-12-20.

[^3]: 14.1 Fluids, Density, and Pressure, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-1-fluids-density-and-pressure>. "the pressure of the atmosphere plus the pressure due to the weight of the fluid" Fetched 2026-12-15.

[^4]: Statics of Fluids, Fluid Level Tubes, University of Colorado Boulder Physics Undergraduate Labs. <https://physicslabs.colorado.edu/demos/fluid-mechanics/statics-of-fluids/>. "Connected tubes of different shapes (straight, zigzag, spiral, S-curve) all equilibrate to the same water level" Fetched 2026-12-16.
