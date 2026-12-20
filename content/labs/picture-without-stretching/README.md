# 📐 A picture without stretching

Copy the same ball and sloping line onto grids whose cells have different proportions. The two copies have the same width. Only the cell height changes. This compares horizontal and vertical scale in a picture. The bedroom plan uses a fixed scale to fit furniture, and the two-focus ellipse changes the distance between pegs to change an oval.

## 🧩 Design and materials

Use one A4 sheet, a pencil and a ruler at a dry, well-lit table. The three grids fit on portrait A4 and require no cutting, electricity or outdoor access. Reused paper can cost nothing. The pencil and ruler are ordinary reusable tools. There is no required adult operation. Pause to check the cell sizes and origin if the dots stop matching intersections. Keep the three pictures for a friend to compare, then repeat on a fresh sheet. The ball's four marked extremities fix the measured dimensions even if the freehand curves wobble. Use the same two marked endpoints and a ruler for all three lines.

The drawing and measurements were designed for this lab. The sources explain coordinate distortion and similar figures. The lab uses its own example and imagery.

## 🔬 Checked science

- Making cells wider while leaving the height unchanged stretches the ball outline sideways. The model uses a flat drawing of a ball and maps lengths along each axis independently.[^aspect]
- Enlarging both dimensions by the same factor preserves shape and angles. The perpendicular rise and run of the diagonal each double, preserving their ratio and the line’s steepness. The same relation keeps a resized photo in proportion.[^similar]

## 📐 Geometry

The source uses a 6 × 4 grid, a ball outline centred at column 2, row 2, and a straight line from column 3, row 3 to column 5, row 1. Count from the top-left grid corner. The model checks the three footprints, all marked intersections, the diameter pair and rise/run. Digital checks do not establish that a child can reproduce and measure a freehand copy.

| Cell (cm) | Ball width (cm) | Ball height (cm) | Run (cm) | Rise (cm) |
| --------- | --------------- | ---------------- | -------- | --------- |
| 1 × 1     | 2               | 2                | 2        | 2         |
| 2 × 1     | 4               | 2                | 4        | 2         |
| 2 × 2     | 4               | 4                | 4        | 4         |

`make model picture-without-stretching` measured these values. The physical and child trials remain pending.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *A picture without stretching* and revise the trial instructions.
- **v1.0** — Introduce *A picture without stretching* as a Czech and English activity card with illustrations, a checked 3D model.

[^aspect]: Introduction to Computer Graphics, Section 2.1.3, David J. Eck, Hobart and William Smith Colleges. <https://math.hws.edu/eck/cs424/graphicsbook-1.2/c2/s1.html>. “If the aspect ratios don't match, then there will be some distortion.” Fetched 2026-12-20.

[^similar]: Elementary Algebra 2e, Section 8.7, OpenStax. <https://openstax.org/books/elementary-algebra-2e/pages/8-7-solve-proportion-and-similar-figure-applications>. “Two figures are similar if the measures of their corresponding angles are equal and their corresponding sides are in the same ratio.” Fetched 2026-12-20.
