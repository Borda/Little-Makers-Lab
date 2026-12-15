# 🖐️ Finger with a string tendon

Which joint starts to bend when the string reaches one or both hinges? The same three-piece finger lets a child change where the string ends. The separate mechanical hand activity asks how a thumb helps with grasping.

## 🧪 Family trial

Work at a dry, clear indoor table. Cut three 4 × 3 cm pieces from clean, thin box cardboard and two 2 cm lengths from a standard straw. The adult cuts the pieces. Lay out the cardboard with 5 mm gaps and bridge both gaps with tape on the back. Tape the straws along the middles of pieces A and B on the opposite face. Start with the finger straight, guides up.

- **A.** Pass the string through the base guide and tape its tip to the base just beyond the guide. The string crosses zero hinges, so this is the control.
- **B.** Pass the string through both guides and tape its tip to the middle piece beyond its guide. The string crosses one hinge.
- **C.** Keep the string in both guides and tape its tip to the last piece near its far edge. The string crosses both hinges.

Use the same finger and string throughout. Put the finger flat, hold A against the table off to one side of the guide, pinch the free end and pull gently back in line with A. Check each trace as the string becomes taut. Record hinge 1, hinge 2, both if they appear to move together, or neither when the string is taut and stays still. Release if the string jams or the tape starts peeling. Keep the cord unlooped and replace the anchor tape between trials. Repeat the final route with more slack to compare the start of motion.

Estimated consumables cost is CZK 0–50 using a packaging offcut, one straw, 25 cm of thin string and several pieces of tape. Use household scissors, a ruler and a pencil. The estimate reflects the small quantities used and no purchases were recorded.

## 📐 Geometry evidence

The [model](scripts/tendon_finger.py) reads centimetres from [dimensions.yaml](dimensions.yaml). Blender measured all three 4 × 3 cm pieces and 2 cm guides in each trial pose. The straight joint openings were 0.500 cm. At the illustrative C pose, the two inner clearances were 0.447 cm and 0.422 cm. The 0.12 cm string fits the 0.57 cm guide bore with 0.225 cm radial clearance. The modeled cord crossed zero, one and two joints and left 22.36 cm, 18.06 cm and 13.91 cm free, respectively, out of 25 cm. The opening shows route C.

The posed geometry establishes fit. A hands-on trial is needed to evaluate which hinge moves first, tape stiffness, rubbing, and how easily a child can repeat the observations. The model uses one cord and two tape hinges to illustrate the pull. A real finger has two flexor tendons guided by tissue tunnels and joints supported by other tissues.

## 🔎 Sources

- [The University of Illinois robotic gripper](https://wyse.grainger.illinois.edu/partnerships-resources/stem-activity-library/bioengineering/robot-gripper) uses cardstock, tape, straws and string. This activity uses one finger and compares the positions of its tip.
- The British Society for Surgery of the Hand describes how finger tendons connect muscle to bone, pass through tunnels and bend the fingers. [Flexor tendons](https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury)

## 🔬 Checked science

- Finger tendons are strong cords that connect the muscles of the forearm to the bones of the fingers.[^1] The card's 'forearm muscles pull tendons' wording is supported.
- Tendons bend the fingers the way a cable pulls a bicycle brake lever, which is the idea behind the string.[^2] One string and two tape hinges simplify the real finger, which has two flexor tendons per finger and tunnels of tissue.
- The muscles that bend the fingers into a fist sit in the forearm.[^3] The sentence names the forearm compartment; it does not say the muscle sits only there, because small muscles in the hand also act.

## 📝 Changelog

- **v1.1** — Replace inaccessible sources for *Finger with a string tendon* and update the supporting notes.
- **v1.1** — Add checked-science sources, name the joints in the steps and raise difficulty to medium.
- **v1.0** — Introduce *Finger with a string tendon* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Flexor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury>. "The flexor tendons are strong smooth cords that connect the muscles of the forearm to the bones in the fingers and thumb." Fetched 2026-12-15.

[^2]: Flexor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury>. "they bend your fingers in the manner of a bicycle brake cable" Fetched 2026-12-15.

[^3]: 11.5 Muscles of the Pectoral Girdle and Upper Limbs, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs>. "The deep anterior compartment produces flexion and bends fingers to make a fist." Fetched 2026-12-15.
