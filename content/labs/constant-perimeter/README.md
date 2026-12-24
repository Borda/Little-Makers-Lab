# 🐇 Fences with the same perimeter

How much room can one length of fence give a rabbit? The [geometry lesson](../../chapters/geometry/langs/en.yaml) compares a garden bed and a pen. This tabletop model lets a child move the fence and count the space inside.

## 🧪 Family trial

Use one 16 cm piece of thin, flexible, non-stretch string on the same 10 × 8 cm sheet ruled into 1 cm squares. The ticks start at a corner and the lines run from edge to edge. Record a guess for each pen before counting. Lay the centre of the cord along the pencil lines, bringing the ends together without overlap. A knot would take up some of the length. Start one square in from the left and lower edges and hold each corner with a small piece of paper tape, so a child can build the pen alone and count with both hands free. The tape at the start stays for all three pens. Count the whole cells inside the marked rectangle, including those next to the cord.

- Work indoors at a table. An adult cuts the string and the sheet. Let go if it tangles and put it away out of reach of younger children. The [US Consumer Product Safety Commission](https://www.cpsc.gov/s3fs-public/5100.pdf) describes the risk of cords around the neck. The short, untied piece is a design choice.
- Allow about 20 minutes for ages 7–12 with help. Reusing scrap paper and leftover string and tape with a borrowed ruler, pencil and scissors gives an estimated extra cost of CZK 0. No purchases or timings have been recorded.
- During a family trial, check whether the child can lay the string straight, peel the tape without tearing the paper, follow a row without counting the grid lines and explain what changed.

## 📐 Geometry

The [model](scripts/constant_perimeter.py) uses a 10 × 8 cm sheet with ten columns and eight rows. The [dimensions](dimensions.yaml) place the starting point one square in from the lower left. For each shape, `make model constant-perimeter` checked contact with the paper, alignment at the grid intersections, length along the cord centre and enclosed area. The middle trial stays in the scene with tape on its corners. The tape is a visual part without a check of its grip.

| Rows × columns      | Perimeter (cm) | Area (cm²) |
| ------------------- | -------------: | ---------: |
| 2 × 6               |             16 |         12 |
| 3 × 5               |             16 |         15 |
| 4 × 4               |             16 |         16 |
| 1 × 7 (family game) |             16 |          7 |

Each extra row costs one column to keep the sum of the two adjacent side lengths at 8 cm. Going from two rows to three loses a column of two squares and adds a row of five. The net gain is three squares. The [Department for Education mathematics programme](https://www.gov.uk/government/publications/national-curriculum-in-england-mathematics-programmes-of-study/national-curriculum-in-england-mathematics-programmes-of-study) covers counting unit squares in year 4 and comparing areas at fixed perimeter in year 6.

The oldest group designs a pen that is not a rectangle. Any closed path of 16 grid sides works, and its count has no single right answer.

The model assumes sharp corners and touching ends. Real string can curve at a bend. Simulation, physical assembly and trials with children are pending.

## 🔬 Checked science

- Area is found by counting the squares inside a shape.[^1] The card counts whole 1 cm squares inside the rectangle.
- Shapes with the same perimeter can have different areas.[^2] The 16 cm string encloses 12, 15 or 16 squares.
- Among rectangles cut from the same length of fence, the one closest to a square encloses the most.[^3] The source tests rectangles with 40 m of fence, so the rule on the card is for rectangles only. The flower bed on the card is the same comparison.
- Strings and cords can strangle young children, so an adult cuts the string and it is put away afterwards.[^4] The source stresses children under three.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Area of a handprint*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Same-perimeter fences* and revise the trial instructions.
- **v1.1** — Add checked-science sources and reword the grid and string steps for clarity.
- **v1.0** — Introduce *Fences with the same perimeter* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: National curriculum in England: mathematics programmes of study (Year 4, measurement), Department for Education. <https://www.gov.uk/government/publications/national-curriculum-in-england-mathematics-programmes-of-study/national-curriculum-in-england-mathematics-programmes-of-study>. "find the area of rectilinear shapes by counting squares". Fetched 2026-12-15.

[^2]: National curriculum in England: mathematics programmes of study (Year 6, measurement), Department for Education. <https://www.gov.uk/government/publications/national-curriculum-in-england-mathematics-programmes-of-study/national-curriculum-in-england-mathematics-programmes-of-study>. "recognise that shapes with the same areas can have different perimeters and vice versa". Fetched 2026-12-15.

[^3]: Fence It, NRICH, University of Cambridge. <https://nrich.maths.org/problems/fence-it>. "the table shows the less gap between the two numbers the larger the area and there isn't a gap between 10 and 10". Fetched 2026-12-15.

[^4]: Strings and Straps on Toys Can Strangle Young Children, US Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "CPSC also knows of strangulation deaths that resulted from necklaces, cords, or ribbons being wrapped around a child's neck." Fetched 2026-12-15.
