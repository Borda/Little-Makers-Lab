# 🔑 Two-condition paper lock

Build a paper lock into the lid of a shoebox and find which pair of bolt settings lets the key fall inside. The bolts represent two independent conditions. Their windows have to line up at the same time for the key to pass through the hole in the lid. In formal logic this combination is a conjunction. [Stanford, Basic Forms of Statements](https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html)

## 🧪 Family trial

Work at a dry, level indoor table. An adult supervises age-appropriate scissors and cuts three enclosed openings. For the opening in the lid, a book and a cutting mat support the lid from inside. Put the blade away immediately.

The template uses one A4 sheet of light card. Use ordinary printer paper mounted with a glue stick on light card if the printer cannot take card. The box is a reused shoebox with a loose lid of at least 17 × 24 cm. The estimated material cost is CZK 5–20 using existing household supplies and existing or borrowed tools. Ages 7–12 and 20–40 minutes are design estimates.

1. Print at actual size, measure both sides of the 5 × 5 cm square and cut the outlines. Glue the mat to the lid before the adult cuts, so that one cut makes both openings line up.
2. Fold a handle at each end of both bolts. Each bolt slides under two card straps. Glue goes only on the printed green squares, 2 mm clear of the bolt on each side. A strap rests on two squares and holds the bolt when the lid is lifted.
3. The handle that touches its strap names the setting: A1, A2, B1 or B2. The stops replace marks and arrows, so a bolt cannot drift during a trial.
4. Write a guess in the corner of every table cell. Test all four pairs three times each. Keep the key, drop point and direction fixed. Slide both bolts to their stops before every attempt.
5. Record a pass only when the key falls into the box without a push. A stopped key stays on top of the bolts. Lift the lid to fetch the key after each pass. The numbers identify positions and have no effect on the movement.

The lock guards the opening. The lid itself stays loose, so the child can always reach the key.

## 📐 Model

The [geometry check](scripts/paper_lock.py) measures evaluated mesh bounds and casts rays at the edges of the widest part of the key through each sheet. The lid and mat share a 2.8 cm opening. Each bolt has a 2.2 cm window and moves 2.5 cm between its handle stops. The key is 1.6 cm wide and 5.5 cm long, so it has 3 mm of play on each side and falls completely into a box 10 cm high. The model also confirms that each named handle meets its strap, that neither bolt touches the straps of the other one and that a key turned by a quarter gives the same four results. [Model dimensions](dimensions.yaml)

| A setting | B setting | Model result  |
| --------- | --------- | ------------- |
| A1        | B1        | B blocks      |
| A1        | B2        | Passes        |
| A2        | B1        | A and B block |
| A2        | B2        | A blocks      |

The rigid model checks fit and obstruction. Cutting and gluing accuracy, friction under the straps, the stiffness of the folded handles, a clean fall of the key and a child following the instructions still need a printed family trial. Stop if a bolt sticks or the key folds.

## 🔬 Checked science

- An “and” statement is true only if both parts are true, so the key passes only when both bolt windows are over the hole in the lid.[^1]

## 📝 Changelog

- **v4.0** — Build the lock into a shoebox lid, so that the key falls inside when both windows line up. Hold the bolts under glued straps and stop them with folded handles A1, A2, B1 and B2. Give the key a head and a tooth. Replace the layer-swap challenge with a turned key. Update the template, illustrations, model and time. Set the time to 20–40 minutes.
- **v3.0** — Add a simpler start and a link to *Ticket sorter*. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Two-condition paper lock* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Add checked-science sources on logic and craft safety, and reword the safety text.
- **v1.0** — Introduce *Two-condition paper lock* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Basic Forms of Statements, Stanford University (philosophy course page). <https://web.stanford.edu/~bobonich/terms.concepts/basic.statements.html>. "a conjunction is true only if both its conjuncts are true, but false otherwise." Fetched 2026-12-15.
