# 🔁 Dance loop cards

How many moves does one card ask for when it shows a clap, a tap and ×3? In the [lost paper robot](../paper-robot/README.md), children replace a command to change what happens. Here, they keep the dance the same while shortening the instructions. Allow about 25 minutes for ages 7–12: about 13 for measuring, cutting and drawing and 12 for three loops. The timing and age range are estimates.

## 🧪 Family trial

1. Draw a grid of 3 rows of 4 squares, each 4 × 4 cm, in a corner of an A4 sheet. Starting in the corner saves two long cuts. A child of 7 cuts the straight lines alone. Put the scissors away afterwards.
2. Draw four circles, four triangles and the three loops from the [opening picture](drawings/cover.svg), each on its own card. The twelfth card stays blank for the challenge.
3. Sit at a cleared table. Clap for a circle and gently tap the table for a triangle, or agree on two other quiet, comfortable gestures and use them throughout. Write a guess for all three loops before the first dance. A common guess counts only the number on the card.
4. Lay the pairs for the loop, always with the circle before the triangle. Dance the row from left to right and count the moves aloud. Cover the row and dance the same loop from its card alone.
5. The expected counts are four, six and eight moves. The long row uses four, six or eight cards. Its loop uses one card for the same dance. The challenge card with one circle, two triangles and ×2 gives six moves and needs two circle and four triangle cards.

## 📐 Geometry

The [model](scripts/dance_loop.py) reads the [card sizes in centimetres](dimensions.yaml). All twelve 4 × 4 cm cards rest separately on the table, sorted into circles, loops with the blank card and triangles. The measured minimum gap is 0.600 cm. The tightest ink margin is 0.600 cm. The check also confirms that the set holds enough circles and triangles for every loop. The grid of 16 × 12 cm fits on one A4 sheet. The fit stamp records the static model. Dance usability and print readability at actual size still need family checks.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with scrap paper and a borrowed dark marker or pencil. The shapes, not colours, specify the gestures, so one pen is enough.

[Teach Computing’s primary glossary](https://teachcomputing.org/primary-computing-glossary) defines a count-controlled loop as a command that repeats a section of code a set number of times.[^1] This version uses two seated gestures, one card showing the pair and repeat count, and three matched comparisons without music or electronics.

## 🔬 Checked science

- A loop repeats a defined section a set number of times, as the repeat count on the loop card does.[^1] The source defines it for program code; the dance card is an unplugged model of it.
- A dance written as cards is an ordered set of steps, so the order of the pair must be kept.[^2]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Towers of Hanoi*. Set the suggested age to 7–12 instead of 6–12. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Dance loop cards* and revise the trial instructions.
- **v1.1** — Replace the Code.org reference with a primary computing glossary and add checked-science sources.
- **v1.0** — Introduce *Dance loop cards* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Primary computing glossary, Teach Computing (National Centre for Computing Education). <https://teachcomputing.org/primary-computing-glossary>. "A command that repeatedly runs a defined section of code a predefined number of times." Fetched 2026-12-24.

[^2]: Primary computing glossary, Teach Computing (National Centre for Computing Education). <https://teachcomputing.org/primary-computing-glossary>. "A precise set of ordered steps that can be followed by a human and implemented on a computer to achieve a task." Fetched 2026-12-24.
