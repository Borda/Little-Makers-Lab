# 🎩 A hat for a bottle

## 🔍 Trial design

The child puts a loose paper hat on an open plastic bottle and claps the bottle between both palms, once gently and twice hard. Only the clap changes. The jump is drawn as an arrow, so the test needs no writing and no measuring.

The hat is a quarter circle with a radius of 10 cm, cut from a square of 10 × 10 cm and rolled edge to edge. The adult prepares it, tapes the tip blunt and checks that it slips off the neck. It weighs about 0.6 g in ordinary office paper. The opening of the bottle is about 5 cm², so by calculation a pressure of about 12 Pa is enough to lift the hat. A light squeeze should therefore already move it, and the difference should show in the height. These figures are design estimates, not measurements. A physical trial with a four-year-old must confirm the clap, the difference between both jumps and that the bottle springs back.

A bottle that stays dented has little air left for the next clap, so the adult chooses one that springs back by itself. The bottle stands on the floor, which leaves the most room above it. Heads stay to the side because the hat flies upwards.

The older children hold the measurement against a wall while a friend points. The second hat doubles the weight, and it is left open whether the pair jumps higher or lower. Estimated consumables CZK 0–5. Decorating takes about 4 minutes, guessing and three claps about 5 and a challenge about 5. The adult needs about 5 minutes beforehand.

## 📐 Geometry

Run `make model bottle-hat-jump` from the repository root. The model rolls the quarter circle into a cone 5 cm wide and 9.7 cm high. It checks that the cone rests on the rim of the neck, clears the ring under the thread and the shoulder, and that the tip stands above the rim. The bottle is 28 cm high and 8.4 cm wide.

## 🔬 Checked science

- Squashing a plastic bottle drives its air out, and this air can launch a paper rocket.[^1]
- A gas with less room pushes harder.[^2] Air then flows from the higher to the lower pressure, and a greater difference makes it flow faster.[^3]
- The chest breathes out in the same way. It leaves the lungs less room,[^4] and the higher pressure moves the air out.[^5]
- Unable to verify: no allowed source was found that compares a gentle and a hard clap with a paper hat. The result rests on the effects above.

## 📝 Changelog

- **v1.1** — Redraw the walkthrough.
- **v1.0** — Introduce *A hat for a bottle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [NASA, Rockets Educator Guide, Pop! Rocket Launcher](https://www.nasa.gov/wp-content/uploads/2012/07/rockets-educator-guide-20.pdf): "This will force most of the air inside the bottle through the tubes and launch the rocket." Fetched 2026-12-24.

[^2]: [OpenStax, Anatomy and Physiology 2e, 22.3](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing): "Likewise, if volume decreases, pressure increases." Fetched 2026-12-24.

[^3]: [OpenStax, College Physics 2e, 12.4](https://openstax.org/books/college-physics-2e/pages/12-4-viscosity-and-laminar-flow-poiseuilles-law): "The greater the pressure differential between two points, the greater the flow rate." Fetched 2026-12-24.

[^4]: [OpenStax, Anatomy and Physiology 2e, 22.3](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing): "In turn, the thoracic cavity and lungs decrease in volume, causing an increase in intrapulmonary pressure." Fetched 2026-12-24.

[^5]: [OpenStax, Anatomy and Physiology 2e, 22.3](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing): "The intrapulmonary pressure rises above atmospheric pressure, creating a pressure gradient that causes air to leave the lungs." Fetched 2026-12-24.
