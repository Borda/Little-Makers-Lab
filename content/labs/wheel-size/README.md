# 🛞 Wheel size test

Where do a large and a small wheel get to in one turn? Children guide two lids along one line and measure the distance between two successive contacts of the same point on the rim. [Discovering pi](../measuring-pi/README.md) instead wraps paper around stationary lids and compares the circumference with the diameter.

## 🧪 Family trial

1. Work indoors at a level table. Choose two clean, round plastic lids of different diameters between 3 and 8 cm. Try a cap from a small water bottle with a larger cap from a milk bottle if both fit the range. Choose straight sides at least 1 cm high with no tabs, so each lid stands on its side alone. Fine grip ridges are fine. Reject cracked or sharp lids and stop if a lid breaks. This applies the [American Academy of Pediatrics guidance on plastic toys](https://www.healthychildren.org/English/safety-prevention/at-home/Pages/How-to-Buy-Safe-Toys.aspx) to reused plastic.
2. Let the child tear two strips of tape about 1 cm wide and stick one on each flat face from the centre to the edge. Leave the rolling surface bare. Draw a 27 cm line parallel to the long edge of an A4 sheet and cross it at the left end to mark the start. Ask the child to write a guess in centimetres for each lid.
3. Start with the larger lid upright, the stripe pointing down at the start. Push it slowly along the line with a fingertip from behind, halfway up. Stop as soon as the stripe points straight down again. Mark the paper directly below it. Read from zero at the start to the new mark in whole centimetres. Record the distance before moving to the smaller lid.
4. Repeat the pair once more using the same start, paper, ruler and direction. Redo any run where a lid slides, tips or leaves the line. Compare each pair with the prediction. For the half-turn challenge, stop when the stripe first points straight up and mark the point directly below the centre. For the third-lid challenge, keep the lid at 8 cm or less so that a full turn fits the track.

The bicycle example in [OpenStax University Physics, Rolling Motion](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion) connects the length of rim that has touched the road to distance travelled without slipping. A full turn uses the whole rim. The [drawing](drawings/roll.svg) shows the start and finish of one turn for each wheel. The teal rim and the teal line on the ground have the same length.

Allow an estimated 20 minutes for ages 7–12. The child tapes, draws, rolls and measures. An adult only checks the lids for cracks and sharp edges first and keeps small lids away from small children. A younger helper can call the stop. Estimated additional cost is CZK 0 with reused lids, scrap paper, two short strips of tape on hand and a borrowed ruler and pencil. No purchases or timings are recorded.

## 📐 Geometry

The [model](scripts/wheel_size.py) checks each wheel at the start, measures its 256 rim edges and checks the tape and paper contact against the [dimensions](dimensions.yaml). It checks the optional caps at 3 and 4 cm, then keeps the illustrated 5 and 8 cm lids in the scene. The smaller illustrated lid rests beside the track.

| Lid diameter (cm) | Mesh rim length (cm) | Unused track (cm) |
| ----------------: | -------------------: | ----------------: |
|                 3 |                9.425 |            17.575 |
|                 4 |               12.566 |            14.434 |
|                 5 |               15.708 |            11.292 |
|                 8 |               25.132 |             1.868 |

These are static measurements from `make model wheel-size`. Each polygonal rim length is within 0.001 cm of π times the diameter. The model omits the cavities under the lids. Slipping and the accuracy of the child's stopping point remain untested. Simulation, physical assembly and a child-led trial are pending.

## 🔬 Checked science

- A wheel that rolls without slipping lays its rim on the ground, so one full turn moves it exactly one rim length.[^1] Only true with no slip, which is why the card says to redo a run when a lid slides.
- The length of rim laid on the ground grows with the wheel's radius, so a bigger lid travels further in one turn.[^2] The page gives the arc length for any turn angle, so the card's bigger-rim statement follows from it. The card does not state the exact rule (rim length is pi times the diameter), only the comparison.
- Toys and reused plastic should have no sharp edges or points, so cracked or sharp lids are rejected.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Wheels on rails*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Wheel size test* and revise the trial heading.
- **v1.2** — Add checked-science sources behind the rolling-distance and safe-edge claims.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Wheel size test* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 1, 11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. "its outer surface maps onto the ground by exactly the distance travelled" Fetched 2026-12-15.

[^2]: University Physics Volume 1, 11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. "the length of the outer surface that maps onto the ground is the arc length" Fetched 2026-12-15.

[^3]: Toy safety tips, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html>. "There should be no sharp edges or points." Fetched 2026-12-15.
