# 🔑 Two-condition paper lock

Build a paper lock and find which pair of bolt settings lets the same key through. The bolts represent two independent conditions. Their windows have to line up at the same time for the key to descend through the fixed mat. In formal logic this combination is a conjunction. [Stanford, Basic Forms of Statements](https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html)

## 🧪 Family trial

Work at a dry, level indoor table. An adult supervises age-appropriate scissors and cuts the three enclosed openings on a cutting mat. Put the blade away immediately.

The template uses one A4 sheet of light card and four short strips of tape. Use ordinary printer paper mounted with a glue stick on light card if the printer cannot take card. The estimated material cost is CZK 5–20 using existing household supplies and existing or borrowed tools. Ages 7–12 and 25–35 minutes are design estimates.

1. Print at actual size, measure both sides of the 5 × 5 cm square and cut the outlines. An adult cuts the three windows. Set the books 4 cm apart and tape the mat over the gap. Lay the bolts across each other with the arrows by the numbered marks. The letter B stands upright when its bolt lies the right way.
2. Write a guess in the corner of every table cell. Test all four pairs three times each. Keep the key, insertion point and direction fixed. Set the two arrows before every attempt.
3. Record a pass only when the key handle rests on the top bolt without forcing it. A stopped key stands on its tip about 2.5 cm higher. The numbers identify positions and have no effect on the movement.

## 📐 Model

The [geometry check](scripts/paper_lock.py) measures evaluated mesh bounds and casts rays at the corners of the key blade through each sheet. The books have a 4 cm gap beneath the mat's 2.4 cm window. Each bolt has a 1.8 cm window and moves 2.5 cm between its marks. The key blade is 1.2 cm wide and 2.5 cm long. Its 2.8 cm handle cannot pass the window, so it rests on the top bolt. The tip is then below all three cards and above the table, also with books only 3 cm high. [Model dimensions](dimensions.yaml)

| A setting | B setting | Model result  |
| --------- | --------- | ------------- |
| 1         | 1         | B blocks      |
| 1         | 2         | Passes        |
| 2         | 1         | A and B block |
| 2         | 2         | A blocks      |

The rigid model checks fit and obstruction. Cutting accuracy, paper stiffness, hand placement and a child following the instructions still need a printed family trial. Keep the mat flat and stop if a bolt shifts or the key folds.

## 🔬 Checked science

- An “and” statement is true only if both parts are true, so the key passes only when both bolt windows are over the mat window.[^1]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Ticket sorter*. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Two-condition paper lock* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Add checked-science sources on logic and craft safety, and reword the safety text.
- **v1.0** — Introduce *Two-condition paper lock* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Basic Forms of Statements, Stanford University (philosophy course page). <https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html>. "a conjunction is true only if both its conjuncts are true, but false otherwise." Fetched 2026-12-15.
