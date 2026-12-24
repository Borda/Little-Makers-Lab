# 🟠 Discovering pi

How many times does the width of a lid fit around its rim, and does a larger lid fit more? The [constant perimeter activity](../constant-perimeter/README.md) keeps a fence length fixed and varies the area. Here both lengths change. A child folds one trip around each of three circular lids into parts as long as the lid is wide and counts the whole parts.

## 🧪 Family trial

Use three clean, undamaged plastic lids of different diameters between 5 and 9 cm. Look for a straight side about 1 cm high with no tabs or ridges. A strip that stands a little above the side still measures the turn. Work at a table indoors. Supervise cutting while seated, use round-tipped scissors and stop if a lid cracks.

- Before measuring, predict the count for a small and a large lid. Draw and cut three strips from the same A4 sheet, each 29.7 cm long and 1 cm wide.
- Wrap a strip once around the side, pull it snug and hold the overlap with a finger. Mark where it meets its start and cut there. The strip is now as long as the rim.
- Hold the start on the edge of the lid and swing the other end to find the widest crossing. Near the middle the crossing changes little, so a small error in direction does no harm. Bend the strip over the opposite edge.
- Fold the rest back and forth into parts of the same length. Count the whole parts and leave the short piece on. Compare the three folded strips with the prediction.
- A gap under the paper adds length. A crossing away from the middle makes the parts too short. Either makes the short piece longer. Repeat a surprising strip before comparing it with the others.

The count needs no division, so ages 7–9 can finish the main activity. Ages 10–12 measure the opened strip and the lid in millimetres and divide the two lengths.

[NASA’s explanation of pi](https://www.nasa.gov/learning-resources/what-is-pi/) explains why the quotient for a circle is π, about 3.14. In the [comparison drawing](drawings/diameters.svg), each strip is opened flat. Three parts are as long as the lid is wide and the dark piece is the rest.

Allow an estimated 30 minutes for ages 7–12. That covers ten minutes for drawing and cutting the strips and about six minutes for each lid. Reusing an old printout and lids with a borrowed pencil, ruler and scissors gives an estimated extra cost of CZK 0. No purchases or timings have been recorded.

## 📐 Geometry

The [model](scripts/measuring_pi.py) checks the diameter and follows the 256 edges of each circular rim. It measures the strip mesh from the start to the mark and verifies closure and total length, including at least 1 cm of spare paper. The largest lid keeps the strip in the render. These [example dimensions](dimensions.yaml) are optional.

| Outside diameter (cm) | One turn on the mesh (cm) | Paper cut off (cm) | Short piece after three parts (cm) |
| --------------------: | ------------------------: | -----------------: | ---------------------------------: |
|                     5 |                    15.708 |             13.992 |                              0.708 |
|                     7 |                    21.991 |              7.709 |                              0.991 |
|                     9 |                    28.274 |              1.426 |                              1.274 |

These are geometry checks from `make model measuring-pi`. Each polygonal turn differs from π times the diameter by less than 0.001 cm. The fit calculation treats the paper as a surface. The last column is one turn minus three diameters. Real paper thickness, tension and the accuracy of the mark can change the reading. Simulation, a physical trial and a child-led test are pending.

## 🔬 Checked science

- The circumference divided by the diameter is the same number, pi, for every circle, big or small.[^1] Paper strips give a scatter around it because of slack and an off-centre diameter, so the short pieces and the quotients will not match exactly. The card therefore asks for whole parts.
- Pi is about 3.14 for everyday work.[^2] The card says "about 3.14" because pi never ends.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Clay cross-sections*. Set the suggested age to 7–12 instead of 10–12. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Add a picture guide of 4 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Discovering pi* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Replace inaccessible sources for *Discovering pi* and update the supporting notes.
- **v1.1** — Rewrite the reason around pi and add checked-science sources on the circle ratio.
- **v1.0** — Introduce *Discovering pi* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: What Is Pi?, NASA. <https://www.nasa.gov/learning-resources/what-is-pi/>. "Pi is the circumference of a circle divided by the circle’s diameter." Fetched 2026-12-15.

[^2]: What Is Pi?, NASA. <https://www.nasa.gov/learning-resources/what-is-pi/>. "Usually, the approximation of 3.14 is precise enough." Fetched 2026-12-15.
