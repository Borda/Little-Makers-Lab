# 🚚 Truck bump

## 🔍 Trial design

A toy truck rolls down a low ramp into an empty shoe box that stands 25 cm from the ramp foot. It runs once empty and once with two bags of rice in its bed. Only the load changes. The truck is about 22 cm long, so all its wheels are on the floor before it meets the box. The child leaves a soft toy beside the place where the box stopped after the empty run. After the loaded run the box and the toy can be compared at a glance, without reading a scale. The child then repeats both runs, because a toy truck can turn a little and give one odd result. A run that misses the middle of the box does not count: set the truck straight and repeat it.

The size of the difference is an estimate, not a trial. It assumes an empty truck of 250 g, a box of 120 g, two bags of 200 g each, a sliding friction of 0.35 and rolling losses of 0.03. The box should then move about 12 cm with the empty truck, about 22 cm with one bag and about 31 cm with two. A box much lighter than the truck is knocked ahead by both runs and makes the difference smaller. A soft cushion under the board would sink under the loaded truck and change the ramp, so books hold it. The child loads the truck on the floor, because its free wheels would roll it off the ramp under the loading hand. The bags fill the bed closely and cannot slide forward at the bump.

The empty truck on a 9 cm ramp should push the box about 20 cm, still less than two bags on the 6 cm ramp. The two results are far enough apart to compare, and a heavy truck or a rough floor can change them.

A physical trial must confirm the distances, a straight run and a box that slides without turning over.

## 👧 Age and help

Ages 4–12. The child guesses with a dot, places the box, loads the truck, lets it go and compares. An adult prepares the ramp, the tape line and the two bags in advance, about 7 minutes. The four runs take about 8 minutes and one challenge about 5.

The rice stays in closed bags taped shut, because loose grains could be swallowed or slipped on. The ramp is only 6 cm high and the box is light. Hands stay out of the track.

## 🧰 Site and budget

Choose a smooth, level floor with 1 m free beyond the tape line. A carpet holds the box and hides the difference. Use a truck with freely turning wheels. The truck, board, books, box and rice come from home and the rice can be cooked afterwards. Estimated consumables CZK 0–10 for tape and bags. No purchases recorded.

## 📐 Geometry

Run `make model heavy-truck-bump` from the repository root. The model checks a 40 × 20 cm board that rests on books 6 cm high, at a slope of 9.0 degrees. It places both axles on the board, checks that the belly clears the ramp foot on the 6 cm and the 9 cm ramp, and that 6.7 cm of flat run remain before the bump. It also checks that both bags fit the bed and that the box is taller than the bumper and wider than the truck. Pushing distances are not simulated.

## 🔬 Checked science

- Without friction the speed at the foot of a ramp does not depend on the mass.[^1] Simplified: a real truck loses some speed in its axles, so the card says “speeds up both trucks nearly alike”.
- At the same speed the heavier truck has more momentum.[^2]
- It is harder to change the motion of a thing with more mass, so the box needs a longer way to stop the loaded truck.[^3] The full and the empty shopping trolley are the same case.
- Unable to verify: no allowed source was found that describes this truck and box game itself.

## 📝 Changelog

- **v1.1** — Redraw the walkthrough.
- **v1.0** — Introduce *Truck bump* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [College Physics 2e, 7.3 Gravitational Potential Energy, OpenStax](https://openstax.org/books/college-physics-2e/pages/7-3-gravitational-potential-energy): "the speed of a falling body depends only on its initial speed and height, and not on its mass or the path taken". Fetched 2026-12-24.

[^2]: [College Physics 2e, 8.1 Linear Momentum and Force, OpenStax](https://openstax.org/books/college-physics-2e/pages/8-1-linear-momentum-and-force): "Thus the greater an object’s mass or the greater its velocity, the greater its momentum." Fetched 2026-12-24.

[^3]: [College Physics 2e, 4.2 Newton’s First Law of Motion: Inertia, OpenStax](https://openstax.org/books/college-physics-2e/pages/4-2-newtons-first-law-of-motion-inertia): "It is obviously more difficult to change the motion of a large boulder than that of a basketball, for example." Fetched 2026-12-24.
