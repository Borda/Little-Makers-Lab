# 🔦 Constellations in a box

## 🧪 Family trial plan

Ask how the gap between the stars changes as the box moves away from the wall. Work at a steady indoor table against a smooth, pale wall. Mark a horizontal pair and one point above its first point, leaving 3 cm between neighbouring centres. Mark the centre of the opposite end for the torch. An adult uses a cutting board and a skewer to pierce the cardboard. Gently widen the rear hole to 5 mm. The three front holes are 3 mm in diameter.

Press matte translucent tape flat across the rear hole so it forms a small diffuse light source. Have an adult fix the lens of a light, single-LED torch flush against the tape and secure its body with more tape while it is off. Borrow a wide-beam torch if needed. Shut the lid, dim the room and have the adult switch on the torch facing the wall. Keep the light on the wall. Switch off if dazzled or if the torch slips. If no distinct spots appear, check that the tape is translucent, the torch is centred and the box shuts tightly. Dim the room further before repeating all trials under the same conditions.

Predict the horizontal gaps from 10, 20 and 30 cm. Measure each setting from the punched front to the wall. Slide the whole assembly without rotating it. Keep the source, pattern, wall, lighting and beam setting fixed. Measure from the centres of the two spots on the same level. Compare the three measurements and see if the shape is still recognisable. Challenge a friend to match the wall pattern to the holes. Slide the box back to the 10 cm mark to reset. The last challenge adds a prediction at 25 cm.

Allow about 25 minutes. The estimated additional materials cost is CZK 0–40 using a reused box and a few pieces of matte tape. A borrowed torch avoids a purchase. No purchases are recorded.

## 📐 Geometry

The [model](scripts/constellation_box.py) uses the [dimensions](dimensions.yaml) to build the closed box. The mesh checks measure the 5 mm rear opening, the three 3 mm front openings on 3 cm centres and contact between the torch lens and the diffuser. Rays from the rear centre clear the three openings. The source-to-mask distance is 20 cm. The render shows the 20 cm wall setting with illustrative spots at the calculated locations.

| Front-to-wall distance (cm) | Horizontal centre gap (cm) | Minimum clearance between spot envelopes (cm) |
| --------------------------: | -------------------------: | --------------------------------------------: |
|                          10 |                       4.50 |                                          3.80 |
|                          20 |                       6.00 |                                          4.90 |
|                          30 |                       7.50 |                                          6.00 |
|                          25 |                       6.75 |                                          5.45 |

The model projects the measured circular rims and adds an upper bound on spread due to the finite diffuser size. Visibility, brightness, tape attachment and child usability require a physical trial.

## 🔬 Checked science

- Straight rays from the centre of a small source keep spreading beyond the holes. With parallel front and wall planes, similar triangles give the enlargement factor described above. The finite size of the diffuser gives each spot a spread.[^1]
- The adult aims the torch at the wall and switches it off if it moves or dazzles anyone. Check the battery cover beforehand and stand to the side at switch-on.[^2]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Constellations in a box* and revise the trial instructions.
- **v1.1** — Clarify the projection setup and measure star spacing from the front of the box at three distances.
- **v1.0** — Replace inaccessible sources for *Constellations in a box* and update the supporting notes.
- **v1.0** — Introduce *Constellations in a box* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Physics, section 16.1 Reflection, OpenStax. <https://openstax.org/books/physics/pages/16-1-reflection>. "In all these cases, light is modeled as traveling in a straight line, called a ray." Fetched 2026-12-20.

[^2]: Light, lighting and screens, Swiss Federal Office of Public Health. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "Never aim the beam of an LED flashlight at the eyes of another person or animal." Fetched 2026-12-20.
