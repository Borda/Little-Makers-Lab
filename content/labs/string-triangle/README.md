# 📐 Right angle from a string

Can a string with twelve equal sections make a corner that fits the corner of a sheet of paper? Rearrange the same loop and compare the angle where the first two sides meet. This activity uses the converse of Pythagoras: 3² + 4² = 5², so the angle between sides of 3 and 4 units is a right angle. The 2 cm unit gives a tabletop version with 6, 8 and 10 cm sides. [Euclid, Elements I.48](https://www.maths.tcd.ie/~dwilkins/Euclid/Elements_Lardner1855/BookI/EuclidElementsBk01Prop48_Lardner1855.php)

## 🧪 Family trial

Use the same thin inelastic cord, the same flat paper corner and gentle tension in all three trials. Mark the cord while it is straight. Leave spare cord outside both end marks so the adult can tie the loop. Check the join after tying and retie if the marks fail to meet. Count sections between marks, starting at the knot each time. Make a prediction before moving the cord. Align the paper edge along the centre of the first side, then look straight down at the second edge. Record whether both edges line up.

- Work indoors at a clear table. The adult ties the loop and helps hold the corners. Keep the loop flat on the work surface. Let go if it tangles. Store it out of young children's reach. [US Consumer Product Safety Commission guidance on strings and straps](https://www.cpsc.gov/safety-education/safety-guides/toys/strings-and-straps-toys-can-strangle-young-children)
- The 20 minute duration and 7–12 age range are estimates. Using leftover cord and paper and borrowing a ruler and marker brings the estimated extra cost to CZK 0. No purchases or timings have been recorded.
- During the family trial, check that the knot preserves the marks, the child can hold the triangle in plane with help and the two edges remain easy to compare from above.

## 📐 Geometry

The [Blender model](scripts/string_triangle.py) checks the loop centreline at the bends and paper alignment against a 5 × 4 cm sheet using the [dimensions](dimensions.yaml). The model run recovered the measured sides from the mesh and checked the same paper baseline and 24 cm perimeter for every trial. The edge offset is measured at the end of the paper's 4 cm edge when the first edge is aligned. The 3 / 4 / 5 trial remains in the scene.

| Sections on successive sides | Side lengths (cm) | Angle between first two sides (°) | Offset at end of paper edge (cm) |
| ---------------------------- | ----------------- | --------------------------------- | -------------------------------- |
| 4 / 4 / 4                    | 8, 8, 8           | 60.00                             | 2.31                             |
| 3 / 4 / 5                    | 6, 8, 10          | 90.00                             | 0.00                             |
| 2 / 5 / 5                    | 4, 10, 10         | 78.46                             | 0.82                             |

The static model idealises each bend and represents the knot by a wider junction. Real cord can curve at a bend or shift as the knot tightens. Simulation, physical print, prototype and child trials are pending.

## 📝 Changelog

- **v1.0** — Introduce *Right angle from a string* with Czech and English instructions, printable illustrations and a 3D assembly model.
