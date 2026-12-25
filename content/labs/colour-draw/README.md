# 🎲 Drawing colours at random

Which colour leads after ten draws, or is it a tie? In this [chapter 12 activity](../../../OUTLINE.md), a child restores the same choices after every draw and compares three short rounds. Allow about 20 minutes for ages 4–12 with an adult. Timing and age suitability are estimates.

## 🧪 Family trial

Work indoors at a table. An adult cuts four identical 6 × 6 cm squares from one piece of white card and puts the scissors away. Give two squares a blue circle each and the others a red triangle each. The shapes let children recognise the two groups without relying on colour. Let the ink dry. Check that the paper bag hides the marks and the child can reach in and mix the cards freely. Stop and replace any card that feels different, including one with a bent corner.

For each of three rounds, draw the prediction next to the round number: a circle, a triangle or an equals sign for a tie. Use the same bag and cards. Mix before every draw, pick one card without looking, mark its column once and return the card. Check that the row contains ten marks in total and compare it with the prediction. Help younger children count aloud. If two cards stick, separate them, return both and mix again before counting that draw.

The youngest children play a fourth round and look for a change. Ages 7–9 compare the gap between the colours in every round. In the last challenge, remove just one red triangle before starting another round of ten. Two of the three remaining cards have blue circles. Even with this advantage, blue need not lead in any particular round.

## 📐 Geometry

The [model](scripts/colour_draw.py) uses the [dimensions](dimensions.yaml) of a sample bag with a 14 × 11 cm base, 14 cm height and 1.5 cm inward pleats. The checked opening leaves an 11 × 11 cm passage for the 8.49 cm diagonal of a square. All four cards measured 6 × 6 × 0.03 cm and rested on the table. The calculated stack heights from the measured thicknesses were 0.12 cm for four cards and 0.09 cm for three. All three regular rounds use the same geometry.

The static model checks card clearance. A family trial still needs to check hand access, mixing, tactile clues, tally space and the time estimate. No physical or child trial is recorded.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 when reusing a clean opaque paper bag, a 12 × 18 cm offcut of white card, which leaves two spare squares, and household tools. Borrow a ruler, scissors and blue and red felt-tip pens if needed. No purchase prices were checked.

- [OpenStax, Independent and mutually exclusive events](https://openstax.org/books/introductory-statistics/pages/3-2-independent-and-mutually-exclusive-events) explains random sampling with replacement. This version uses two equal pairs of marked cards. With uniform random draws, each colour has a one-half chance on each draw, even after a streak.
- The adult handles the cutting to keep all four squares alike.

## 🔬 Checked science

- Each card goes back into the bag after a draw, so every draw has the same chances and an earlier draw does not change the next one.[^1]
- Ten draws from a fair bag do not have to split five and five: only over many draws does the share of each colour settle near its chance.[^2] The source states the long-run rule; the card's "only sometimes" is our own arithmetic (five and five happens in 252 of 1024 equally likely ten-draw sequences, about 25 %), which the page does not give.
- With one red card removed, blue has two of the three cards, so blue has a 2 in 3 chance on each draw and red 1 in 3.[^3] This holds only when the cards feel the same, which is why the card says to replace any bent card. A short round can still end with red ahead.
- A dice forgets its last roll: one roll does not change the chances of the next.[^4]

## 📝 Changelog

- **v4.1** — Redraw the walkthrough.
- **v4.0** — Add a simpler start and a link to *Tossing a coin*. Redraw the illustrations in the shared style. Revise the steps, supplies, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *The colour draw* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v2.0** — Add a coin-toss challenge to compare with colour draws, and add checked-science sources.
- **v1.0** — Introduce *The colour draw* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Independent and Mutually Exclusive Events, Introductory Statistics, OpenStax. <https://openstax.org/books/introductory-statistics/pages/3-2-independent-and-mutually-exclusive-events>. "the result of the first pick will not change the probabilities for the second pick." Fetched 2026-12-15.

[^2]: 3.1 Terminology, Introductory Statistics, OpenStax. <https://openstax.org/books/introductory-statistics/pages/3-1-terminology>. "Even though the outcomes do not happen according to any set pattern or order, overall, the long-term observed relative frequency will approach the theoretical probability." Fetched 2026-12-15.

[^3]: 3.1 Terminology, Introductory Statistics, OpenStax. <https://openstax.org/books/introductory-statistics/pages/3-1-terminology>. "count the number of outcomes for event A and divide by the total number of outcomes in the sample space." Fetched 2026-12-15.

[^4]: Independent and Mutually Exclusive Events, Introductory Statistics, OpenStax. <https://openstax.org/books/introductory-statistics/pages/3-2-independent-and-mutually-exclusive-events>. "The outcome of the first roll does not change the probability for the outcome of the second roll." Fetched 2026-12-24.
