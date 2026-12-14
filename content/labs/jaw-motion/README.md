# 🦴 Jaw in motion

How does the chin travel as the mouth opens a little and as the jaw slides forward? The [elbow joint](../elbow-joint/README.md) traces a circle around a fixed pivot. Here the child compares turning with sliding and notices the movement in front of one ear.

## 🧪 Family trial

Use a pencil and a sheet of A5 paper or a similar scrap. Sit indoors at a table. Draw one side of the head and mark the point in front of the ear. In the card table, predict a chin direction for each pose and use a dot for rest.

1. Ask an adult to observe the chin from the side. Keep the same head position, finger and light touch in front of one ear. Start with the teeth apart in a comfortable resting position.
2. Open the mouth slightly and notice any movement under the fingertip. Return to the resting position before moving the chin a little forward. Use small, unforced motions and keep the hand still. Stop at any discomfort and use the drawings to compare the poses.
3. For each pose, draw the direction of the chin and note what the fingertip felt. Record a question mark if the sensation is unclear. Compare the observed directions with the guesses. In the drawings, dashed lines show the resting jaw and the solid line shows its new position. These are qualitative observations. The skin can move over the joint and the shapes exaggerate the two motions for clarity.

The card is designed for ages 7–12 and about 15 minutes. A sheet of paper should cost under CZK 5. Reuse a pencil or budget under CZK 30 for one. The family has yet to confirm costs, timing or the readability of the printed card.

## 📐 Geometry

The [Blender model](scripts/jaw_motion.py) reads [centimetres](dimensions.yaml) and places the sketch on a 21 × 14.8 cm sheet. The measured pencil spans 15.72 cm and has 3.19 cm of clearance from the paper. Its shaft touches the table and both point faces meet their adjacent pieces.

The resting, slightly open and forward schematic outlines all fit the sheet. The model preserves each point’s distance from the relocated joint dot. The opening sketch turns 17° with a joint shift of 0.45 cm forward and 0.25 cm down. The forward sketch shifts 1.1 cm forward and 0.1 cm down, with the jaw at the resting angle. These numbers specify the illustrations. The model does not measure a person’s joint or its motion.

## 📚 Sources

- [National Institute of Dental and Craniofacial Research, Temporomandibular Disorders](https://www.nidcr.nih.gov/health-info/tmd) places a jaw joint just in front of each ear and describes locating it by touch during opening. This observation uses gentle contact at one point and switches to the diagram if the movements feel uncomfortable.
- [Chen et al., three-dimensional mandibular movement during opening and protrusion](https://pubmed.ncbi.nlm.nih.gov/32783637/) measured jaw kinematics in healthy young adults with 3D fluoroscopy. Opening combined rotation and translation, while translation dominated forward protrusion. The illustration uses two simplified end poses and does not infer a kid’s range of motion or the exact sequence of motion from those adult measurements.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Jaw in motion* with Czech and English instructions, printable illustrations and a 3D assembly model.
