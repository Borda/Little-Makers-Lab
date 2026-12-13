# 🔁 Dance loop cards

Can a single card keep every move of a dance in the right order? In the [lost paper robot](../paper-robot/README.md), children replace a command to change what happens. Here, they keep the dance the same while shortening the instructions. Allow about 20 minutes for ages 6–12. The timing and age range are estimates.

## 🧪 Family trial

1. Clear an indoor table. Choose two quiet, comfortable gestures that can be performed while seated. Use a gentle clap for the circle and a light table tap for the triangle, or agree on two alternatives and use them throughout. Pause if a gesture is uncomfortable and restart that comparison with a comfortable substitute.
2. Copy the cards from the [comparison](drawings/loops.svg). In each of the three trials, set out two, three or four pairs, always with the circle before the triangle. Predict whether the loop card will give the same movements.
3. Perform the long row from left to right. Perform the loop card by starting with the circle, doing the triangle next, and repeating that whole pair the stated number of times in total.
4. Ask a partner to track each gesture in order. Record the count and whether both versions match. The expected counts are four, six and eight moves. The long row uses four, six or eight cards. Its loop uses one card for the same dance.

## 📐 Geometry

The [model](scripts/dance_loop.py) reads the [card sizes in centimetres](dimensions.yaml). All eleven 4 × 4 cm cards rest separately on the table. The measured minimum gap is 0.600 cm. The tightest ink margin is 0.600 cm. The check expands each loop and compares the resulting gesture order with the matching prefix of the eight-card row. The fit stamp records the static model. Dance usability and print readability at actual size still need family checks.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with scrap paper and a borrowed dark marker or pencil. The shapes, rather than the paper colours, specify the gestures.

[Code.org’s Getting Loopy lesson](https://code.org/curriculum/course2/5/Teacher.pdf) introduces counted repetitions through dance. This version uses two seated gestures, one card showing the pair and repeat count, and three matched comparisons without music or electronics.

## 📝 Changelog

- **v1.0** — Introduce *Dance loop cards* with Czech and English instructions, printable illustrations and a 3D assembly model.
