# 🛞 Wheel size test

Where do a large and a small wheel get to in one turn? Children build a card measuring wheel with two wheels that fit the same handle. They guide each along one line and measure the distance between two successive contacts of the same point on the rim. [Discovering pi](../measuring-pi/README.md) instead wraps paper around stationary lids and compares the circumference with the diameter.

## 🧪 Family trial

1. Work indoors at a level table. Choose two clean, round lids of different diameters between 4 and 8 cm. A small glass or cup works too, because the lids are only traced. Let the child trace both on one piece of corrugated card, cut the wheels out along the line and trim any corner that sticks out.
2. The child lays a ruler across the widest place, draws a line, draws a second one crossways and finds the centre where they cross. A thick red line from the centre to the edge marks one point of the rim. A centre that is a little off makes the handle bob. It does not change the length of the rim.
3. The child cuts a 2 × 28 cm strip of thin card, for example from a cereal box, folds it in half and glues the inside from the fold to a mark 8 cm away. The two legs below stay free.
4. **Adult.** Pierce both legs at once, 1 cm from the end, and the centre of each wheel with an awl on a board. Widen the holes in the wheels with a pencil tip so that they turn freely. The holes in the legs stay tight. The child puts the large wheel between the legs and opens the split pin at the back.
5. The child draws a 27 cm line parallel to the long edge of an A4 sheet, crosses it at the left end to mark the start and writes a guess in centimetres for each wheel.
6. Start with the large wheel, the red line pointing down at the start and the handle leaning to the left. Guide it slowly along the line with light pressure. Stop as soon as the red line points straight down again. Mark the paper directly below it. Read from zero at the start to the new mark in whole centimetres. Repeat the run.
7. Straighten the pin, change to the small wheel and run it twice from the same start with the same handle, paper, ruler and direction. Redo any run where a wheel slides or leaves the line. Compare both wheels with the prediction. For the half-turn challenge, use the large wheel and stop when the red line first points straight up and mark the point directly below the pin. It then peeks out beside the handle on wheels of at least 5 cm. For the third wheel, keep to 8 cm or less so that a full turn fits the track.

Both wheels have the same card, thickness, handle and pin, so only the size changes. The simpler start skips the build. The child sticks a strip of tape on each lid from the centre to the edge and pushes the bare lid along the line with a fingertip. That needs lids with a straight side at least 1 cm high that stand up alone. Reject cracked or sharp lids and stop if a lid breaks. This applies the [American Academy of Pediatrics guidance on plastic toys](https://www.healthychildren.org/English/safety-prevention/at-home/Pages/How-to-Buy-Safe-Toys.aspx) to reused plastic.

The measuring wheel is worth keeping. Two legs carry the pin on both sides of the wheel, the glued double card makes a stiff handle, and corrugated card gives a wider rim than thin card. The child can measure a table with it by counting turns.

The bicycle example in [OpenStax University Physics, Rolling Motion](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion) connects the length of rim that has touched the road to distance travelled without slipping. A full turn uses the whole rim. The [drawing](drawings/roll.svg) shows the start and finish of one turn for each wheel. The teal rim and the teal line on the ground have the same length.

Allow an estimated 20–35 minutes for ages 7–12. The child traces, cuts, folds, glues, draws, rolls and measures. An adult only pierces the holes and keeps the split pin away from small children. A younger helper can call the stop. The only bought part is the split pin. Allow up to CZK 50 for a small pack, a budget estimate. Card, lids and scrap paper are reused and the tools borrowed. No purchases or timings are recorded.

## 📐 Geometry

The [model](scripts/wheel_size.py) checks each wheel at the start and measures its 256 rim edges against the [dimensions](dimensions.yaml). It checks the smallest and largest wheels of 4 and 8 cm, then keeps the illustrated 5 and 8 cm wheels in the scene. The smaller wheel rests beside the track.

| Wheel diameter (cm) | Mesh rim length (cm) | Unused track (cm) |
| ------------------: | -------------------: | ----------------: |
|                   4 |               12.566 |            14.434 |
|                   5 |               15.708 |            11.292 |
|                   8 |               25.132 |             1.868 |

The handle is 14 cm long. Its legs are free of glue for 5 cm above the pin, 1 cm more than the radius of the largest wheel, and end 1 cm below the pin, 1 cm above the paper with the 4 cm wheel. The pin passes 0.40 cm of card, so 1.6 cm of its 2 cm legs are left to open. With the handle leaning by 30°, the red line pointing up shows from 2.00 cm above the pin.

These are static measurements from `make model wheel-size`. Each polygonal rim length is within 0.001 cm of π times the diameter. A wheel cut by a child is less round. Its real rim length still sets the distance, so the comparison stays valid. Slipping, a pin that is too tight, wear of the card rim and the accuracy of the child's stopping point remain untested. Simulation, physical assembly and a child-led trial are pending.

## 🔬 Checked science

- A wheel that rolls without slipping lays its rim on the ground, so one full turn moves it exactly one rim length.[^1] Only true with no slip, which is why the card says to go back to the start when a wheel slides.
- The length of rim laid on the ground grows with the wheel's radius, so a bigger wheel travels further in one turn.[^2] The page gives the arc length for any turn angle, so the card's bigger-rim statement follows from it. The card does not state the exact rule (rim length is pi times the diameter), only the comparison.
- Toys and reused plastic should have no sharp edges or points, so cracked or sharp lids are rejected in the simpler start.[^3]

## 📝 Changelog

- **v4.0** — Build a card measuring wheel with two wheels, a folded handle and a split pin. The bare lids become the simpler start. Set the time to 25–45 minutes.
- **v3.0** — Add a simpler start and a link to *Wheels on rails*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Wheel size test* and revise the trial heading.
- **v1.2** — Add checked-science sources behind the rolling-distance and safe-edge claims.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Wheel size test* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 1, 11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. "its outer surface maps onto the ground by exactly the distance travelled" Fetched 2026-12-15.

[^2]: University Physics Volume 1, 11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. "the length of the outer surface that maps onto the ground is the arc length" Fetched 2026-12-15.

[^3]: Toy safety tips, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html>. "There should be no sharp edges or points." Fetched 2026-12-15.
