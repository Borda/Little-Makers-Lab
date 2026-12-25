# 🦴 Jaw in motion

Which way does the chin go as the mouth opens a little, and what happens in front of the ear? The [elbow joint](../elbow-joint/README.md) traces a circle around a fixed pivot. Here the child compares turning with sliding at the end of the lower jaw.

## 🧪 Family trial

Use a pencil and a sheet of A5 paper or a similar scrap. Sit indoors at a table. Draw one side of a head with one dot in front of the ear and one on the resting chin. In the card table, guess with an arrow for a direction, a ring for turning on the spot or a dot for no movement.

1. Sit with the teeth apart. Rest the fingertips of one hand lightly in front of one ear. Touch the chin with the forefinger of the other hand and let it ride along.
2. Open the mouth about a finger’s width, twice. Follow the chin first and the place by the ear second. Draw both results at the dots and in the table with the same signs.
3. Put the fingers back. Slide the chin a little forward and return. Record what happened by the ear, or a question mark if the sensation is unclear.

Use small, unforced movements and stop at any discomfort. The child can then watch an adult’s chin from the side instead. An adult otherwise only checks the direction from the side. These are qualitative observations. The skin can move over the joint. The explanation picture enlarges the end of the jaw and exaggerates both motions. It also leaves out the small slide during opening.

The card is designed for ages 7–12 and about 15 minutes: 7 for the sketch and guesses, 5 for the movements and 3 for the results. A sheet of paper should cost under CZK 5. Reuse a pencil or budget under CZK 30 for one. The family has yet to confirm costs, timing or the readability of the printed card.

## 📐 Geometry

The [Blender model](scripts/jaw_motion.py) reads [centimetres](dimensions.yaml) and places the sketch on a 21 × 14.8 cm sheet. The measured pencil spans 15.72 cm and has 3.19 cm of clearance from the paper. Its shaft touches the table and both point faces meet their adjacent pieces.

The resting, slightly open and forward outlines all fit the sheet. The model preserves each point’s distance from the relocated joint dot. The open jaw turns 15° with a joint shift of 0.3 cm forward and 0.2 cm down. The forward jaw shifts 0.75 cm forward and 0.05 cm down at the resting angle. These numbers specify the illustrations. The model does not measure a person’s joint or its motion.

## 📚 Sources

- [National Institute of Dental and Craniofacial Research, Temporomandibular Disorders](https://www.nidcr.nih.gov/health-info/tmd) places a jaw joint just in front of each ear and describes locating it by touch during opening. This observation uses gentle contact in front of one ear.
- [Chen et al., three-dimensional mandibular movement during opening and protrusion](https://scholars.lib.ntu.edu.tw/entities/publication/4c78732c-0325-4ad4-a780-7847b82fa431) measured jaw kinematics in healthy young adults with 3D fluoroscopy. Opening combined rotation and translation, while translation dominated forward protrusion. The illustrations use two simplified end poses and do not infer a child’s range of motion or the exact sequence of motion from those adult measurements.

## 🔬 Checked science

- The jaw joint lies in front of each ear, and you can feel it by placing fingers there and opening your mouth.[^1]
- Opening the mouth is mostly a turning (rotation) of the lower jaw.[^2] Measured in healthy young individuals, not in children. The card says that the jaw mostly turns. The curved path of the chin follows from turning around a place behind and above it.
- Moving the chin forward is mostly a sliding (translation) of the jaw joint.[^3] Same study and group as above.

## 📝 Changelog

- **v3.1** — Clarify step 1 and building steps 3 and 4. Correct the English wording of the challenges.

- **v3.0** — Add a simpler start and a link to *Food in the oesophagus*. Redraw the illustrations in the shared style. Revise the question, steps, adult guidance and explanation. Update the model dimensions.

- **v2.0** — Add family play and discovery tasks to *Jaw in motion* and revise the trial instructions.

- **v1.1** — Link to the university abstract for jaw motion measurements.

- **v1.1** — Add checked-science sources and say the jaw mostly turns and slides a little as it opens.

- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.

- **v1.0** — Introduce *Jaw in motion* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Temporomandibular Disorders, National Institute of Dental and Craniofacial Research. <https://www.nidcr.nih.gov/health-info/tmd>. "You can feel them by placing your fingers in front of your ears and opening your mouth." Fetched 2026-12-15.

[^2]: In vivo three-dimensional mandibular kinematics and functional point trajectories during temporomandibular activities using 3d fluoroscopy, Dentomaxillofacial Radiology, abstract via National Taiwan University. <https://scholars.lib.ntu.edu.tw/entities/publication/4c78732c-0325-4ad4-a780-7847b82fa431>. "The mandibular rotation was found to account for 91% of the maximal mouth-opening-capacity" Fetched 2026-12-15.

[^3]: In vivo three-dimensional mandibular kinematics and functional point trajectories during temporomandibular activities using 3d fluoroscopy, Dentomaxillofacial Radiology, abstract via National Taiwan University. <https://scholars.lib.ntu.edu.tw/entities/publication/4c78732c-0325-4ad4-a780-7847b82fa431>. "while the condylar translation contributed to 99% of the anterior protrusion distance" Fetched 2026-12-15.
