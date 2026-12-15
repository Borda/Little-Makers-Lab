# 🎟️ Ticket sorter

How many tickets get into a pretend cinema when a red **or** round mark is enough? Unlike the [colour draw](../colour-draw/README.md), every ticket gets exactly one turn in each round. Only the admission rule changes.

## 🧪 Family trial

Use four clean white paper scraps at an indoor table. Choose age-appropriate coloured pencils or crayons and put them down before sorting, following the [CPSC Art and Craft Safety Guide](https://www.cpsc.gov/s3fs-public/blk_media_5015.pdf#page=5) on selecting and supervising children's art materials. If colours are hard to distinguish, pause and use filled marks for red and outlines for blue. The design assumes existing supplies, with an estimated CZK 0 additional spend. The age range of 7–12 and duration of 15 minutes are estimates.

1. Make one circle and one square of each colour. Have an adult read one rule at a time. Record a prediction before moving the tickets.
2. Slide each matching card forward once. Count the admitted tickets, compare with the prediction and return all four before the next round.
3. For the last challenge, replace “or” with “and” while keeping the same set. Ask the child to explain what happened to the red circle.

[Stanford's basic forms of statements](https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html) includes a match on both conditions. The [drawing](drawings/overlap.svg) puts all red marks inside the left loop and all round marks inside the right loop. The red circle lies in the overlap and counts once. The blue square lies outside both. These are deductions for the specified set, with no family results recorded yet.

| Rule          | Expected tickets admitted              | Count |
| ------------- | -------------------------------------- | ----: |
| Red           | Red square and red circle              |     2 |
| Round         | Red circle and blue circle             |     2 |
| Red or round  | Red square, red circle and blue circle |     3 |
| Red and round | Red circle                             |     1 |

## 📐 Model

The [model](scripts/ticket_rule.py) reads the [dimensions](dimensions.yaml) for one set shared by all three trials. The four evaluated cards each measured 9 × 5 cm with a thickness of 0.035 cm. The two rows and columns each had 0.9 cm of clearance. Each mark spanned 3.4 cm on both axes with a minimum 0.8 cm paper margin. All cards rested on the table. The size is approximate for play. The 11 cm pencils illustrate the colour key. The static check covers fit only. Physical handling, print clarity and the child's interpretation of “or” still need a family trial.

## 🔬 Checked science

- In logic an “or” statement is true unless both parts are false, so the red circle, which is red and round, is admitted under “red or round”; the card counts it once because each ticket moves once.[^1]
- An “and” statement is true only when both parts are true, so only the red circle passes “red and round”.[^2]
- Adults supervise closely when children use art materials such as coloured pencils.[^3]

## 📝 Changelog

- **v1.1** — Add checked-science sources on or and and statements, and update the glossary link.
- **v1.0** — Introduce *Ticket sorter* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Basic Forms of Statements, Stanford University (philosophy course page). <https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html>. "a disjunction is true unless both disjuncts are false." Fetched 2026-12-15.

[^2]: Basic Forms of Statements, Stanford University (philosophy course page). <https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html>. "a conjunction is true only if both its conjuncts are true, but false otherwise." Fetched 2026-12-15.

[^3]: Art and Craft Safety Guide, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/blk_media_5015.pdf>. "Supervise children closely to prevent unintended uses of art materials." Fetched 2026-12-15.
