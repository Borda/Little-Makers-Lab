# 🔦 Constellations in a box

## 🧪 Family trial plan

Ask how the gap between the stars changes as the box moves away from the wall. Use a box with an end at least 12 × 12 cm, so that the mark 3 cm above the centre stays 3 cm below the top edge and clear of a lid rim up to 2.5 cm deep. Work at a steady indoor table against a smooth, pale wall. The child marks the centre of the front end, a point 3 cm to the right and a point 3 cm above it. The child then chooses the place of a fourth star, higher than the centre, at least 2 cm from the other holes and 1 cm from the edge. It makes the constellation their own and leaves only one pair at the same height. The centre of the opposite end is the place for the torch. An adult holds a small board against the inside of the cardboard and pierces it with a skewer. The four front holes are 3 mm in diameter. The rear hole is gently widened to 5 mm.

The child presses matte translucent tape flat across the rear hole so it forms a small diffuse light source, then makes a sleeve for a light, single-LED torch. A toilet roll tube is cut open and a strip 6 cm wide is wound round the torch, so the sleeve fits any slim torch up to about 4 cm across. Four cuts 2 cm deep make four flaps. They fold flat against the box and each gets its own strip of tape. The torch slides in while it is off until its glass rests on the covered hole. The remaining 4 cm of the sleeve leave the switch free. Choose a torch with its switch at least 4.5 cm behind the glass and its head no more than a little wider than its body. Shut the lid, dim the room and have the adult switch on the torch facing the wall. Keep the light on the wall. Switch off if dazzled or if the torch slips, and every time before the torch comes out of its sleeve. If no distinct spots appear, check that the tape is translucent, the torch touches the tape and the box shuts tightly. Dim the room further before repeating all trials under the same conditions.

Guess the gap of the level pair before each setting at 10, 20 and 30 cm. Measure each setting from the pierced front to the wall. Slide the whole assembly without rotating it. Keep the source, pattern, wall, lighting and beam setting fixed. Measure in millimetres from centre to centre. Seen from behind the box, the pattern on the wall is a mirror image of the marks on the front. Slide the box back to 10 cm to reset. The last challenge adds a prediction at 25 cm.

Allow 25–60 minutes. A slow child aged 7 needs about 40 for the build and 20 for the three settings and tidying. The sleeve stays on the box, so the torch goes back to its place and the projector is ready again at once. The estimated additional materials cost is CZK 0–40 using a reused box and a few pieces of matte tape. A borrowed torch avoids a purchase. No purchases are recorded.

## 📐 Geometry

The [model](scripts/constellation_box.py) uses the [dimensions](dimensions.yaml) to build the closed box. The mesh checks measure the 5 mm rear opening, the four 3 mm front openings and contact between the torch lens and the diffuser. They also confirm 1 mm of play round the torch head, a switch outside the sleeve, 5 cm of torch left for the hand and flaps that fit on the end of the box below the lid rim. The rear hole stays covered by the lens even when the torch lies on the bottom of its sleeve, and the light still starts from the same 5 mm hole. Three front openings sit on 3 cm centres and the fourth shows one possible place for the child's own star. Rays from the rear centre clear all four. The source-to-mask distance is 20 cm. The opening shows the box 15 cm from the wall, which is not a setting in the table, with illustrative spots at the calculated locations.

| Front-to-wall distance (cm) | Horizontal centre gap (cm) | Minimum clearance between spot envelopes (cm) |
| --------------------------: | -------------------------: | --------------------------------------------: |
|                          10 |                       4.50 |                                          3.34 |
|                          20 |                       6.00 |                                          4.29 |
|                          30 |                       7.50 |                                          5.23 |
|                          25 |                       6.75 |                                          4.76 |
|                          15 |                       5.25 |                                          3.81 |

The model projects the measured circular rims and adds an upper bound on spread due to the finite diffuser size. A longer or shorter box changes the gaps. Visibility, brightness, tape attachment and child usability require a physical trial.

## 🔬 Checked science

- Straight rays from the centre of a small source keep spreading beyond the holes. With parallel front and wall planes, similar triangles give the gaps in the table above. The finite size of the diffuser gives each spot a spread.[^1]
- The adult aims the torch at the wall and switches it off if it moves or dazzles anyone. Check the battery cover beforehand and stand to the side at switch-on.[^2]

## 📝 Changelog

- **v4.0** — Give *Constellations in a box* a card sleeve for the torch. Wind it from a toilet roll tube, tape its four flaps round the covered hole and slide the torch in and out. Tell the reader to switch off before pulling the torch out. Set the time to 25–60 minutes and add two guide steps.
- **v3.0** — Add a simpler start and a link to *Night sky wheel*. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Constellations in a box* and revise the trial instructions.
- **v1.1** — Clarify the projection setup and measure star spacing from the front of the box at three distances.
- **v1.0** — Replace inaccessible sources for *Constellations in a box* and update the supporting notes.
- **v1.0** — Introduce *Constellations in a box* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Physics, section 16.1 Reflection, OpenStax. <https://openstax.org/books/physics/pages/16-1-reflection>. "In all these cases, light is modeled as traveling in a straight line, called a ray." Fetched 2026-12-20.

[^2]: Light, lighting and screens, Swiss Federal Office of Public Health. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "Never aim the beam of an LED flashlight at the eyes of another person or animal." Fetched 2026-12-20.
