# 🖐️ Finger with a string tendon

Which joint starts to bend when the string reaches one or both hinges? The same giant finger lets a child change where the string ends. It is a single finger with two joints. *Finger-pull hand* moves three fingers of a hand one at a time, and the mechanical hand asks how a thumb helps with grasping.

## 🧪 Family trial

Work at a dry, clear indoor table. The build is one giant finger with a round handle, made from doubled cereal-box card. The child cuts a 19 × 14 cm rectangle, folds it lengthwise with the print inside, glues it to 19 × 7 cm and presses it under a book for 5 minutes. On it the child draws a finger 12 cm long and 3 cm wide with a 7 × 7 cm handle behind it, cuts it out, rounds the corners and cuts the finger across every 4 cm. That gives three pieces. Piece A carries the handle and 4 cm of finger, B is the middle and C the tip. The child lines them up along a ruler with 5 mm gaps, tapes over both gaps, turns the finger tape side down, letters the pieces and draws a fingerprint on C. On the lower half of the handle the child draws three curled fingers and a thumb across them, so the model looks like the palm side of a pointing hand. The middle of the handle stays free for the string. The adult cuts two 2 cm lengths from a straw. One goes along the middle of the finger part of A and one along the middle of B. The child cuts 30 cm of string.

- **A.** Pass the string through the straw on A and tape its tip to A just beyond the straw. The string crosses no joint, so this is the control.
- **B.** Pass the string through both straws and tape its tip to B just beyond the second straw. The string crosses joint 1.
- **C.** Keep the string in both straws and tape its tip to C beside the arcs of the fingerprint. The string crosses both joints.

Use the same finger and string throughout. Write a guess before each pull. Put the finger flat, hold the handle against the table beside the string, pinch the free end and pull slowly in line with the finger, close to the table. Record joint 1, joint 2, both if they appear to move together, or neither when the string is taut and nothing bends. Let go if the string jams or the tape starts peeling. Straighten the finger between pulls and use new tape for each new string end. Never wind the string around a finger or hand.

The simpler start leaves out the handle and the glue. Three single cards, 4 × 3 cm, give the same joints and the same test.

Two boxes show faults that stop the test: pieces that touch have no room to bend, and a loose string end pulls nothing.

Estimated consumables cost is CZK 0–50 using a packaging offcut, one straw, 30 cm of thin string, glue and several pieces of tape. Use household scissors, a ruler, a pencil and a book. No purchases were recorded.

## 📐 Geometry evidence

The [model](scripts/tendon_finger.py) reads centimetres from [dimensions.yaml](dimensions.yaml). Its outline comes from [finger_outline.py](scripts/finger_outline.py), which also gives the drawings their shape and the hand on the handle. The model stops if that drawing comes closer than 0.24 cm to the middle line, where the string lies. Blender measured all three pieces, both card layers and both 2 cm straws in each trial pose. The finished finger is 20 cm long with its gaps and 7 cm wide at the handle. The straight joint openings were 0.500 cm. At the illustrative bent C pose, the two inner clearances were 0.451 cm and 0.427 cm. They are smaller than before because the doubled card is 0.12 cm thick. The 0.12 cm string fits the 0.57 cm straw bore with 0.225 cm radial clearance. The modelled string crossed zero, one and two joints and left 19.35 cm, 15.04 cm and 12.05 cm beyond the handle, respectively, out of 30 cm. The opening shows the straight finger with the string end on C and the string slack, so it does not show a result.

The posed geometry establishes fit. The earlier single-card finger and this doubled one with a handle are both untried. A hands-on trial is needed to evaluate which joint moves first, tape stiffness, rubbing, whether the card tears when the string end is peeled off, and how easily a child can repeat the observations. The model uses one string and two tape hinges to illustrate the pull. A real finger has two flexor tendons that run inside tunnels.

## 🍝 Pasta finger

An optional printable page, *Prst z těstovin* (*Pasta finger*), builds a longer finger with four bones, A to D, and three joints. The bones are whole tube pasta with straight ends, such as rigatoni. It has no cut parts. Five numbered pictures and the 5 × 5 cm calibration square fill the page.

- Picture 1 threads four tubes on 40 cm of string.
- Picture 2 tapes over the 5 mm gaps with 3 cm strips.
- Picture 3 shows the finger turned over, with the string end folded back over D and taped on top.
- Picture 4 holds A, pulls the string and numbers the three joints.
- Picture 5 compares a second finger with 10 mm gaps from the same start line. The page names no winner.

The older challenge on the card points to this page. The page repeats the toddler warning, because the printable sheet is also exported on its own.

The [model](scripts/tendon_finger.py) builds both variants straight, measures every bone and gap, and hides them from the opening render. It then closes each joint until the upper rims of neighbouring bones meet, with the hinge on the taped underside halfway across the gap.

| Check                                           | 5 mm gaps | 10 mm gaps |
| ----------------------------------------------- | --------- | ---------- |
| Finger length (cm)                              | 19.50     | 21.00      |
| Radial clearance of the string in the bore (cm) | 0.490     | 0.490      |
| Tape on each bone beside a gap (cm)             | 1.25      | 1.00       |
| String left free of 40 cm (cm)                  | 18.24     | 16.74      |
| Joint angle when the rims meet (degrees)        | 20.2      | 39.3       |
| Sum of the three joints (degrees)               | 60.7      | 117.9      |
| String pulled in at that point (cm)             | 0.76      | 1.59       |
| Closest gap between non-neighbouring bones (cm) | 3.58      | 3.99       |

The model assumes rigatoni 4.5 cm long and 1.4 cm across with a 0.15 cm wall. These are design assumptions, not measurements. The closing angle comes from geometry with a point hinge, while a real tape hinge bends along its whole gap. The model does not predict which joint bends first. Two fingers need eight tubes and 80 cm of string, estimated under CZK 50. Physical, picture-sequence and child trials of the page are pending.

## 🔎 Sources

- [Robo Hand, South Dakota State University Extension](https://extension.sdstate.edu/sites/default/files/2021-09/S-0016-10.pdf#page=1) uses a paper hand, tape or glue, straws and string.[^4] This activity uses one finger and compares the positions of the string end.
- The British Society for Surgery of the Hand describes how finger tendons connect muscle to bone, pass through tunnels and bend the fingers.[^1]

## 🔬 Checked science

- Finger tendons are strong cords that connect the muscles of the forearm to the bones of the fingers.[^1] The card's wording that forearm muscles pull tendons is supported.
- Tendons bend the fingers the way a cable works a bicycle brake, which is the idea behind the string.[^2]
- One string and two tape hinges simplify the real finger, which has two flexor tendons[^5] and tunnels.[^6]
- The muscles that bend the fingers into a fist sit in the forearm.[^3] The sentence names the forearm compartment; it does not say the muscle sits only there, because small muscles in the hand also act.

## 📝 Changelog

- **v5.0** — Rebuild *Finger with a string tendon* as one giant pointing finger of doubled card with a round handle and rounded tip. Draw a fingerprint on the tip and a curled hand on the handle. Keep the hinges, straws and three string ends. Lengthen the string to 30 cm, extend the picture guide to 8 steps and move the single-card version to the simpler start. Update the model, drawings and time. Set the time to 35–70 minutes.
- **v4.0** — Add a simpler start and a link to *Pasta finger joints*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Finger with a string tendon* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Pasta finger*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.1** — Replace inaccessible sources for *Finger with a string tendon* and update the supporting notes.
- **v1.1** — Add checked-science sources, name the joints in the steps and raise difficulty to medium.
- **v1.0** — Introduce *Finger with a string tendon* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^4]: Robo Hand, South Dakota State University Extension. <https://extension.sdstate.edu/sites/default/files/2021-09/S-0016-10.pdf>. "Thread each of the strings through the straws, taping it on the back of each finger" Fetched 2026-12-24.

[^1]: Flexor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury>. "The flexor tendons are strong smooth cords that connect the muscles of the forearm to the bones in the fingers and thumb." Fetched 2026-12-15.

[^2]: Flexor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury>. "they bend your fingers in the manner of a bicycle brake cable" Fetched 2026-12-15.

[^5]: Flexor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury>. "There are two to each finger and one for the thumb" Fetched 2026-12-24.

[^6]: Flexor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury>. "The tendons run inside tunnels at the wrist and in the fingers" Fetched 2026-12-24.

[^3]: 11.5 Muscles of the Pectoral Girdle and Upper Limbs, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs>. "The deep anterior compartment produces flexion and bends fingers to make a fist." Fetched 2026-12-15.
