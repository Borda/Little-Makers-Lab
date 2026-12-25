# 🧰 Swing-out shelf

Ride a small figure down from two books to the table on a card shelf. Two equal arms of double card join the shelf to a box, and their folds sit 6 cm apart on both sides. The four folds form a parallelogram that changes its angles while opposite sides stay parallel, so the shelf back stays upright and the deck stays level. The [scissor lift](../scissor-lift/) comes before it and keeps a platform level with crossed strips. The [climbing figure](../climbing-figure/) follows, where two straws grip in turn.

## 🧪 Compare three floors

1. Cut the piece with the coloured parts off the pattern, glue it to a 22 × 18 cm piece of thin card and cut out one shelf strip, 20 × 5 cm, two arm strips and four patches, 5 × 1.8 cm. Each arm strip is 13 × 2.8 cm with a light half, 8.6 × 2.8 cm, along its middle. The light half folds behind the strip and doubles it, and 2 mm at each fold stay single, so they bend easily. Fold every dashed line of the shelf the same way with the colour outside. The shelf strip is 8 + 4 + 5 + 3 cm. Its glued flap slides into the corner under the deck, and the 3, 4 and 5 cm sides set the right angle. The shelf falls over on its own, which shows what the arms do.
2. Glue one tab of each arm to its coloured field on the shelf back and glue a patch over it, 1 mm below the fold. The patch grips the card for 11 mm on both sides of the tab, which should keep the tab from peeling. Draw lines on the box 5 and 11 cm above the table. Lay the box with the lines facing up. The arms and the shelf then lie flat on it and both hands are free. Glue the green tab first, because the orange arm covers its patch, then the orange one. Every tab points to the bottom of the box. Let the glue dry for 5 minutes, stand the box up and set the shelf on one book behind a line 7 cm from the box. The arms are then level.
3. Raise the shelf to two books and seat the figure. Guess how high the front edge stands above the book, then measure it. Pull out the books one at a time, lower the shelf and measure again. The books carry the shelf, so one child has both hands free for the ruler.

The child chooses the figure and its place on the shelf. The oldest group leaves the shelf on one book and puts the other under the back of the box, after peeling the box off the table. The shelf leans forward by the same angle as the box, because the strips keep it parallel to the box and not to the table. A tab glued below its line breaks the equal spacing. The shelf then leans one way at the top and the other way at the bottom, as the first fault shows.

## 📐 Geometry

The [model](scripts/sliding_shelf.py) uses the [measurements in centimetres](dimensions.yaml), 0.5 mm card and an ideal hinge at each fold. It checks that the foot rests on its support, both deck edges are level, the arms clear the books, the table and the patches, and the flap fills its place. It also solves the linkage from its four side lengths alone at 61 heights from the table to the top book. The shelf stays level at every one. With the box tipped 13.3° by one book, the shelf leans 13.3° and its front edge drops 0.9 cm below the back edge.

| Under the shelf | Reach from the box (cm) | Both deck edges above the table (cm) | Lower arm above the books or table (cm) | Lean when the upper tab sits 2 cm too low (°, + towards the front) |
| --------------- | ----------------------: | -----------------------------------: | --------------------------------------: | -----------------------------------------------------------------: |
| Table only      |                    8.49 |                                 8.05 |                                    1.90 |                                                               +4.4 |
| 1 book          |                    9.00 |                                11.05 |                                    1.90 |                                                               −2.1 |
| 2 books         |                    8.49 |                                14.05 |                                    1.37 |                                                               −9.1 |

The books are 3 cm thick in the model. The child compares each front edge with the 8 cm height of the shelf back. The model says nothing about the stiffness of the card, its folds or the glue. Print, physical and child trials are pending. They should check that the shelf settles on each book by its own weight and the figure’s, and that the box stays in place.

## 🧷 Supplies and safety

Reuse a closed box, a cereal box and two books. Allow an estimated CZK 10–30 for tape and glue and borrow scissors and a ruler. Without a printer, rule the strips and patches from the measurements above and mark the back of the shelf 2 cm from its bottom edge. Work at a level indoor table. An adult stays close while the child cuts. Put only a small, light figure on the shelf. Stop if a tab peels. The finished shelf stays glued to its box, so it can be kept and shown again.

## 🔬 Checked science

- In a parallelogram four-bar linkage the shelf back, which is the coupler, keeps its orientation while the arms swing, so it stays upright.[^1] We apply the geometry theorem to the four folds, assuming rigid strips, exact folds and uncrossed arms. A glued card version only approximates it, so a small tilt is possible.

## 📝 Changelog

- **v5.0** — Double both arms and glue their tabs to the shelf and the box under card patches. Join the shelf to a lying box and rearrange the picture guide into 8 steps. Replace the second challenge with a box propped up at the back. Check in the model that the shelf stays level over its whole travel. Set the time to 40–70 minutes.
- **v4.0** — Add a simpler start and a link to *Climbing figure*. Set the suggested age to 7–12 instead of 8–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Shelf, two strips and gauges* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Swing-out shelf* and revise the trial heading.
- **v1.2** — Rewrite the measuring step with drawn lines, and add checked-science sources on the linkage.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Swing-out shelf* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Geometry Module, Quadrilateral Proofs, p. 4-26, Rice University. <https://rusmp.rice.edu/sites/g/files/bxs3761/files/inline-files/Geometry_Module.pdf#page=208>. "If the opposite sides of a quadrilateral are congruent, then the quadrilateral is a parallelogram." Fetched 2026-12-20.
