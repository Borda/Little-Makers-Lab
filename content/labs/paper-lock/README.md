# 🔑 Two-condition paper lock

Build a paper lock and find which pair of bolt settings lets the same key through. The bolts represent two independent conditions. Their windows have to line up at the same time for the key to descend through the fixed mat. In formal logic this combination is a conjunction. [Stanford, Basic Forms of Statements](https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html)

## 🧪 Family trial

Work at a dry, level indoor table. An adult supervises age-appropriate scissors and cuts the three enclosed openings on a cutting mat. Put the blade away immediately. This follows Health Canada's guidance on the risk of cuts and close supervision during children's crafts. [Health Canada, Arts and crafts safety](https://www.canada.ca/en/health-canada/services/home-garden-safety/use-arts-crafts-materials-safely.html)

The template uses one A4 sheet of light card and four short strips of tape. Use ordinary printer paper mounted with a glue stick on light card if the printer cannot take card. The estimated material cost is CZK 5–20 using existing household supplies and existing or borrowed tools. Ages 7–12 and 25–35 minutes are design estimates.

1. Print at actual size, measure both sides of the 5 × 5 cm square and cut the parts. Orient the two bolts perpendicular to each other on the taped mat, with their index arrows by the numbered marks.
2. Predict which pairs of settings let the key through. Test all four pairs three times each. Keep the key, insertion point, direction and depth criterion fixed. Set the two arrows before every attempt.
3. Record a pass only when the black line descends to the top bolt without forcing it. The numbers identify positions and have no effect on the movement. Swap B's labels to test that distinction.

## 📐 Model

The [geometry check](scripts/paper_lock.py) measures evaluated mesh bounds and casts rays at the corners of the key blade through each sheet. The books have a 4 cm gap beneath the mat's 2.4 cm window. Each bolt has a 1.8 cm window and moves 2.5 cm between its marks. The key blade is 1.2 cm wide with a target insertion of 2 cm. At that depth the tip is below all three cards and above the table. [Model dimensions](dimensions.yaml)

| A setting | B setting | Model result  |
| --------- | --------- | ------------- |
| 1         | 1         | B blocks      |
| 1         | 2         | Passes        |
| 2         | 1         | A and B block |
| 2         | 2         | A blocks      |

The rigid model checks fit and obstruction. Cutting accuracy, paper stiffness, hand placement and a child following the instructions still need a printed family trial. Keep the mat flat and stop if a bolt shifts or the key folds.

## 🔬 Checked science

- An “and” statement is true only if both parts are true, so the key passes only when both bolt windows are over the mat window.[^1]
- Scissors and blades cause cuts in children’s crafts.[^2]
- An adult supervises children closely during crafts, so the adult cuts the windows.[^3]

## 📝 Changelog

- **v1.1** — Add checked-science sources on logic and craft safety, and reword the safety text.
- **v1.0** — Introduce *Two-condition paper lock* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Basic Forms of Statements, Stanford University (philosophy course page). <https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html>. "a conjunction is true only if both its conjuncts are true, but false otherwise." Fetched 2026-12-15.

[^2]: Use arts and crafts materials safely, Health Canada. <https://www.canada.ca/en/health-canada/services/home-garden-safety/use-arts-crafts-materials-safely.html>. "cuts from scissors or blades" Fetched 2026-12-15.

[^3]: Use arts and crafts materials safely, Health Canada. <https://www.canada.ca/en/health-canada/services/home-garden-safety/use-arts-crafts-materials-safely.html>. "Supervise children closely at all times." Fetched 2026-12-15.
