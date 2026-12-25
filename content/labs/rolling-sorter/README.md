# 🧪 The sorting hill

## 🔍 Trial design

One fixed gentle slope answers for each thing: it stays or it goes. The child tests a ball, then the same cardboard tube standing up and lying down. Turning one object changes the answer, so shape and position decide, not weight or material. The child points to a guess before each release and draws one dot in the table.

The 60 × 40 cm board lies with 8 cm of its length on an 8 cm stack of books. The tube is a dry toilet roll core. It must be round, because a flattened side works like a flat base, and it lies across the board with its holes facing the sides. A tube that points one hole at the box has no reason to roll, which is the puzzle for ages 10–12. The box on its side catches whatever goes. A light tube can stop on a soft towel, so the board stays bare.

A physical trial must confirm that the standing tube does not slide on a very smooth board, that the lying tube starts at the first release and how many exercise books start each thing. An uneven floor changes that last result. All parts come from home and nothing is used up, CZK 0. Building takes about 4 minutes, the three tests about 6 and one challenge about 5.

## 📐 Geometry

Run `make model rolling-sorter` from the repository root. The model checks that the board touches the edge of the stack and the floor, that the slope of 8.8° stays below half of the 24.2° at which the tube would tip, that the box opening spans the board and that the ball fits inside. It does not simulate friction or rolling.

## 🔬 Checked science

- Part of a thing's own weight pulls it down a slope.[^5]
- Friction can act between things at rest,[^1] so the board can hold the standing tube.
- Friction also makes a round thing roll down a slope instead of slipping.[^2] The card therefore says that friction turns the round side, never that round things have no friction.
- A person tips over once the centre of gravity is no longer above the base of support.[^3] The model applies the same limit to the standing tube.
- Tyres roll in the same way when a car moves off slowly.[^4]

## 📝 Changelog

- **v1.1** — Redraw the walkthrough.
- **v1.0** — Introduce *The sorting hill* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^5]: [OpenStax, University Physics Volume 1, 6.2 Friction](https://openstax.org/books/university-physics-volume-1/pages/6-2-friction): "The component of the weight down the slope is equal to". Fetched 2026-12-24.

[^1]: [OpenStax, University Physics Volume 1, 6.2 Friction](https://openstax.org/books/university-physics-volume-1/pages/6-2-friction): "When objects are stationary, static friction can act between them". Fetched 2026-12-24.

[^2]: [OpenStax, University Physics Volume 1, 11.1 Rolling Motion](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion): "Friction makes the cylinder roll down the plane rather than slip." Fetched 2026-12-24.

[^3]: [OpenStax, College Physics 2e, 9.3 Stability](https://openstax.org/books/college-physics-2e/pages/9-3-stability): "The critical point is reached when the cg is no longer above the base of support." Fetched 2026-12-24.

[^4]: [OpenStax, University Physics Volume 1, 11.1 Rolling Motion](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion): "causing the car to move forward, then the tires roll without slipping." Fetched 2026-12-24.
