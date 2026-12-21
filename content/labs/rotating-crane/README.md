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

## 🧻 Toilet-roll tower

The optional [toilet-roll tower sheet](drawings/craft.svg) swaps the box for a slim tower that looks more like a tower crane. The arm, cab, cube, landing box and marks stay the same. The card keeps its box route unchanged. Its last challenge now asks the child to build the roll tower and predict where the cube lands, and the card footer links to the sheet.

- Picture 1: an adult cuts the 7 cm top and 12 cm base from 2.6 mm packaging card. The child draws the diagonals on a 7 × 7 cm card square, printed at full size, stands a 10 cm toilet roll (4–5 cm across) on the cross and tapes it on four sides.
- Picture 2: the child turns the roll over so the square is on top, stands it on the cross of a 12 × 12 cm card base and tapes it the same way.
- Picture 3, a cut-away view: an adult makes a 3 mm hole in the centre of a plastic bottle cap, for example with an awl on a wooden offcut. The adult moves the arm from the box and aligns its pivot hole with the hole in the cap and inserts the split pin loosely from above so the arm can turn. The adult then spreads the two legs in opposite directions inside the cap, so the cap covers them.
- Picture 4: the child draws the diagonals on the top square. An adult hot-glues the cap, open side down, on the cross. Keep clear of the hot nozzle. Nobody touches it for 5 minutes or until cool, whichever takes longer.
- Picture 5: two tape strips hold the back of the base on the table and an adult steadies it. Keep fingers out of the arm’s path. Hold the cord taut with 5 cm hanging below the arm. Start with the arm pointing sideways as in the top view. Repeat the same turn, wait for the cube to settle and lower it into the same open box if it lines up. Move only the box between trials. The marks are measured 4, 8 and 12 cm from the base edge. The base is as wide as the box, so they stay 10, 14 and 18 cm from the pivot.

The arm turns on the cap's smooth top, and the cap keeps it clear of the card. The sheet makes no claim about friction. The child can compare how the arm turns and where the cube lands on the two towers.

Model results from `make model rotating-crane`. The script builds the roll tower for 4 cm and 5 cm rolls and hides it from renders, so the opening image is unchanged.

- The arm rests 11.72 cm above the table, against 12.00 cm on the box. With the same 5 cm of hanging string, the raised cube is 0.72 cm above the box rim and can descend 3.42 cm to the floor.
- The top square leaves 1.50 cm of card round a 4 cm roll and 1.00 cm round a 5 cm roll. The swinging cube passes 6.93 cm from the top square's corner and 3.39 cm from the base corner.
- The split pin passes 0.38 cm of arm and cap, against 0.52 cm of arm and lid on the box, so the same pin fits. Its legs have 1.08 cm of room inside the cap. The pin's 0.05 cm of play is less than the cube's 0.38 cm margin in the middle box.
- The arm rests on a 1.5 cm cap radius instead of the 6 cm half-width of the box lid. If the closed pin leaves 0.1 cm of slack, the cord hole can drop 0.93 cm on the cap, against 0.23 cm on the lid. The cube still hangs at the height of the hand holding the string, but the arm can wobble more, so the adult closes the pin legs snugly.
- A smooth-edged can lid was checked as the top. Its rim would leave the lid free to slide 0.95–1.45 cm on the roll, against the 0.38 cm margin, and pinning through it would need a hole in metal. The sheet therefore uses card for the top.

This is a geometry check. The roll length of 10 cm, roll widths of 4–5 cm and the 3 × 1.2 cm cap are design assumptions, not measured local parts. On a 9.5 cm roll the cube would hang only 0.22 cm above the rim, so the child should hold the string a little higher. The arm's weight sits beyond the roll, so tipping depends on the masses, which the model does not include. The adult therefore steadies the base and tape holds it down. Hot-glue strength, how the cap is pierced and how evenly the arm turns still need a physical build, a print check of the 7 × 7 cm square and a child trial. To fit the hot-glue warning, *Keep hands off the load* was dropped from the card's adult box. The foam cube is light, and the safety notes below still say to lower it before reaching into the box. The reused roll, cap and card cost nothing extra. One hot-glue stick and the tape add a few crowns, and a household or borrowed glue gun is the only tool. No prices have been checked.

## 🧰 Supplies and safety

Reuse packaging for the tower, arm, folded cab and landing box. Borrow scissors and a marker for the cab. A clean foam packaging offcut can replace a foam block if it is cut to size by an adult. Allow an estimated CZK 5–20 for the consumed split pin, string and tape. Borrow a ruler. Use a lightweight cube only. An adult pierces the card, folds and covers the pin legs and stabilises the tower during the test. Stop if the tower tilts, the arm bends or the cord catches. Lower the cube before reaching into the landing box. Keep string away from necks and small parts away from toddlers. [HSE guidance for lifting operations](https://www.hse.gov.uk/work-equipment-machinery/planning-organising-lifting-operations.htm?+cr=2%2FOct2016) · [Health Canada guidance on toy cords](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html)

## 💡 Background

The load radius is the horizontal distance from the pivot to the hoist line. A fixed-length arm keeps that radius while it turns. The end moves around a circle, which is why the middle landing position can line up with the cord. Lowering the cube changes its height. The adult-held tower has no variable-reach boom or load rating. [Load radius definition in 29 CFR § 1910.180, via Cornell Law School](https://www.law.cornell.edu/cfr/text/29/1910.180)

## 🔬 Checked science

- A crane moves loads sideways by rotating about a vertical axis.[^1]
- The radius of a load is measured from the axis of rotation, so a fixed-length arm keeps the cube at the same distance from the pivot as it swings.[^2] The standard defines the radius to the centre of the hoist line. Real cranes change the radius by raising the boom or moving the trolley, and a loaded line swings. The card has a rigid arm and a short line.

## 📝 Changelog

- **v3.1** — Clarify the adult pivot assembly and add a landing challenge.
- **v3.0** — Add family play and discovery tasks to *Rotating crane* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll tower crane*, with numbered pictures, adult marks and a print-size check, and adapt the challenges to the new build.
- Use the OSHA source for the crane definitions and requirements.
- **v1.2** — Replace inaccessible sources for *Rotating crane* and update the supporting notes.
- **v1.2** — Add checked-science sources, move the hit marks to 8 and 12 cm from the wall and clarify setup.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Rotating crane* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Crawler locomotive and truck cranes, 29 CFR § 1910.180(a)(40), Electronic Code of Federal Regulations. <https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-N/section-1910.180>. "the rotation of the superstructure for movement of loads in a horizontal direction" Fetched 2026-12-16.

[^2]: Crawler locomotive and truck cranes, 29 CFR § 1910.180(c)(1)(ii)(c), Electronic Code of Federal Regulations. <https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-N/section-1910.180>. "horizontal distance from a projection of the axis of rotation" Fetched 2026-12-16.
