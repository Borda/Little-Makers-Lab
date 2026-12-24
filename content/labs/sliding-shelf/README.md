# 🧰 Swing-out shelf

Ride a small figure down from two books to the table on a paper shelf. Two equal arms join the shelf to a box, and their folds sit 6 cm apart on both sides. The four folds form a parallelogram that changes its angles while opposite sides stay parallel, so the shelf back stays upright and the deck stays level. The [scissor lift](../scissor-lift/) comes before it and keeps a platform level with crossed strips. The [climbing figure](../climbing-figure/) follows, where two straws grip in turn.

## 🧪 Compare three floors

1. Glue the pattern to thin card and cut out one shelf strip, 20 × 5 cm, and two arm strips, 13 × 5 cm. Fold every dashed line the same way with the colour outside. The shelf strip is 8 + 4 + 5 + 3 cm. Its glued flap slides into the corner under the deck, and the 3, 4 and 5 cm sides set the right angle. The shelf falls over on its own, which shows what the arms do.
2. Tape one tab of each arm to its coloured patch on the shelf back. Every tab points down and every fold stays free of tape. Draw lines on the box 5 and 11 cm above the table. Stand the shelf on one book behind a line 7 cm from the box. The arms are then level and meet the lines. Hold the shelf with one hand and press the pre-taped tabs to the box with the other.
3. Raise the shelf to two books and seat the figure. Guess how high the front edge stands above the book, then measure it. Pull out the books one at a time, lower the shelf and measure again. The books carry the shelf, so one child has both hands free for the ruler.

The child chooses the figure and its place on the shelf. The oldest group moves the upper tab on the box 2 cm down. The shelf then leans one way at the top and the other way at the bottom, which shows why the folds need equal spacing.

## 📐 Geometry

The [model](scripts/sliding_shelf.py) uses the [measurements in centimetres](dimensions.yaml), 0.5 mm card and an ideal hinge at each fold. It checks that the foot rests on its support, both deck edges are level, the arms clear the books and the table, and the flap fills its place.

| Under the shelf | Reach from the box (cm) | Both deck edges above the table (cm) | Lower arm above the books or table (cm) | Lean after the upper tab moves 2 cm down (°, + towards the front) |
| --------------- | ----------------------: | -----------------------------------: | --------------------------------------: | ----------------------------------------------------------------: |
| Table only      |                    8.49 |                                 8.05 |                                    1.95 |                                                              +4.4 |
| 1 book          |                    9.00 |                                11.05 |                                    1.95 |                                                              −2.1 |
| 2 books         |                    8.49 |                                14.05 |                                    1.42 |                                                              −9.1 |

The books are 3 cm thick in the model. The child compares each front edge with the 8 cm height of the shelf back. The model says nothing about the stiffness of the card or its folds. Print, physical and child trials are pending. They should check that the shelf settles on each book by its own weight and the figure’s, and that the box stays in place.

## 🧷 Supplies and safety

Reuse a closed box, a cereal box and two books. Allow an estimated CZK 10–30 for tape and glue and borrow scissors and a ruler. Without a printer, rule the three strips from the measurements in the construction pictures and mark the back of the shelf 2 cm from its bottom edge. Work at a level indoor table. An adult stays close while the child cuts. Put only a small, light figure on the shelf. Stop if the tape peels.

## 🔬 Checked science

- In a parallelogram four-bar linkage the shelf back, which is the coupler, keeps its orientation while the arms swing, so it stays upright.[^1] We apply the geometry theorem to the four folds, assuming rigid strips, exact folds and uncrossed arms. A taped card version only approximates it, so a small tilt is possible.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Climbing figure*. Set the suggested age to 7–12 instead of 8–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Shelf, two strips and gauges* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Swing-out shelf* and revise the trial heading.
- **v1.2** — Rewrite the measuring step with drawn lines, and add checked-science sources on the linkage.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Swing-out shelf* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Geometry Module, Quadrilateral Proofs, p. 4-26, Rice University. <https://rusmp.rice.edu/sites/g/files/bxs3761/files/inline-files/Geometry_Module.pdf#page=208>. "If the opposite sides of a quadrilateral are congruent, then the quadrilateral is a parallelogram." Fetched 2026-12-20.
