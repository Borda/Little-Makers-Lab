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

- The Kansas Children’s Discovery Center illustrates the use of tape, cardboard, straws and string in a simple moving hand. This activity adapts the method to one finger and puts the comparison on the endpoint. [Robotic Hand: Discovery at Home](https://kansasdiscovery.org/robotic-hand-discovery-at-home/)
- The British Society for Surgery of the Hand describes how finger tendons connect muscle to bone, pass through tunnels and bend the fingers. [Flexor tendons](https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury)

## 📝 Changelog

- **v1.0** — Introduce *Finger with a string tendon* with Czech and English instructions, printable illustrations and a 3D assembly model.
