# 🧪 Paper cup stage

## 🔍 Trial design

The child stamps on one upturned paper cup and then in the same way on a board that lies on twelve matching cups. The stamp, the child and the shoe stay the same and only the number of cups changes. Both get one stamp with one foot.

Books are not used as the load. A pile that a young child can stack weighs a few kilograms, which one good paper cup may carry, so nothing would crumple. A patent example for a drink cup gives a paper cup 44 kg before it buckles.[^1] A thin household cup is probably weaker, but its strength is not known. That is why the adult tries one cup beforehand and chooses thinner cups if one stamp does not crush it.

One foot always stays on the floor and an adult holds both hands, so the child never climbs onto the stage. The top of the board is 11 cm above the floor. The board is about 40 × 30 × 2 cm. It ends within 1 cm of the outer cups, so a stamp near its edge does not tip it. A board that bends would load only the cups under the foot. A large cutting board or a shelf works. Cups of 200 ml are about 7.5 cm wide and 9 cm high.

The main test uses 13 cups of the 20. Crushed cups are put aside, and the challenges use undamaged ones. The six cups of the second challenge stand in the four corners and in the middle of the two long sides, so the board does not stick out. The last challenge takes the side cups away and keeps the four corners, because with fewer the board would tip. The runs may give the same count, and a tie is a valid result.

A pack of 20 paper cups is estimated at CZK 20–50. The first cup takes about 2 minutes, the stage about 5 and the stamp and the count about 3.

No family has tried the activity yet. A trial must confirm that a child aged 4 can crush one cup with one stamp, that the board does not slide and how many cups of the stage survive.

## 📐 Geometry

Run `make model paper-cup-stage` from the repository root. The model measures the width and the height of every cup and the underside of the board on their meshes. It checks that the cups do not touch, that all twelve stand fully under the board, that the board reaches at most 1.5 cm past them, that the six cups of the challenge fit and that spare cups remain. It does not calculate the strength of the cups.

## 🔬 Checked science

- A load on many supports is shared among them, so each carries only a part of it.[^2] The source describes a person on a bed of nails. The card applies the same cause to cups under a board.
- A short blow is shared in the same way.[^3] The source shows a bed of nails and a sledgehammer. It also names inertia, which the card does not use.
- The parts are not equal. Supports under the heavier place carry more.[^4] The source describes two hands that hold one pole and compares them with two people carrying a load. The card therefore says "a small part" and the picture with one block on each cup is a simplified model.
- The chair is an everyday application of the same sharing. Its legs do not carry exactly equal parts either.

## 📝 Changelog

- **v1.1** — Redraw the walkthrough.
- **v1.0** — Replace sources that the link check cannot open and check the supporting notes.
- **v1.0** — Introduce *Paper cup stage* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Design estimate, not a science source: [US patent 4578296, Comparative Example 2](https://patents.google.com/patent/US4578296A/en). "For a commercially available high quality papermade drink cup, the buckling strength was 44 kilograms" Fetched 2026-12-24.

[^2]: [1T-02 Bed of Nails, Purdue University Physics Demos](https://www.physics.purdue.edu/demos/display_page.php?item=1T-02). "you are spreading your weight over a large area (hundreds of nail tips" Fetched 2026-12-24.

[^3]: [Inertia and Pressure With Assistance of Bed-of-Nails, Vanderbilt University Physics Demonstrations](https://www.vanderbilt.edu/physicsdemonstration/davesdemos/demonstrations/demo010.htm). "sledgehammer are used to show how forces on an observer can be moderated to be reasonably safe by spreading them out" Fetched 2026-12-24.

[^4]: [9.4 Applications of Statics, College Physics 2e, OpenStax](https://openstax.org/books/college-physics-2e/pages/9-4-applications-of-statics-including-problem-solving-strategies). "This situation is exactly analogous to two people carrying a load; the one closer to the cg carries more of its weight." Fetched 2026-12-24.
