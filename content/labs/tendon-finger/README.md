# 🖐️ Finger with a string tendon

Which joint starts to bend when the string reaches one or both hinges? The same three-piece finger lets a child change where the string ends. The separate mechanical hand activity asks how a thumb helps with grasping.

## 🧪 Family trial

Work at a dry, clear indoor table. Cut three 4 × 3 cm pieces from clean, thin box cardboard and two 2 cm lengths from a standard straw. The adult cuts the pieces. Lay out the cardboard with 5 mm gaps and bridge both gaps with tape on the back. Tape the straws along the middles of pieces A and B on the opposite face. Start with the finger straight, guides up.

- **A.** Pass the string through the base guide and tape its tip to the base just beyond the guide. The string crosses zero hinges, so this is the control.
- **B.** Pass the string through both guides and tape its tip to the middle piece beyond its guide. The string crosses one hinge.
- **C.** Keep the string in both guides and tape its tip to the last piece near its far edge. The string crosses both hinges.

Use the same finger and string throughout. Put the finger flat, hold A against the table off to one side of the guide, pinch the free end and pull gently back in line with A. Check each trace as the string becomes taut. Record hinge 1, hinge 2, both if they appear to move together, or neither when the string is taut and stays still. Release if the string jams or the tape starts peeling. Keep the cord unlooped and replace the anchor tape between trials. The third challenge now leads to the [pasta finger](#-pasta-finger).

Estimated consumables cost is CZK 0–50 using a packaging offcut, one straw, 25 cm of thin string and several pieces of tape. Use household scissors, a ruler and a pencil. The estimate reflects the small quantities used and no purchases were recorded.

## 📐 Geometry evidence

The [model](scripts/tendon_finger.py) reads centimetres from [dimensions.yaml](dimensions.yaml). Blender measured all three 4 × 3 cm pieces and 2 cm guides in each trial pose. The straight joint openings were 0.500 cm. At the illustrative C pose, the two inner clearances were 0.447 cm and 0.422 cm. The 0.12 cm string fits the 0.57 cm guide bore with 0.225 cm radial clearance. The modeled cord crossed zero, one and two joints and left 22.36 cm, 18.06 cm and 13.91 cm free, respectively, out of 25 cm. The opening shows route C.

The posed geometry establishes fit. A hands-on trial is needed to evaluate which hinge moves first, tape stiffness, rubbing, and how easily a child can repeat the observations. The model uses one cord and two tape hinges to illustrate the pull. A real finger has two flexor tendons guided by tissue tunnels and joints supported by other tissues.

## 🍝 Pasta finger

An optional printable page, *Prst z těstovin* (*Pasta finger*), builds a longer finger with four bones, A to D, and three joints. The bones are whole tube pasta with straight ends, such as rigatoni. Hollow cotton-bud sticks also work: an adult cuts off the cotton and halves two sticks, and a thin thread replaces the string. The child threads the bones on 40 cm of string like beads and lays them along a ruler 5 mm apart. Tape goes across each gap, as with the cards. The child turns the finger over so the tape lies underneath, then bends the string end over D and tapes it on top. The tendon runs through the bores, above the tape hinges, so a pull bends the joints upward. The child holds A on the table, pulls slowly and records which joint bends first. A second finger with 10 mm gaps changes only the gap width. The page asks how that changes the curl and names no winner. It holds six numbered pictures and the 5 × 5 cm calibration square, and has no cut parts.

- Pictures 1–3 show the whole pasta option, adult cuts on the cotton buds, the cord through all four bores and three 30 × 12 mm tape strips bridging the gaps.
- Picture 4 shows the hinges underneath. Fold the free tip back over D’s rim and secure it on top with a 19 × 12 mm strip. Leave the other end free at A.
- Pictures 5–6 show a possible curl and a common start line at A. Let the cord go slack before straightening. Keep the same tube type, starting position and slow pull for both gap widths.

The third challenge on the card points to the page, and the slack challenge it replaced is gone. The adult box keeps both original sentences, then asks the adult to cut the cotton buds and warns that pasta and sticks are small parts, not for toddlers. The page text repeats the warning, because the printable template is also exported on its own.

The [model](scripts/tendon_finger.py) builds all four variants straight, measures every bone and gap, and hides them from the opening render. It then closes each joint until the palm-side rims of neighbouring bones meet, with the hinge on the taped underside halfway across the gap.

| Check                                           | Pasta, 5 mm | Pasta, 10 mm | Cotton bud, 5 mm | Cotton bud, 10 mm |
| ----------------------------------------------- | ----------- | ------------ | ---------------- | ----------------- |
| Finger length (cm)                              | 19.50       | 21.00        | 11.50            | 13.00             |
| Radial clearance of the cord in the bore (cm)   | 0.490       | 0.490        | 0.040            | 0.040             |
| Tape on each bone beside a gap (cm)             | 1.25        | 1.00         | 1.25             | 1.00              |
| Tendon left free of 40 cm (cm)                  | 18.24       | 16.74        | 26.84            | 25.34             |
| Joint angle when the rims meet (degrees)        | 20.2        | 39.3         | 87.8             | 125.1             |
| Sum of the three joints (degrees)               | 60.7        | 117.9        | 263.3            | 375.2             |
| Tendon pulled in at that point (cm)             | 0.76        | 1.59         | 0.96             | 2.31              |
| Closest gap between non-neighbouring bones (cm) | 3.58        | 3.99         | 0.22             | overlap, -0.26    |

The model assumes rigatoni 4.5 cm long and 1.4 cm across with a 0.15 cm wall. It assumes cotton-bud pieces 2.5 cm long and 0.26 cm across with a 0.06 cm wall, and a 0.06 cm thread. These are design assumptions, not measurements. The bore of local cotton-bud sticks is unchecked, so the page asks for hollow ones, and the thread must slide through before building. The 3 cm tape pieces cover the whole underside of each middle cotton-bud bone at 5 mm gaps. In a closed cotton-bud finger with 10 mm gaps, the bones would meet each other and the table before every joint closes. The closing angle comes from geometry with a point hinge. A real tape hinge bends along its whole gap. The model does not predict which joint bends first or whether a pull overcomes the tape. Tape stiffness, rubbing at the bore rims and the small lever of a 0.13 cm cotton-bud radius need a hands-on trial. The pasta tubes stay whole, and only the cotton buds are cut. Estimated extra consumables stay under CZK 50: a few tubes from a pack of pasta or two cotton buds, plus thread. No purchase or current price was recorded. Print, physical, picture-sequence and child trials of the page are pending.

## 🔎 Sources

- [Robo Hand, South Dakota State University Extension](https://extension.sdstate.edu/sites/default/files/2021-09/S-0016-10.pdf#page=1) uses a paper hand, tape or glue, straws and string. This activity uses one finger and compares the positions of its tip.
- The British Society for Surgery of the Hand describes how finger tendons connect muscle to bone, pass through tunnels and bend the fingers. [Flexor tendons](https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury)

## 🔬 Checked science

- Finger tendons are strong cords that connect the muscles of the forearm to the bones of the fingers.[^1] The card's 'forearm muscles pull tendons' wording is supported.
- Tendons bend the fingers the way a cable pulls a bicycle brake lever, which is the idea behind the string.[^2] One string and two tape hinges simplify the real finger, which has two flexor tendons per finger and tunnels of tissue.
- The muscles that bend the fingers into a fist sit in the forearm.[^3] The sentence names the forearm compartment; it does not say the muscle sits only there, because small muscles in the hand also act.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Finger with a string tendon* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Pasta finger*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.1** — Replace inaccessible sources for *Finger with a string tendon* and update the supporting notes.
- **v1.1** — Add checked-science sources, name the joints in the steps and raise difficulty to medium.
- **v1.0** — Introduce *Finger with a string tendon* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Flexor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury>. "The flexor tendons are strong smooth cords that connect the muscles of the forearm to the bones in the fingers and thumb." Fetched 2026-12-15.

[^2]: Flexor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury>. "they bend your fingers in the manner of a bicycle brake cable" Fetched 2026-12-15.

[^3]: 11.5 Muscles of the Pectoral Girdle and Upper Limbs, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs>. "The deep anterior compartment produces flexion and bends fingers to make a fist." Fetched 2026-12-15.
