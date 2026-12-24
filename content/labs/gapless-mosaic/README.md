# 🟧 Mosaic without gaps

Which shapes cover a postcard without gaps? The child rules and cuts all the pieces with children’s scissors, then lays six circles, six squares and twelve triangles on the same six-cell postcard in three trials. Only the shape changes. A covered cell has no visible gap or overlap. Ages 7–12 and 35 minutes are estimates. Ruling and cutting round a lid are too hard for most younger children, so they get the ready-made pieces instead. Both coloured papers have the size of the card and share its grid, so every square matches a cell. Work at a clear indoor table and trim a piece that sticks out of its cell.

## 📐 Geometry

The centimetre-scale [model](scripts/gapless_mosaic.py) measures a 15 × 10 cm postcard and twelve triangles with 5 cm legs and 12.5 cm² area each. The model checks the sets of vertices at each seam. Six circles of 5 cm diameter cover pi/4 of the card, 117.8 of 150 cm², and leave 32.2 cm² of gaps. Six 5 cm squares cover all 150 cm². The twelve triangles, with the diagonal alternating from cell to cell, also cover 150 cm². These are ideal geometry results. The opening picture shows the ruled card and loose pieces, so it does not give away the result. The four corner offcuts of one 5 cm square fill the gaps round its circle, which is the 7–9 challenge. A paper build and print and child trials are pending.

## 🧰 Supplies and sources

Estimated additional cost is CZK 0 with coloured paper offcuts, reused card and borrowed tools. No retail purchase is needed.

- [NRICH, Tessellating Triangles](https://nrich.maths.org/problems/tessellating-triangles-1) explores when and how triangles tile. This postcard compares circles, squares and joined right triangles.
- An adult prepares the three 10 × 15 cm sheets, stays nearby while the seated child cuts with children’s scissors and puts the scissors away.
- The lid must fit inside one 5 cm cell. A compass set to 25 mm draws the same circle.

## 🔬 Checked science

- A shape tessellates when copies of it cover a flat surface without gaps, and equilateral triangles do.[^1] The source asks which other triangles tile and does not state that every right triangle does; the card relies on pairs of right triangles forming squares, which is our geometry.
- Squares fit without gaps because four right angles of 90 degrees make a full turn of 360 degrees at each corner point.[^2]
- Among regular polygons only triangles, squares and hexagons tile a flat surface alone.[^3] The source writes rectangles and means regular rectangles, that is squares.
- Circles leave gaps in the corners of their cells: this is what the child sees and what the lab model calculates (6 circles cover 117.8 of 150 cm²). An outside source: unable to verify.
- Repeated patterns, including simple tile shapes, are used on floors.[^4] That square tiles meet without gaps is the square case above. Real floors have thin grout joints between tiles, which the card leaves out.
- The 10–12 challenge uses geometry: two copies of any triangle make a parallelogram, and parallelograms tile. An outside source for every triangle: unable to verify, because NRICH poses the question without answering it.[^1] The card asks for a guess and a test and does not state the answer.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Angles from a paper triangle*. Set the suggested age to 7–12 instead of 5–12. Set the time to 35 minutes instead of 25. Redraw the illustrations in the shared style. Add a picture guide of 4 steps. Revise the steps, supplies, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *Mosaic without gaps* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v2.0** — Test circles and squares beside triangles, with new drawings, model and checked tiling sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Mosaic without gaps* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Tessellating Triangles, NRICH (University of Cambridge). <https://nrich.maths.org/problems/tessellating-triangles-1>. "We say that a shape tessellates if we can use lots of copies of it to cover a flat surface without leaving any gaps." Fetched 2026-12-15.

[^2]: 10.5 Tessellations, Contemporary Mathematics, OpenStax. <https://openstax.org/books/contemporary-mathematics/pages/10-5-tessellations>. "the sum of the measures of the interior angles that meet at a vertex equals 360" Fetched 2026-12-15.

[^3]: Lesson 5 Art Lecture part 2, Dartmouth College. <https://www.math.dartmouth.edu/~matc/math5.pattern/lesson5A&M.connection.html>. "Triangles, rectangles and hexagons are the only regular polygons that tile the plane by themselves" Fetched 2026-12-15.

[^4]: 10.5 Tessellations, Contemporary Mathematics, OpenStax. <https://openstax.org/books/contemporary-mathematics/pages/10-5-tessellations>. "Repeated patterns are found in architecture, fabric, floor tiles, wall patterns, rug patterns, and many unexpected places as well." Fetched 2026-12-23.
