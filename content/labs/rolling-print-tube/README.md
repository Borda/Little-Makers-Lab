# 🧪 Rolling print tube

## 🔍 Trial design

Two rollers carry the same single foot with three toes, cut from two layers of card. Each rolls once along its own clay path, starting with the foot down at the start. The child guesses the number of prints, then counts them, so the test needs no units. One foot that leaves several prints is the surprise, and the change of roller shows that the thickness sets their number. *Wheel size test* measures the distance of one turn with bare lids. Here the roller writes its own turns into the clay.

The thin roller is a closed glue stick 25 mm thick and about 10 cm long. The thick roller is a toilet roll core 45 mm thick and 10 cm long, stuffed with a sock so that a pressing hand does not flatten it. Each foot is 3 cm long and 2.4 cm wide. A piece of cereal box, 12 × 8 cm, is folded in half, so one cut gives the two matching layers of a foot, about 1 mm thick together. The strip has room for a third foot for the challenge for ages 10–12.

The plain sides are glued together and the printed sides face out, where they resist damp clay. The layers go round the roller while the glue is wet, so they set in the curve of the roller. One turn of clear tape 48 mm wide covers the foot with 1 cm to spare on both sides, because paper glue alone does not hold on a plastic glue stick. Narrow tape needs two or three turns side by side. The child draws the feet, glues them, bends them and holds them. The adult cuts and winds the tape. A foot must not reach all the way round the roller, or it would print an endless line.

Each path starts as a rolled snake of about 110 cm³, which takes roughly 200 g of clay, and is patted flat to about 5 cm wide and 8 mm thick. The two paths lie side by side, so the first row of prints stays for comparison. Soft salt dough replaces the clay at almost no cost. If either sticks to the roller, let its surface dry for a few minutes.

A physical trial must confirm that a child of 4 presses hard enough for a clear print of a foot 1 mm thick under tape, that the toes stay down on the thin roller and that the clay does not lift with the roller. Salt dough costs an estimated CZK 10. New modelling clay in this amount can pass CZK 50, so salt dough is the budget route. The rest comes from home. Both can be reused. The printed time of 25–50 minutes is an estimate that nobody has measured.

| Part                                     | Quick child of 12 (min) | Slow child of 4 (min) |
| ---------------------------------------- | ----------------------- | --------------------- |
| Draw and cut two feet                    | 4                       | 8                     |
| Glue, bend and tape them, stuff the tube | 6                       | 12                    |
| Two clay paths                           | 5                       | 10                    |
| Guess, two runs, count and record        | 5                       | 11                    |
| Put away and wash hands                  | 4                       | 7                     |
| Total                                    | 24                      | 48                    |

With a child of 4 the adult cuts for about 6 minutes and tapes for about 3, less than a fifth of the time.

## 📐 Geometry

Run `make model rolling-print-tube` from the repository root. The model checks that a 28 cm path holds four whole prints of the thin roller and two of the thick one, that the foot stands about 1 mm out of the roller and stays thinner than the clay, that the tape covers it, that three feet fit on the folded card, that each roller stays clear of the other path and that both rollers rest on the table. A full turn is 7.9 cm for the thin roller and 14.1 cm for the thick one. With a second foot opposite the first, the thick roller has room for four prints. A glue stick 30 mm thick leaves three whole prints, still more than the core. The model does not simulate soft clay.

## 🔬 Checked science

- After one full turn, every point of a round body is back in its place.[^1] The foot therefore points down once in each turn.
- A rolling wheel lays its outer surface along the ground over exactly the distance it travels.[^2] A thicker roller has a longer way round, so its foot returns after a longer distance. This holds for rolling without slipping. Soft clay and a slipping hand can shift a print a little.
- The wheel with a pebble follows from the same two statements and is not a separate observation.

## 📝 Changelog

- **v2.0** — Replace the string foot of *Rolling print tube* with a three-toed foot from two layers of card, held by wide tape. Add a page with four building pictures. Let the child draw, glue and hold the feet. Set the time to 25–50 minutes.
- **v1.0** — Introduce *Rolling print tube* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [OpenStax, Physics, 6.1 Angle of Rotation and Angular Velocity](https://openstax.org/books/physics/pages/6-1-angle-of-rotation-and-angular-velocity): "A revolution is one complete rotation, where every point on the circle returns to its original position." Fetched 2026-12-24.

[^2]: [OpenStax, University Physics Volume 1, 11.1 Rolling Motion](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion): "As the wheel rolls from point A to point B, its outer surface maps onto the ground by exactly the distance travelled". Fetched 2026-12-24.
