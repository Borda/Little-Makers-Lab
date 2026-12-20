# 🖼️ Picture code by rows

Which of three equally sized pictures takes the fewest numbers to send? The [punched card](../punched-card/README.md) shows which individual positions let light through. Here, a number encodes a whole stretch of adjacent squares of the same colour. A friend reconstructs the original using only the counts. Allow 25 minutes for ages 8–12. The timing and age range are estimates.

## 🧪 Family trial

1. At a clear indoor table, draw three grids on each of two sheets. Each grid has three rows of six squares. Copy the three [patterns](drawings/grids.svg) to the first sheet and leave the other blank.
2. On the third sheet, keep a separate line of numbers for every row, in order from top to bottom. Start each row at the left with its white stretch, followed by its black stretch, and keep alternating. Write a leading zero if the leftmost square is black. Stop when the counts total six. If the total differs from six, recheck the counts before sending.
3. Give a partner only the numbers and the blank grids. Ask them to start at the upper-left square of each grid and work across each row. When they reach six squares, go to the next row and reset to white. Reveal the original when both partners are ready and compare each square.
4. Keep the 6 × 3 grid size fixed across all three patterns. Record whether each result matches and how many numbers, including zeroes, it uses. The expected totals are 8, 10 and 19. The checkerboard needs more numbers than squares because of its frequent changes and one leading zero.

## 📐 Geometry

The [model](scripts/encoded_picture.py) uses [centimetres](dimensions.yaml). The 14 × 20 cm sheets have a measured 1.000 cm minimum gap. Every filled square cleared the adjacent grid ink by a measured 0.070 cm in the model. The same encoding rule restored all 18 squares of each source pattern. The illustration shows the first image reconstructed and the next two grids still empty. This records geometry and a repeatable comparison of the example codes. Family decoding and print checks remain pending.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with paper scraps or squared paper, a borrowed ruler and a dark pencil or marker. The adult can help draw the 2 cm cells.

[CS Unplugged’s picture-compression activity](https://www.csunplugged.org/en/topics/image-representation/squeezing-pictures-into-less-space/) uses alternating white and black run lengths. This card uses three original 6 × 3 patterns, a fixed white-first convention and a partner comparison to show how the number of colour changes affects the count.

## 🔬 Checked science

- Run-length encoding works because images tend to have clusters of the same colour, so one number can stand for a whole stretch.[^1] The source applies it to black and white images; photographs need other methods.
- Frequent colour changes make the code longer, so an alternating image gains nothing from run-length encoding.[^2] That is why the checkerboard needs more numbers than squares.
- Starting every row with white, even at 0, still lets a row begin with a black square.[^3]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Picture code by rows* and revise the trial instructions.
- **v1.1** — Add checked-science sources and a solo-play option for the friend challenge.
- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Picture code by rows* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Squeezing pictures into less space, CS Unplugged (University of Canterbury). <https://www.csunplugged.org/en/topics/image-representation/squeezing-pictures-into-less-space/>. "run-length encoding works because images tend to have a pattern of clusters (runs) of black or white pixels." Fetched 2026-12-15.

[^2]: Squeezing pictures into less space, CS Unplugged (University of Canterbury). <https://www.csunplugged.org/en/topics/image-representation/squeezing-pictures-into-less-space/>. "You could guide them towards images that have alternating black and white pixels." Fetched 2026-12-15.

[^3]: Squeezing pictures into less space, CS Unplugged (University of Canterbury). <https://www.csunplugged.org/en/topics/image-representation/squeezing-pictures-into-less-space/>. "the assumption that each code line begins with white pixels does not prevent the first pixel from being black." Fetched 2026-12-15.
