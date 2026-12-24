# 💪 Elbow joint

What path does a wrist follow as the forearm turns? The [triangle frame](../triangle-brace/README.md) tests how a brace limits movement at several corners. Here a single fixed pivot lets the child trace the path of one point and check its distance from the pivot.

## 🧪 Family trial

Work indoors at a clear table. The child cuts a clean 12 × 8 cm card into two 12 × 4 cm strips, labels the upper arm A and the forearm B, and marks one dot on A and two on B. Each dot lies 2 cm from the short edge and 2 cm from either side. Folding an A4 sheet in half both ways gives its middle without a long ruler.

1. An adult uses a pencil over a lump of modelling clay to make the three card holes and one separate hole in the paper. Keep fingers clear. The wrist hole at the end of B must admit the pencil tip.
2. The child stacks the sheet, A and B and pushes the blunt 15 mm split pin down through them. The adult spreads its legs under the paper, covers both with 4 cm of tape and checks that B turns without tearing. Stop if the fastening loosens or a sharp edge appears. Keep the pin and model away from toddlers.
3. Set B straight in line with A. The child draws a guess of the wrist's path on the sheet, holds A and the sheet with one hand and sweeps B upwards with the pencil in the wrist hole.
4. Set B straight, slanting and up. For each pose write a guess, then measure from the centre of the pin head to the centre of the wrist hole in centimetres. Compare the differences in millimetres with the width of the marks.
5. For the challenge for ages 10–12 build the [toilet-roll arm](#-toilet-roll-arm) and guess where the wrist stops.

The first challenge compares the shortest and longest length. The pictures beside the explanation show the three poses only, so they do not give away the line. A pin that jams the paper and a sheet that turns with B each have a fault box.

Allow about 25 minutes for ages 7–12 with an adult, without the toilet-roll arm. Estimate under CZK 50 for the sheet, one fastener and tape with reclaimed card. Assume a shared pencil, ruler, round-tipped scissors and reusable clay. Prices, timing and suitability await a family trial.

## 📐 Geometry

The [Blender model](scripts/elbow_joint.py) uses the [dimensions in centimetres](dimensions.yaml). The 12 cm strip leaves 12 − 2 − 2 = 8 cm between hole centres. Rotating that rigid strip about a fixed pin puts the wrist on a circle of radius 8 cm. Measured wrist centres relative to the pin were (8, 0), (5.657, 5.657) and (0, 8) cm. All three radii measured 8.000 cm and both strips stayed within the sheet. The saved pose is diagonal.

The model checked the aligned holes through a 0.152 cm stack. The ideal circular shank has 0.06 cm radial clearance, with tape reaching 0.652 cm past each flattened leg. These are illustrative hardware dimensions. Real pins, holes and pencil angles vary. The model captures bending in one plane and omits muscles and forearm rotation around its own length. It cannot verify friction, the drawn line or handling by children.

## 🧻 Toilet-roll arm

An optional printable page, *Ruka z ruliček* (*Toilet-roll arm*), turns the finished card elbow into a rounded arm. The pin, the holes, the sheet and the trace stay as they are, so the card route remains complete and the reach stays 8 cm. The pin joint is made only on the card and the construction pages. The page holds full-size 6 cm and 4 cm gauges, the 5 × 5 cm calibration square and five pictures.

1. Use a 10 cm toilet roll, 4–5 cm across. An adult flattens it and cuts along both folds into two halves.
2. The child lays each half dome up on its gauge and marks the end. The adult cuts it to 6 cm and 4 cm.
3. Prepare four 14 cm strips of 15 mm wide tape. The 6 cm half sits flush with the free end of A. Press two strips over it and onto the sheet to hold A still.
4. The top view shows the 4 cm half on B with a 2 cm gap from each end of the half to the centre of the pin or wrist hole. Wrap the other two strips of tape over the half and under B as shown in the end view.
5. Press the tape flat onto the sheet. The red cross shows an example of a guess and is not the true stopping point. Set B straight, put the pencil through the wrist hole, follow the old line on the same sheet and keep turning until B stops.

The challenge for ages 10–12 points to the page. The page says that the adult cuts the roll. Taping the shells to the strips makes both strips stiffer, and the reset is to lift B back to the right.

The [model](scripts/elbow_joint.py) presses each half onto the 4 cm strip as a circular arch with its cut edges on the strip edges. It checks the narrowest and widest roll and hides the parts from the opening render. It turns B a degree at a time and finds where any part of B first reaches the upper-arm shell or its tape.

| Check                                                     | Roll 4 cm across | Roll 5 cm across |
| --------------------------------------------------------- | ---------------- | ---------------- |
| Arch top above the sheet (cm)                             | 2.07             | 2.81             |
| Arch bulge past each strip edge (cm)                      | 0.00             | 0.10             |
| Tape flat on the sheet each side of A (cm)                | 3.79             | 3.00             |
| Tape overlap under B (cm)                                 | 3.54             | 1.77             |
| Gap from the corner of B behind the pin to the shell (cm) | 1.17             | 1.17             |
| Gap from the pencil to the forearm shell (cm)             | 1.62             | 1.62             |
| B meets the upper arm (degrees from the right)            | 127              | 125              |

Both sizes leave the three test positions and the whole trace from the right to straight up free. The shells cover neither the pin head nor the wrist hole. A 10 cm roll gives both halves. The roll diameter and length are design assumptions, not measurements of local rolls. A roll narrower than 4 cm leaves its halves short of the strip edges. The model treats each half as an ideal arch, each tape band as a thin layer and contact as overlap in the paper plane. Hot glue is left out, so the arm can be taken apart again. Where a forearm band crosses A near the pin, B rides one layer of tape higher. The dome on B keeps a ruler off the strip, so measure the three positions with the card arm before the shells go on. The model makes no claim about how far a real elbow bends. Rolls are reused, and about 56 cm of extra tape stays within the estimate above. Print, physical, picture-sequence and child trials of the page are pending.

## 📚 Sources

- [BBC Bitesize, How do your muscles work?](https://bam.files.bbci.co.uk/bam/live/content/zytv7v4/pdf) is the earlier design source for a card arm joined at a split pin; unable to verify, the page could not be fetched on 2026-12-24. This version replaces the elastic muscle with a fixed paper background and a wrist hole for tracing.
- [US Consumer Product Safety Commission, Toys](https://www.cpsc.gov/id/Safety-Education/Toys) advises keeping small parts away from children under three.[^3]

## 🔬 Checked science

- The elbow is a hinge joint that works like a door hinge, so the pin stands for it.[^1] A real elbow also lets the forearm rotate about its own length; the card models bending in one plane only.
- A circle is every point at one fixed distance from a fixed point, so a wrist hole 8 cm from the pin stays on a circle as B turns.[^2] This is the geometry of the model, a rigid strip turning about a fixed pin. It does not describe every movement of a real arm.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Muscle pair arm*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *Elbow joint* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll arm*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.1** — Remove the split-pin source line and add checked-science sources on the hinge and circle geometry.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Elbow joint* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: Toys, US Consumer Product Safety Commission. <https://www.cpsc.gov/id/Safety-Education/Toys>. "Keep small balls and toys with small parts away from children younger than age 3" Fetched 2026-12-24.

[^1]: 9.4 Synovial Joints, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/9-4-synovial-joints>. "The hinge joint of the elbow works like a door hinge." Fetched 2026-12-15.

[^2]: Circle Geometry, Australian Mathematical Sciences Institute. <https://www.amsi.org.au/teacher_modules/Circle_Geometry.html>. "A circle is the set of all points in the plane that are a fixed distance ( the radius ) from a fixed point" Fetched 2026-12-15.
