# 💧 Connected vessels

Can the water stand higher on one side when that end of the tube is higher? Each upright arm acts as a vessel. The bend connects them without joints. Compare the two water surfaces at rest, measuring from the same tray floor. This separates the height of each opening from the height of the water beneath it.

## 🧪 Family trial

1. Lay a sturdy box with its largest face up. Draw two upright lines 16 cm apart, the first one 5 cm from the left edge. Measure from the bottom edge of the box and mark 15 and 24 cm on both lines, then 26 and 28 cm on the right line. The marks are 4 cm wide, so they stay visible behind the tube.
2. Stand the box on a level plastic spill tray indoors. Use a clean, flexible 54 cm tube with an 8 mm bore. Tape both open ends with their rims at the 24 cm marks. Check that the U bends smoothly without flattening and hangs clear of the tray.
3. Tint the water with a little watercolour paint so the levels show up. With an adult beside them, the child drips it in from above until it reaches the 15 cm marks. The 30 ml supply includes spare water. Tap out bubbles. If the water ends up above the marks, draw new marks at the two levels and measure from those.
4. Draw a guess in the empty tubes on the card. While an adult steadies the box, move only the right rim, first to 26 cm and then to 28 cm. Hold the end upright before peeling the tape. Keep the same water and the left rim.
5. Wait until the water is still. Put the ruler's zero at the 15 cm mark and read both surfaces at eye level in millimetres. Measuring from a pencil mark avoids the blank strip before zero on many rulers. In the first position both readings are 0.
6. Stop on spills and wipe up at once. If water is lost, return both rims to 24 cm and refill to the marks. Empty the tube and tray after the activity.

The card does not show the result before the test. The opening picture shows the starting position, the small pictures hide the water after the lift, and the row of tubes under the explanation is left empty for a drawn guess. Construction step 7 shows a reading of 5 mm as an example of using the ruler. It belongs to a right rim at 25 cm, so it gives away neither tested height.

## 📐 Model

The [model](scripts/connected_vessels.py) uses a semicircular bend of radius 8 cm. Its [dimensions](dimensions.yaml) leave a 36 cm water column measured along the bore, or about 18 ml. The model fixes the surfaces at the same height and preserves the filled length as the bend rises. Real tubing may bend differently.

The Blender fit check measured the following clearances to the tray floor. For each pose, the measured centreline lengths of tube and water were within 0.002 cm of 54 and 36 cm. The saved view uses the starting position with both rims at 24 cm. The pencil lines and marks are part of the model. Blue distinguishes the water in the illustrations.

| Right rim height (cm) | Drawn water height (cm) | Clearance under bend (cm) |
| --------------------- | ----------------------- | ------------------------- |
| 24                    | 15                      | 1.066                     |
| 26                    | 16                      | 2.066                     |
| 28                    | 17                      | 3.066                     |
| 25                    | 15.5                    | 1.566                     |

Only geometry has been checked. Kinking, tape adhesion and removal, the tint, visibility, settling, the estimated 25 minutes and suitability for ages 7–12 need a family trial.

## 📚 Sources and supplies

- [Stony Brook University’s equilibrium tubes](https://labdemos.physics.sunysb.edu/f.-fluid-mechanics/f1.-pressure-in-static-fluids/water-seeks-its-own-level) illustrate how depth determines water pressure. We vary one rim of a single tube with both surfaces open to air.
- [Louisiana State University’s teaching lab safety rules](https://apa.lsu.edu/ehs/safety/research/general_teaching_labs_safety_rules.php) call for reporting spills immediately and prohibit mouth suction when pipetting. Follow the [family water guidance](../../guide/langs/en.md) and have an adult beside the child who fills the tube from above with a dropper. Never use mouth suction.
- Clear 8 × 10 mm tubing was listed at CZK 35 per metre. Allow about CZK 40 with tape if buying a metre and reusing a box, tray, cup, ruler, pencil and dropper. Ask for a 54 cm offcut or have an adult prepare it beforehand. This estimate excludes delivery. No purchase or physical test is recorded.

## 🔬 Checked science

- Water in connected open tubes stands at the same level whatever their shape.[^1]
- In still water the pressure depends only on depth, not on the shape of the container.[^2]
- The pressure at a depth is the air pressure plus the pressure from the weight of the water above, so a taller column pushes harder below.[^3]
- Connected tubes of different shapes settle at the same water level.[^4] The watering can is an application of this rule. The body and spout must both be open to the air and connected below the water surface.

## 📝 Changelog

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
