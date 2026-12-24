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
- A short blow is shared in the same way.[^3]
- The parts are not equal. Supports under the heavier place carry more.[^4] The card therefore says "a small part" and the picture with one block on each cup is a simplified model.
- The chair is an everyday application of the same sharing. Its legs do not carry exactly equal parts either.

## 📝 Changelog

- **v1.0** — Introduce *Paper cup stage* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Design estimate, not a science source: [US patent 4578296, Comparative Example 2](https://patents.google.com/patent/US4578296A/en). "For a commercially available high quality papermade drink cup, the buckling strength was 44 kilograms" Fetched 2026-12-24.

[^2]: [Bed of Nails, University of Wisconsin–Madison Physics](https://wiki.physics.wisc.edu/facultywiki/BedofNails). "is spread out among all the nails that are in contact with the volunteer" Fetched 2026-12-24.

[^3]: [Bed of Nails, University of Wisconsin–Madison Physics](https://wiki.physics.wisc.edu/facultywiki/BedofNails). "The force imparted by the hammer is distributed across all of these nails." Fetched 2026-12-24.

[^4]: [Bed of Nails, University of Wisconsin–Madison Physics](https://wiki.physics.wisc.edu/facultywiki/BedofNails). "more weight will be supported by some nails than others" Fetched 2026-12-24.
