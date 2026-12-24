# 🧩 Mystery object

Which yes-or-no questions separate a ball, a cube and a long block? The child guesses a question count for each toy, draws a decision tree and follows one branch per answer. The [ticket sorter](../ticket-rule/README.md) applies a rule to each item in a set. Here the aim is to identify one hidden choice through successive questions.

## 🧪 Family trial

Write all three guesses before drawing the map, because the counts can be read from its branches. Keep the same three toys and answer words for every turn. A friend picks a toy silently and may pick the same one again, so that the last toy cannot be guessed by elimination between turns. With the example map the ball takes one question and the cube and long block take two each.

In the challenge for ages 10–12 a teddy joins as the fourth toy. Asking about one toy after another can take three questions. A first question that splits the four toys two and two, for example by colour or shape, brings every toy down to two. The example adapts the decision tree for numbers in CS Unplugged to toys.[^1]

Use a dry indoor table. A soft ball stays put on the sheet more easily than a hard one. If an answer is unclear, stop and agree how to tell the toys apart. Choose toys without magnets or loose parts, because small parts are a hazard to younger children.[^3] Paper, a pencil and toys from home cost an estimated CZK 0–10. Ages 7–12 and 20 minutes are estimates.

## 📐 Model

The [model](scripts/mystery_object.py) uses a 29.7 × 21 cm landscape sheet. The evaluated parts measured 5 cm in diameter for the ball, 4.5 cm on each edge for the cube and 7 × 3.2 × 2.8 cm for the long block. They rested on the sheet at separate centres of −10, 0 and 9.5 cm along its width. The opening shows only the first question and two short arrows, so it does not give the counts away. Family handling and the child’s reading of the branches still need a trial.

## 🔬 Checked science

- A decision tree sends you along one branch for each answer until a single possibility is left.[^1] The source’s tree guesses a number; the card’s tree for three toys is smaller and not balanced (1, 2 and 2 questions).
- Each question has a strictly yes or no answer, so every answer picks one of two branches.[^2]
- Small toy pieces are a choking hazard for children under 3, so younger children are kept away from them.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Leaf identification key*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Mystery object* and revise the trial instructions.
- **v1.2** — Reword the prediction question and steps, and add sources on decision trees and choking hazards.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Mystery object* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Computer Science Unplugged, University of Canterbury. <https://classic.csunplugged.org/documents/books/english/CSUnplugged_OS_2015_v3.1.pdf>. "Here is a chart called a ‘decision tree’ for guessing a number between 0 and 7." Fetched 2026-12-15.

[^3]: Small Parts Ban and Choking Hazard Labeling, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products>. "Children’s products that are intended for use by children under 3 that present a choking, aspiration, or ingestion hazard" Fetched 2026-12-15.

[^2]: Computer Science Unplugged, University of Canterbury. <https://classic.csunplugged.org/documents/books/english/CSUnplugged_OS_2015_v3.1.pdf>. "Any question may be asked, provided that the answer is strictly ‘yes’ or ‘no’." Fetched 2026-12-15.
