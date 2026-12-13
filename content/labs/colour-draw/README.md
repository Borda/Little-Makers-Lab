# 🎲 Drawing colours at random

Which colour leads after ten draws, or is it a tie? In this [chapter 12 activity](../../../OUTLINE.md), a child restores the same choices after every draw and compares three short rounds. Allow about 20 minutes for ages 4–12 with an adult. Timing and age suitability are estimates.

## 🧪 Family trial

Work indoors at a table. An adult cuts four identical 6 × 6 cm squares from one piece of white card and puts the scissors away. Give two squares a blue circle each and the others a red triangle each. The shapes let children recognise the two groups without relying on colour. Let the ink dry. Check that the paper bag hides the marks and the child can reach in and mix the cards freely. Stop and replace any card that feels different, including one with a bent corner.

For each of three rounds, predict a colour or a tie. Use the same bag and cards. Mix before every draw, pick one card without looking, mark its column once and return the card. Check that the row contains ten marks in total and compare it with the prediction. Help younger children count aloud. If two cards stick, separate them, return both and mix again before counting that draw.

In the last challenge, remove just one red triangle before starting another round of ten. Two of the three remaining cards have blue circles. Even with this advantage, blue need not lead in any particular round.

## 📐 Geometry

The [model](scripts/colour_draw.py) uses the [dimensions](dimensions.yaml) of a sample bag with a 14 × 11 cm base, 14 cm height and 1.5 cm inward pleats. The checked opening leaves an 11 × 11 cm passage for the 8.49 cm diagonal of a square. All four cards measured 6 × 6 × 0.03 cm and rested on the table. The calculated stack heights from the measured thicknesses were 0.12 cm for four cards and 0.09 cm for three. All three regular rounds use the same geometry.

The static model checks card clearance. A family trial still needs to check hand access, mixing, tactile clues, tally space and the time estimate. No physical or child trial is recorded.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 when reusing a clean opaque paper bag, a 12 × 12 cm offcut of white card and household tools. Borrow a ruler, scissors and blue and red felt-tip pens if needed. No purchase prices were checked.

- [OpenStax, Independent and mutually exclusive events](https://openstax.org/books/introductory-statistics/pages/3-2-independent-and-mutually-exclusive-events) explains random sampling with replacement. This version uses two equal pairs of marked cards. With uniform random draws, each colour has a one-half chance on each draw, even after a streak.
- [Leicestershire Partnership NHS Trust, Let me cut with scissors](https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2) recommends supervision and putting scissors down before changing activities. Here the adult handles the cutting to keep all four squares alike.

## 📝 Changelog

- **v1.0** — Introduce *The colour draw* with Czech and English instructions, printable illustrations and a 3D assembly model.
