# 📦 Box on rollers

## 🔍 Trial design

The child prods a loaded shoebox with one finger, first on the floor and then on a row of cardboard tubes. The prod stays the same, so the length of the ride shows how much the box is held back. The child draws a short or a long arrow for each guess and each result. No reading or measuring is needed.

The load makes the difference large. An adult adds about 3 kg of books until a gentle prod hardly moves the box on the floor. Too light a box also slides on a smooth floor. Too heavy a box flattens the tubes, and a flat tube does not roll. Tubes from kitchen paper are longer than the box is wide. Toilet roll tubes are too short. With flattened tubes, take a book out or use the stronger tubes from foil or baking paper.

A tube moves only half as far as the box, so the tubes close up during the ride. A gap as wide as a child's fist keeps them apart. The box leaves its rear tubes behind, which is why they are carried to the front on a longer trip.

The loaded box weighs about 3.5 kg. The child and an adult lift it together from below, each at one short end. The ends reach about 3 cm past the outer tubes, which are 4.5 cm high, so there is room for the fingers. Everything comes from home, so the estimated cost is CZK 0. The two rides take about 8 minutes with loading and one challenge about 5.

A physical trial must confirm the strength of the tubes, a load that suits the floor and the length of both rides.

## ⚠️ Risks

- Tubes roll away underfoot. Nobody stands or sits on the box or the tubes, and the tubes are tidied away afterwards.
- Use a clear, level floor away from stairs. Keep fingers and toes from under the box. Stop the box before moving a free tube.

## 📐 Geometry

Run `make model box-on-rollers` from the repository root. The model rests a 32 × 20 × 12 cm box on the first three of six tubes, each 4.5 cm thick and 22 cm long. It rolls the box forwards for fist gaps of 5 and 6 cm and checks that the tubes never touch. In the last challenge the box tips off three tubes before 30 cm and passes 30 cm on four. In the measured challenge the third tube is still under the box after 30 cm and has moved 15 cm. The run assumes rolling without slipping and gives no speed or force.

## 🔬 Checked science

- A crate on a few balls needs far less force than the same crate pushed over a floor.[^1] The lab uses tubes in place of balls.
- A heavy cylinder also needs far less force to roll than to slide.[^2]
- A box dragged over a floor is held back by friction. The touching surfaces are rough, which is part of the cause.[^3]
- A wheel and axle is used to reduce friction.[^4] The card names suitcase wheels as a familiar case.
- A tube that rolls without slipping moves half as far as the box on top of it. This follows from the geometry in the model. Unable to verify in a source that names rollers under a box.

## 📝 Changelog

- **v1.1** — Clarify step 1. Redraw the opening picture and the walkthrough.
- **v1.0** — Introduce *Box on rollers* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [Jönköping University, Bearings](https://mechanics.ju.se/MachineElements/bearings.html): "A crate pushed over a floor needs a large force, the same crate on a few balls a small one". Fetched 2026-12-24.

[^2]: [University of Iowa, Rolling and Sliding Friction](https://instructional-resources.physics.uiowa.edu/node/8846): "2 1/2 - 3 Newtons of force is needed to roll the heavy cylinder" and "upwards to 50 Newtons is needed to slide the cylinder". Fetched 2026-12-24.

[^3]: [OpenStax, College Physics 2e, Friction](https://openstax.org/books/college-physics-2e/pages/5-1-friction): "Close-up inspection of these surfaces shows them to be rough.". Fetched 2026-12-24.

[^4]: [TeachEngineering, simple machines lesson](https://www.teachengineering.org/lessons/view/cub_simple_lesson01): "Wheel and axle : Used to reduce friction." Fetched 2026-12-24.
