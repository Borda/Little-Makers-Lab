# 🟧 Mosaic without gaps

Which shapes cover a postcard without gaps? The child lays six circles, six squares and twelve triangles on the same six-cell postcard in three trials. Only the shape changes. A covered cell has no visible gap or overlap. Ages 5–12 and 25 minutes are estimates. Work at a clear indoor table and pause to re-cut with an adult if unequal pieces leave unintended gaps.

## 📐 Geometry

The centimetre-scale [model](scripts/gapless_mosaic.py) measures a 15 × 10 cm postcard and twelve triangles with 5 cm legs and 12.5 cm² area each. The model checks the sets of vertices at each seam. Six circles of 5 cm diameter cover pi/4 of the card, 117.8 of 150 cm², and leave 32.2 cm² of gaps. Six 5 cm squares cover all 150 cm². The twelve triangles, with the diagonal alternating from cell to cell, also cover 150 cm². These are ideal geometry results. A paper build and print and child trials are pending.

## 🧰 Supplies and sources

Estimated additional cost is CZK 0 with coloured paper offcuts, reused card and borrowed tools. No retail purchase is needed.

- [NRICH, Tessellating Triangles](https://nrich.maths.org/problems/tessellating-triangles-1) explores when and how triangles tile. This postcard compares circles, squares and joined right triangles.
- [Leicestershire Partnership NHS Trust, Let me cut with scissors](https://www.leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2) gives guidance on safe scissor activities. Here the adult handles the cutting and puts the scissors away.

## 🔬 Checked science

- A shape tessellates when copies of it cover a flat surface without gaps, and equilateral triangles do.[^1] The source asks which other triangles tile and does not state that every right triangle does; the card relies on pairs of right triangles forming squares, which is our geometry.
- Squares fit without gaps because four right angles of 90 degrees make a full turn of 360 degrees at each corner point.[^2]
- Among regular polygons only triangles, squares and hexagons tile a flat surface alone.[^3] The source writes rectangles and means regular rectangles, that is squares.
- Circles leave gaps between them: unable to verify. No source opened this session states it, so no link is given; the card gap area (6 circles cover 117.8 of 150 cm²) is the lab model arithmetic.
- Bathroom tiles fit this way too: unable to verify. No source for this everyday example was found.

## 📝 Changelog

- **v2.0** — Test circles and squares beside triangles, with new drawings, model and checked tiling sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Mosaic without gaps* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Tessellating Triangles, NRICH (University of Cambridge). <https://nrich.maths.org/problems/tessellating-triangles-1>. "We say that a shape tessellates if we can use lots of copies of it to cover a flat surface without leaving any gaps." Fetched 2026-12-15.

[^2]: 10.5 Tessellations, Contemporary Mathematics, OpenStax. <https://openstax.org/books/contemporary-mathematics/pages/10-5-tessellations>. "the sum of the measures of the interior angles that meet at a vertex equals 360" Fetched 2026-12-15.

[^3]: Lesson 5 Art Lecture part 2, Dartmouth College. <https://www.math.dartmouth.edu/~matc/math5.pattern/lesson5A&M.connection.html>. "Triangles, rectangles and hexagons are the only regular polygons that tile the plane by themselves" Fetched 2026-12-15.
