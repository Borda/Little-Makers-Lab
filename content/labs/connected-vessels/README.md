# 💧 Connected vessels

Can the water stand higher on one side when that end of the tube is higher? Each upright arm acts as a vessel. The bend connects them without joints. Compare the two water surfaces at rest, measuring from the same tray floor. This separates the height of each opening from the height of the water beneath it.

## 🧪 Family trial

1. Set a sturdy box upright on a level plastic spill tray indoors. Use a clean, flexible 54 cm tube with an 8 mm bore. Check that the U bends smoothly without flattening. Tape the two open ends to the box, with their centres 16 cm apart and both rims 24 cm above the tray floor.
2. Predict which surface will be higher when the right rim moves up. An adult uses a dropper to fill from above until the water reaches 15 cm above the tray floor. The 30 ml supply includes spare water. Tap out bubbles and check that both ends are open.
3. Read both surfaces at eye level once still. Move only the right rim vertically, first to 26 cm and then to 28 cm. Keep the same water, left rim and horizontal spacing. Record both readings each time and compare with the prediction. Try 25 cm as an extra prediction.
4. Stop on spills and wipe up at once. If water is lost, reset the initial fill with both rims at 24 cm. Empty the tube and tray after the activity.

## 📐 Model

The [model](scripts/connected_vessels.py) uses a semicircular bend of radius 8 cm. Its [dimensions](dimensions.yaml) leave a 36 cm water column measured along the bore, or about 18 ml. The model fixes the surfaces at the same height and preserves the filled length as the bend rises. Real tubing may bend differently.

The Blender fit check measured the following clearances to the tray floor. For each pose, the measured centreline lengths of tube and water were within 0.002 cm of 54 and 36 cm. The saved view uses the second trial. Blue distinguishes the water in the illustrations.

| Right rim height (cm) | Drawn water height (cm) | Clearance under bend (cm) |
| --------------------- | ----------------------- | ------------------------- |
| 24                    | 15                      | 1.066                     |
| 26                    | 16                      | 2.066                     |
| 28                    | 17                      | 3.066                     |
| 25                    | 15.5                    | 1.566                     |

Only geometry has been checked. Kinking, tape adhesion, visibility, settling, the estimated 25 minutes and suitability for ages 7–12 need a family trial.

## 📚 Sources and supplies

- [Stony Brook University’s equilibrium tubes](https://labdemos.physics.sunysb.edu/f.-fluid-mechanics/f1.-pressure-in-static-fluids/water-seeks-its-own-level) illustrate how depth determines water pressure. We vary one rim of a single tube with both surfaces open to air.
- [Louisiana State University’s teaching lab safety rules](https://apa.lsu.edu/ehs/safety/research/general_teaching_labs_safety_rules.php) call for reporting spills immediately and prohibit mouth suction when pipetting. Follow the [family water guidance](../../guide/langs/en.md) and have an adult fill the tube from above with a dropper. Never use mouth suction.
- Clear 8 × 10 mm tubing was listed at CZK 35 per metre. Allow about CZK 40 with tape if buying a metre and reusing a box, tray, ruler and dropper. Ask for a 54 cm offcut or have an adult prepare it beforehand. This estimate excludes delivery. No purchase or physical test is recorded.

## 🔬 Checked science

- Water in connected open tubes stands at the same level whatever their shape.[^1]
- In still water the pressure depends only on depth, not on the shape of the container.[^2]
- The pressure at a depth is the air pressure plus the pressure from the weight of the water above, so a taller column pushes harder below.[^3]
- Connected tubes of different shapes settle at the same water level.[^4] The watering can is an application of this rule. The body and spout must both be open to the air and connected below the water surface.

## 📝 Changelog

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
