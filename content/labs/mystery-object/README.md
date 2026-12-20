# 🧩 Mystery object

Which yes-or-no questions separate a ball, a cube and a long block? The child builds a decision tree, chooses a prediction and follows one branch per answer. The [ticket sorter](../ticket-rule/README.md) applies a rule to each item in a set. Here the aim is to identify one hidden choice through successive questions.

## 🧪 Family trial

Keep the same three objects, answer words and question map for every turn. After each turn compare the object identified by the map with the partner’s choice. For the example map, the ball takes one question and the cube and long block take two each. These counts follow directly from the branches. Try a different first question without changing the three available objects and check the new map on all three. The example adapts [CS Unplugged’s yes-or-no decision tree](https://classic.csunplugged.org/documents/books/english/CSUnplugged_OS_2015_v3.1.pdf#page=55) from numbers to toys.

Use a dry indoor table, intact large toy pieces and a pencil. If the choice is unclear, stop and agree how to tell the pieces apart before resuming. Choose borrowed pieces without magnets or loose accessories and use the [CPSC guidance on small parts](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Toys) when younger children share the room. One sheet and an existing pencil and toy set cost an estimated CZK 0–10. Ages 7–12 and 20 minutes are estimates.

## 📐 Model

The [model](scripts/mystery_object.py) uses a 29.7 × 21 cm landscape sheet. The evaluated parts measured 5 cm in diameter for the ball, 4.5 cm on each edge for the cube and 7 × 3.2 × 2.8 cm for the long block. They rested on the sheet at separate leaf centres of −10, 0 and 9.5 cm along its width. Family handling and the child’s reading of the branches still need a trial.

## 🔬 Checked science

- A decision tree sends you along one branch for each answer until a single possibility is left.[^1] The source’s tree guesses a number; the card’s tree for three toys is smaller and not balanced (1, 2 and 2 questions).
- Each question has a strictly yes or no answer, so every answer picks one of two branches.[^2]
- Small toy pieces are a choking hazard for children under 3, so younger children are kept away from them.[^3]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Mystery object* and revise the trial instructions.
- **v1.2** — Reword the prediction question and steps, and add sources on decision trees and choking hazards.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Mystery object* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Computer Science Unplugged, University of Canterbury. <https://classic.csunplugged.org/documents/books/english/CSUnplugged_OS_2015_v3.1.pdf>. "Here is a chart called a ‘decision tree’ for guessing a number between 0 and 7." Fetched 2026-12-15.

[^2]: Computer Science Unplugged, University of Canterbury. <https://classic.csunplugged.org/documents/books/english/CSUnplugged_OS_2015_v3.1.pdf>. "Any question may be asked, provided that the answer is strictly ‘yes’ or ‘no’." Fetched 2026-12-15.

[^3]: Small Parts Ban and Choking Hazard Labeling, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products>. "Children’s products that are intended for use by children under 3 that present a choking, aspiration, or ingestion hazard" Fetched 2026-12-15.
