# 🧪 Rolling print tube

## 🔍 Trial design

Two rollers carry the same single string foot. Each rolls once along its own clay path, starting with the foot down at the start. The child guesses the number of prints, then counts them, so the test needs no units. One foot that leaves several prints is the surprise, and the change of roller shows that the thickness sets their number. *Wheel size test* measures the distance of one turn with bare lids. Here the roller writes its own turns into the clay.

The thin roller is a closed glue stick 25 mm thick and about 10 cm long. The thick roller is a toilet roll core 45 mm thick and 10 cm long, stuffed with a sock so that a pressing hand does not flatten it. The adult bends one 6 cm string for each roller into the same open shape and winds clear tape once round the roller over it. A ring round the roller would print an endless line, so the foot must not close round it. The third string is for the second foot in the challenge for ages 10–12.

Each path starts as a rolled snake of about 110 cm³, which takes roughly 200 g of clay, and is patted flat to about 5 cm wide and 8 mm thick. The two paths lie side by side, so the first row of prints stays for comparison. Soft salt dough replaces the clay at almost no cost. If either sticks to the roller, let its surface dry for a few minutes.

A physical trial must confirm that a child of 4 presses hard enough for a clear print and that the clay does not lift with the roller. Salt dough costs an estimated CZK 10. New modelling clay in this amount can pass CZK 50, so salt dough is the budget route. The rest comes from home. Both can be reused. The paths take about 8 minutes, the guess 1, the two runs 4, the counting 2 and one challenge about 5.

## 📐 Geometry

Run `make model rolling-print-tube` from the repository root. The model checks that a 28 cm path holds four whole prints of the thin roller and two of the thick one, that the string is thinner than the clay, that each roller stays clear of the other path and that both rollers rest on the table. A full turn is 7.9 cm for the thin roller and 14.1 cm for the thick one. With a second foot opposite the first, the thick roller has room for four prints. A glue stick 30 mm thick leaves three whole prints, still more than the core. The model does not simulate soft clay.

## 🔬 Checked science

- After one full turn, every point of a round body is back in its place.[^1] The foot therefore points down once in each turn.
- A rolling wheel lays its outer surface along the ground over exactly the distance it travels.[^2] A thicker roller has a longer way round, so its foot returns after a longer distance. This holds for rolling without slipping. Soft clay and a slipping hand can shift a print a little.
- The wheel with a pebble follows from the same two statements and is not a separate observation.

## 📝 Changelog

- **v1.0** — Introduce *Rolling print tube* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [OpenStax, Physics, 6.1 Angle of Rotation and Angular Velocity](https://openstax.org/books/physics/pages/6-1-angle-of-rotation-and-angular-velocity): "A revolution is one complete rotation, where every point on the circle returns to its original position." Fetched 2026-12-24.

[^2]: [OpenStax, University Physics Volume 1, 11.1 Rolling Motion](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion): "As the wheel rolls from point A to point B, its outer surface maps onto the ground by exactly the distance travelled". Fetched 2026-12-24.
