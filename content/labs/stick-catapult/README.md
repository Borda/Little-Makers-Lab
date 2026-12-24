# 🟧 Stick catapult

A bent craft stick throws one soft pom-pom along a clear 3 m lane on the floor. The child ties two sticks at one end, slides a bundle of four sticks crosswise between them and compares two places for the bundle. Ruler seesaw compares stationary balance. Here the child compares how far the same catapult throws when its support moves.

A child of 7 or older builds, tapes, throws and measures alone. An adult only checks the sticks and the lane before the first throw.

## 🦺 Rules for the throw

- Load one soft pom-pom 2 cm across and nothing else.
- Everyone near the catapult wears goggles. The pom-pom leaves steeply upwards, so the child kneels beside the catapult and keeps their head aside.
- Keep a clear lane 3 m long on a smooth floor. Never aim at people or animals.
- An adult checks the sticks and the lane before the first throw. Stop when a stick cracks or somebody enters the lane.
- Keep the rubber bands, the bottle cap and the pom-pom away from small children.

## 📐 Geometry

Each stick measures 15 × 1.8 × 0.16 cm. Four of them make a bundle 0.64 cm thick. A rubber band ties the pair 1.5 cm from the end that points into the lane. The front edge of the bundle lies under a pen mark 4 cm (A) or 8 cm (B) from that end. The bottle cap is 3 cm wide and leaves 2 cm of the stick free for a finger.

| Mark | Tilt at rest (°) | Gap at the free end (cm) | Press (N) | Bending strain (%) | Stored energy (mJ) |
| ---- | ---------------- | ------------------------ | --------- | ------------------ | ------------------ |
| A    | 14.4             | 3.5                      | 3.9       | 0.39               | 39                 |
| B    | 5.6              | 1.3                      | 6.3       | 0.36               | 33                 |

`make model` checks the tilt, the room for the bundle, the cap and the finger, and the pom-pom in the cap. The last three columns are a beam estimate for birch with a bending modulus of 12 GPa, not a measurement. The energies are similar, so the model attributes the difference mainly to the tilt: the free end moves at a right angle to the stick, which points further forward at A and almost straight up at B. The model does not predict the distance. The hold of the tape, the strength of real sticks, the length of the flight and the spread between throws need a trial.

## 🔬 Checked science

- Bending a stick stores the work of the finger, and the stick gives it back when it straightens.[^1]
- A point on a turning stick moves along its circle, at a right angle to the line from the point it turns about. This is the geometric reason for the tilt on the card. It treats the stick as straight and ignores how the finger leaves it.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Ruler on the table edge*. Set the suggested age to 7–12 instead of 9–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Where will the pom-pom land?* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Stick catapult* and revise the trial instructions.
- **v1.0** — Introduce *Stick catapult* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: College Physics 2e, §16.1 Hooke’s Law: Stress and Strain Revisited, OpenStax. <https://openstax.org/books/college-physics-2e/pages/16-1-hookes-law-stress-and-strain-revisited>. “In order to produce a deformation, work must be done.” Fetched 2026-12-23.
