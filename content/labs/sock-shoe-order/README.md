# 🧦 Sock or shoe first?

## 🔍 Trial design

A soft toy marks the start of a row of two picture cards. The child sits on the floor, dresses one bare foot by the cards, takes everything off, swaps the cards and dresses the foot again. The same two commands end with the shoe or with the sock on the toes. The third run puts the cards back, so the child sees whether the first result returns and finishes with nothing slippery on the outside. Guesses and results are dots in the colour of the sock or the shoe, so nobody has to read or write.

The sock belongs to an adult and must stretch over the child's light shoe. A slipper with a thin sole works as well. A thick or rough sole can catch the knit. The child never stands or walks with the sock over the shoe. The adult cuts out and draws the two cards in advance and may hold the heel. A physical trial must confirm that children aged 4 can pull the sock over the shoe with this little help.

Everything is reused from home. Estimated consumables CZK 0–5. The guesses take about 2 minutes, each of the three runs about 3 and the changes between them about 2.

## 📐 Geometry

Run `make model sock-shoe-order` from the repository root. The model checks that the 10 × 10 cm cards lie separately in one row beside the toy, that the 18 cm shoe is longer than the 16 cm foot and that the 9 cm wide sock, stretched 1.7 times, passes around the 7 × 7 cm shoe. The stretch is an assumed value for a knitted sock, not a measurement.

## 🔬 Checked science

- A computer carries out commands in the order in which they are listed.[^1] The first one is completed before the second one starts.[^2]
- The same instructions in a different order can give a different outcome.[^3] The sock and the shoe show this directly, because the thing put on last covers the first one on the toes.

The clap in the challenge for ages 4–6 leaves the foot unchanged. This follows from the action and needs no source.

## 📝 Changelog

- **v1.1** — Redraw the walkthrough.
- **v1.0** — Introduce *Sock or shoe first?* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [Sequential Execution, CS 310, University of Wisconsin–Madison](https://pages.cs.wisc.edu/~cs310-1/modules/Programming/Sequential%20and%20Iterative%20Execution/Sequential%20Execution/TopicDiscussion.xhtml): "Sequential execution means that each command in a program script executes in the order in which it is listed in the program." Fetched 2026-12-24.

[^2]: [Sequential Execution, CS 310, University of Wisconsin–Madison](https://pages.cs.wisc.edu/~cs310-1/modules/Programming/Sequential%20and%20Iterative%20Execution/Sequential%20Execution/TopicDiscussion.xhtml): "The first command in the sequence executes first and when it is complete, the second command executes, and so on." Fetched 2026-12-24.

[^3]: [Same but different, Teach Computing](https://teachcomputing.org/curriculum/key-stage-1/programming-a-robot-algorithms/same-but-different): "I can show the difference in outcomes between two sequences that consist of the same commands" Fetched 2026-12-24.
