# 📐 Right angle from a string

Can a string with twelve equal sections make a corner that fits the corner of a sheet of paper? Rearrange the same loop and compare the angle where the first two sides meet. This activity uses the converse of Pythagoras: 3² + 4² = 5², so the angle between sides of 3 and 4 units is a right angle. The 2 cm unit gives a tabletop version with 6, 8 and 10 cm sides. [Converse of the Pythagorean Theorem](https://sites.math.rutgers.edu/~ctw/msgeom.pdf#page=213)

## 🧪 Family trial

Use the same thin inelastic cord, the same flat A4 sheet and gentle tension in all three trials. Cut 35 cm of cord. Leave 5 cm free at each end and make 13 marks 2 cm apart while the cord is straight, which gives 12 sections. The adult ties the first and last marks together with a double knot. Count the sections after tying and retie if the end marks are not both in the knot.

The child tests alone. Tape replaces two of the three holds. Count the first side from the knot, put its far mark on the paper corner and tape the side along the paper edge with one strip beside each end. Each strip lies half on the paper and half on the table, so it holds the sheet too. Count the second side from the corner and pull that mark until both free sides are straight. Look straight down and record whether the second side follows the other paper edge.

- Work indoors at a clear table. The adult ties the loop. Keep the loop flat on the work surface. Let go if it tangles. Store it out of young children's reach. [US Consumer Product Safety Commission guidance on strings and straps](https://www.cpsc.gov/safety-education/safety-guides/toys/strings-and-straps-toys-can-strangle-young-children)
- The 20 minute duration and 7–12 age range are estimates. Using leftover cord, paper and tape and borrowing a ruler and marker brings the estimated extra cost to CZK 0. No purchases or timings have been recorded.
- During the family trial, check that the knot preserves the marks, the tape holds the first side while the child pulls the tip and the second side is easy to compare with the paper edge from above.

## 📐 Geometry

The [Blender model](scripts/string_triangle.py) checks the loop centreline at the bends and its place on an A4 sheet using the [dimensions](dimensions.yaml). The model run recovered the measured sides from the mesh and checked the same paper baseline and 24 cm perimeter for every trial. It also checks that two 1.5 cm wide strips of tape fit on every first side. The last column is the distance of the tip from the left paper edge, which the 7–9 challenge asks the child to measure. The first trial, 4 / 4 / 4, stays in the scene so the opening does not show which loop fits.

| Sections on successive sides | Side lengths (cm) | Angle between first two sides (°) | Tip from the paper edge (cm) |
| ---------------------------- | ----------------- | --------------------------------- | ---------------------------- |
| 4 / 4 / 4                    | 8, 8, 8           | 60.00                             | 4.00                         |
| 3 / 4 / 5                    | 6, 8, 10          | 90.00                             | 0.00                         |
| 2 / 5 / 5                    | 4, 10, 10         | 78.46                             | 2.00                         |

The static model idealises each bend and represents the knot by a wider junction with two free ends. Real cord can curve at a bend or shift as the knot tightens. Simulation, physical print, prototype and child trials are pending.

## 🔬 Checked science

- If the square on one side equals the sum of the squares on the other two sides, the angle between those two sides is a right angle.[^1] For sides of 3, 4 and 5 sections, 9 + 16 = 25, so the corner between 3 and 4 is square.
- Surveyors set out a right angle in a field with the 3-4-5 method.[^2] The card first said builders, but the source speaks of surveyors, so the card now says surveyors.
- In the older challenge, the sides 4, 3 and 5 still put the right angle between the two shorter sides.[^1] With 4, 5 and 3 the tested corner lies between 4 and 5. Calculated from the side lengths it measures 36.87°, so it does not fit.
- A 12 m rope with marks at 3 m and 8 m forms the same triangle as the 12-section loop here, with the knot as one corner.[^3]
- Cords can strangle young children, so the adult ties the loop and it is stored out of reach.[^4] The source stresses children under three.

## 📝 Changelog

- **v3.1** — Clarify the supplies.
- **v3.0** — Add a simpler start and a link to *Measuring height with a shadow*. Redraw the illustrations in the shared style. Add a picture guide of 4 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *String right angle* and revise the trial instructions.
- **v1.2** — Cite the Rutgers explanation of the converse of the Pythagorean theorem.
- **v1.2** — Shorten the Czech challenge about 1 cm sections to keep the card on one page.
- **v1.1** — Add checked-science sources and reword the string-marking steps and right-angle reason.
- **v1.0** — Introduce *Right angle from a string* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Geometry and Measurement in Middle-School Mathematics, §8.3, Rutgers University, p. 212. <https://sites.math.rutgers.edu/~ctw/msgeom.pdf#page=213>. "then the sides with lengths a, b form a right angle." Fetched 2026-12-20.

[^2]: Surveying: setting out right angles and perpendicular lines, Food and Agriculture Organization of the United Nations. <https://www.fao.org/4/r7021e/r7021e05.htm>. "the 3-4-5 method: used to set out a right angle from a certain point on the base line;" Fetched 2026-12-15.

[^3]: Surveying: setting out right angles and perpendicular lines, Food and Agriculture Organization of the United Nations. <https://www.fao.org/4/r7021e/r7021e05.htm>. "Instead of a measuring tape, a 12 m long rope with clear marks at 3 m and 8 m can be used." Fetched 2026-12-15.

[^4]: Strings and Straps on Toys Can Strangle Young Children, US Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "CPSC also knows of strangulation deaths that resulted from necklaces, cords, or ribbons being wrapped around a child's neck." Fetched 2026-12-15.
