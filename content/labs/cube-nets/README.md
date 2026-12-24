# 📦 Folding nets into cubes

Predict which six-square patterns will close into a cube. Cut the patterns from the printed template or copy them onto paper using 3 cm squares. Keep the four-square row, paper and fold angles the same and change only the positions of the two remaining squares. Count a pattern as closed if it covers all six faces once, with no gaps or duplicate faces.

## 📐 Evidence

[MathWorld's cube entry](https://mathworld.wolfram.com/Cube.html) describes six equal square faces meeting at right angles and shows the possible cube nets. Here A and B have one flap on each long side of the row. C puts both on the same side to isolate the overlap.

The model checks the folded geometry in centimetres. A, B and the reference pattern D cover all six faces, with 12 paired edges per cube. C has five distinct face positions because the two tabs share one position, leaving the opposite face open. The model uses ideal hinges. Paper fit in children's hands and A4 printing remain to be tried.

The opening shows the row of four, two loose squares and a finished cube, so it does not give away which pattern closes. The four action pictures stop before a result. The picture beside the explanation shows the walls standing with the two extra squares half closed, and a red dashed outline marks the opening that C leaves. The model still checks pattern D, one possible outcome of the last challenge. The squares stay 3 cm wide because all three patterns, the 5 cm calibration square, the ball gauge and the counting table then fit on one sheet.

## 🧰 Supplies and site

Use an indoor flat table. One printed sheet or three paper scraps cost an estimated CZK 0–10. A household ruler, pencil and round-tipped scissors should suffice. The child cuts, creases and folds alone. Estimates are planning figures, with no purchase recorded. An adult watches the cutting and can hold the faces. Stop if the paper tears and try with a clean sheet.

## 🧊 Toothpick cube and pyramid

The optional [toothpick activity](drawings/extension.svg) and [full-size patterns](drawings/craft.svg) turn the folded net into a frame the child can count. Clay balls join toothpicks into a skeleton cube and a square pyramid. The paper route on the card stays complete without it. The card footer links to the sheet.

- Picture 1 shows the adult's part. Only an adult snips 3 mm off both points of each of the 20 toothpicks (65 mm before trimming), in advance.
- Picture 2 shows the child rolling 13 clay balls to match the 2 cm circle inside the 5 × 5 cm calibration square on the sheet.
- Picture 3 shows a blunt end pushed 5 mm into a ball towards its centre. Make three squares on the table.
- Pictures 4 and 5 use two squares and four uprights for the cube. Join four sloping toothpicks from the third square in one ball above its centre to complete the pyramid.
- Picture 6 shows how to close folded cube A with seven 3 cm strips of tape, one per open seam. The folds need no tape.
- The table on the sheet has a column each for faces, edges and corners, marked in blue, and a row for each of the three solids. Openings count as faces on the frames. Check the cube prediction before pulling the toothpicks out to rebuild.
- The adult box repeats the snipping, the supervision and keeping the toothpicks from toddlers.

Model results from `make model cube-nets`. The script builds both frames beside the paper squares and hides them from renders, so they do not appear in the opening.

- Paper cube A: 6 faces, 8 corners and 12 edges, made of 5 folds and 7 taped seams.
- Toothpicks 6.5 cm long, snipped 0.3 cm at each end, are pushed 0.5 cm into 2 cm balls. The ball centres then sit 6.9 cm apart.
- Cube: 8 balls, 12 toothpicks and 6 faces, with 3 sticks in every ball. It measures 8.9 cm outside. The narrowest gap between two sticks inside a ball is 0.507 cm.
- Square pyramid with equal edges: 5 balls, 8 toothpicks and 5 faces. The top ball holds 4 sticks and each base ball 3. The top ball's centre sits 4.88 cm above the base centres, and the pyramid stands 6.88 cm tall. The narrowest gap is 0.300 cm, between two sticks 60° apart, in every pyramid ball.
- The counts come from the convex hull of the ball centres. Every outside edge of each hull carries exactly one toothpick.
- Snipped lengths from 5.5 to 6.5 cm give a cube 8.5 to 9.5 cm wide and a pyramid 6.6 to 7.3 cm tall. The nominal trimmed length is 59 mm.

This is a geometry check. Clay softness, how far a blunt end grips, how much the clay cube leans and how evenly an adult snips the points still need a physical build and a child trial. Estimated material cost is CZK 50–100 for a pack of toothpicks, modelling clay and tape. No prices have been checked. A child who has built the toothpick cube in *Triangular braces* can count on that cube instead.

## 🔬 Checked science

- A flat pattern of six squares can be folded into a cube; such a pattern is a net of the cube.[^1]
- There are exactly 11 different cube nets; turned or flipped copies are not counted again.[^2] Shapes A and B are among those 11. Shape C, with both extra squares on the same side of the row, is not in the list, but the source does not discuss it by name, so that line is our inference from the full list.

## 📝 Changelog

- **v5.0** — Add a simpler start and a link to *Ant on a box*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v4.0** — Add a printable net guide and a follow-up comparison of a paper cube with toothpick frames.
- **v3.0** — Add family play and discovery tasks to *Folding nets into cubes* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toothpick cube and pyramid*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- Restore the canonical NRICH reference.
- **v1.1** — Add checked-science sources and reword the net-copying step with dashed inner lines.
- **v1.0** — Introduce *Folding nets into cubes* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Christmas Boxes, NRICH (University of Cambridge). <https://nrich.maths.org/problems/christmas-boxes>. "Find all the ways to cut out a 'net' of six squares that can be folded into a cube." Fetched 2026-12-16.

[^2]: Christmas Boxes, NRICH (University of Cambridge). <https://nrich.maths.org/problems/christmas-boxes>. "There were 11 possibilites in total" Fetched 2026-12-16.
