# 🏗️ Rotating crane

Can you lower a foam cube into a box at three distances from the crane's pivot? Rotate a straight arm on a cardboard tower. A line through the end lets the child control the descent. The [well winch](../well-winch/) lifts by winding a line, and the [block and tackle](../movable-pulley/) compares the hand travel needed for a lift.

## 🧪 Family trial

1. On a clear indoor table, cut a 22 × 4 cm arm from stiff packaging card. Find the centre of a 12 cm cardboard box lid. Mark the centre line of the arm. Make a pivot mark 4 cm from one end and a cord mark 14 cm farther along. An adult pierces corresponding pivot holes through the lid and the arm, makes the cord hole and covers the split pin's folded legs under the lid. Fasten the pivot loosely enough that the arm turns without tearing the card.
2. Mark and fold a 3 × 8 cm strip of thin packaging card at 3 and 5 cm from one short end. Draw a window on both outer faces. Fold both ends down to make a cab with a 2 cm roof. Centre the cab across the arm so that it starts 2 cm from the pivot towards the cord hole. Tape both lower edges to the arm, then check that the arm moves freely and both holes remain open.
3. Feed a 20 cm piece of string through the cord hole. Tape one end in the middle of the foam cube's top face. Apply a tape flag near the upper end if it is hard to keep hold of. Hold the upper end so the cube hangs above the box rim. For the test, use one open 5 × 5 cm box, 3 cm high.
4. Lay a strip of removable tape straight out from the midpoint of the tower's front wall. Mark 10, 14 and 18 cm from the pivot's projection on the tabletop. On a 12 cm square box with a centred pivot, these marks lie 4, 8 and 12 cm beyond the front wall. Predict whether the cube will fit at each mark.
5. An adult holds the tower steady at the back. Centre the landing box on the first mark. Start with the arm pointing to one side. Swing it slowly toward the mark. When the cube stops swaying, feed the string through the hole to lower it without pushing it sideways. Record whether it landed fully inside. Lift the same cube and reset to the same starting direction before repeating for the other two marks. Keep the arm, landing box and line hole the same.

## 📐 Geometry

The [model](scripts/rotating_crane.py) reads [nominal centimetre dimensions](dimensions.yaml). The arm places the suspension point 14 cm from the pivot. The 3 cm cube has 1 cm clearance to each side of the centred 5 cm opening when the faces are parallel. With the 5 cm suspended span, the model checks clearance from the top of the landing box and the tower across the sweep. The box at the 10 cm mark is wholly inside the suspension circle, and at 18 cm it is wholly outside. The raised cube clears the tower by 3.39 cm through the sweep and sits 1.00 cm above the rim. It can descend 3.70 cm to the box floor. At the centre, a cube turned diagonally still has at least 0.38 cm to each wall. It does not establish cardboard or tape strength, swinging behaviour, or how often a child can align the cube. The cab leaves 1.64 cm to the pin head, 8.75 cm to the edge of the cord hole and 1.00 cm on each side for tape. Physical, child and print trials are pending.

## 🧰 Supplies and safety

Reuse packaging for the tower, arm, folded cab and landing box. Borrow scissors and a marker for the cab. A clean foam packaging offcut can replace a foam block if it is cut to size by an adult. Allow an estimated CZK 5–20 for the consumed split pin, string and tape. Borrow a ruler. Use a lightweight cube only. An adult pierces the card, folds and covers the pin legs and stabilises the tower during the test. Stop if the tower tilts, the arm bends or the cord catches. Lower the cube before reaching into the landing box. Keep string away from necks and small parts away from toddlers. [HSE guidance for lifting operations](https://www.hse.gov.uk/work-equipment-machinery/planning-organising-lifting-operations.htm?+cr=2%2FOct2016) · [Health Canada guidance on toy cords](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html)

## 💡 Background

The load radius is the horizontal distance from the pivot to the hoist line. A fixed-length arm keeps that radius while it turns. The end moves around a circle, which is why the middle landing position can line up with the cord. Lowering the cube changes its height. The adult-held tower has no variable-reach boom or load rating. [Load radius definition in 29 CFR § 1910.180, via Cornell Law School](https://www.law.cornell.edu/cfr/text/29/1910.180)

## 🔬 Checked science

- A crane moves loads sideways by rotating about a vertical axis.[^1]
- The radius of a load is measured from the axis of rotation, so a fixed-length arm keeps the cube at the same distance from the pivot as it swings.[^2] The standard defines the radius to the centre of the hoist line. Real cranes change the radius by raising the boom or moving the trolley, and a loaded line swings. The card has a rigid arm and a short line.

## 📝 Changelog

- Use the OSHA source for the crane definitions and requirements.
- **v1.2** — Replace inaccessible sources for *Rotating crane* and update the supporting notes.
- **v1.2** — Add checked-science sources, move the hit marks to 8 and 12 cm from the wall and clarify setup.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Rotating crane* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Crawler locomotive and truck cranes, 29 CFR § 1910.180(a)(40), Electronic Code of Federal Regulations. <https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-N/section-1910.180>. "the rotation of the superstructure for movement of loads in a horizontal direction" Fetched 2026-12-16.

[^2]: Crawler locomotive and truck cranes, 29 CFR § 1910.180(c)(1)(ii)(c), Electronic Code of Federal Regulations. <https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-N/section-1910.180>. "horizontal distance from a projection of the axis of rotation" Fetched 2026-12-16.
