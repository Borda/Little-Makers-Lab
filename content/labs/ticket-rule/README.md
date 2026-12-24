# 🎟️ Ticket sorter

How many tickets get into a pretend cinema when a red **or** round mark is enough? Unlike the [colour draw](../colour-draw/README.md), every ticket gets exactly one turn in each round. Only the admission rule changes.

## 🧪 Family trial

Use four white cards or paper scraps of equal size at an indoor table, one red and one blue coloured pencil and a pencil for writing. A child aged 7 or over reads the rules and does every step alone. If the colours are hard to tell apart, the filled shapes stand for red and the empty ones for blue. The design assumes existing supplies, with an estimated CZK 0 additional spend. The age range of 7–12 and the duration of 15 minutes are estimates.

1. Make a filled red circle, a filled red square, an empty blue circle and an empty blue square. Lay the four tickets in a row.
2. Write a guess for all three rules before the first round.
3. Slide each ticket that fits the rule away from the child once. Count them, write the number and put them back in line before the next rule.
4. In the first challenge the child adds the first two results and compares the sum with the third. The red circle was counted in both of the first two rows.
5. In the second challenge the child invents a rule with “and”. The answer depends on the chosen rule. “Red and round” lets in one ticket and “red and blue” lets in none.

The pictures never show the counts. The [drawing](drawings/overlap.svg) places only the red circle, in both ovals, and leaves the other three for the child. The left oval is for red marks and the right one for round marks. The red square belongs in the left oval alone, the blue circle in the right oval alone and the blue square outside both. The expected counts below are deductions for this set, with no family results recorded yet.

| Rule          | Expected tickets admitted              | Count |
| ------------- | -------------------------------------- | ----: |
| Red           | Red square and red circle              |     2 |
| Round         | Red circle and blue circle             |     2 |
| Red or round  | Red square, red circle and blue circle |     3 |
| Red and round | Red circle                             |     1 |

## 📐 Model

The [model](scripts/ticket_rule.py) reads the [dimensions](dimensions.yaml) for one set shared by all three trials. The four evaluated cards each measured 9 × 5 cm with a thickness of 0.035 cm. The two rows and columns each had 0.9 cm of clearance. Each mark spanned 3.4 cm on both axes with a minimum 0.8 cm paper margin. All cards rested on the table. The size is approximate for play. The 11 cm pencils illustrate the colour key. The static check covers fit only. Physical handling, print clarity and the child's interpretation of “or” still need a family trial.

## 🔬 Checked science

- In logic an “or” statement is true unless both parts are false, so the red circle, which is red and round, is admitted under “red or round”; the card counts it once because each ticket moves once.[^1] The zoo ticket or pass is an everyday illustration of the same rule.
- An “and” statement is true only when both parts are true, so only the red circle passes “red and round”.[^2]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Halving the search*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Ticket sorter* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Add checked-science sources on or and and statements, and update the glossary link.
- **v1.0** — Introduce *Ticket sorter* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Basic Forms of Statements, Stanford University (philosophy course page). <https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html>. "a disjunction is true unless both disjuncts are false." Fetched 2026-12-15.

[^2]: Basic Forms of Statements, Stanford University (philosophy course page). <https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html>. "a conjunction is true only if both its conjuncts are true, but false otherwise." Fetched 2026-12-15.
