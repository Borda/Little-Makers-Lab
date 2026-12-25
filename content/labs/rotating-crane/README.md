# 🏗️ Rotating crane

At which mark does a foam cube land right inside the box? The child builds a crane with a folded arm, a cab and a pencil winch, turns the arm on a cardboard tower and lowers the cube at three marks. The [well winch](../well-winch/) asks how many turns a depth needs, and the [block and tackle](../movable-pulley/) compares the hand travel needed for a lift. The [elbow joint](../elbow-joint/) comes next and swings a forearm round its own pivot.

## 🧪 Family trial

1. On a clear indoor table, cut a 22 × 8 cm strip of thin card, such as a cereal box. Draw fold lines 2 cm from both long edges. Halfway between them mark the pin 4 cm from the left end and the string hole 14 cm farther along. Draw slanting braces on both edge strips.
2. Join the opposite corners of a 12 cm box lid to find its centre. Put modelling clay under each mark. An adult pierces it with a pencil point. Keep the two pin holes small, about 3 mm, and open the string hole to about 5 mm.
3. Fold both edge strips down along a ruler, away from the drawing, and turn the arm over. It is a channel that opens upwards, with the braces outside.
4. Draw lines 5 and 9 cm from one short end of a 14 × 4 cm strip of thin card. Draw a window on both end panels, close to the line. Fold the panels down with the windows outside. Spread glue on the outside of the channel walls between 2 and 6 cm from the pin hole. The glue stays on the flat wall and crosses no fold. Slip the cab over the walls from above, press it and tape the upright edges.
5. Mark both cab sides 1 cm above the lower edge, in the middle of their width. Put clay inside and let an adult pierce both double sides with a pencil, just enough for a tight fit. The child pushes the second, blunt pencil through until it sticks out equally and wraps tape round it next to the cab on both sides. The tight holes are the brake.
6. Lay the arm on the lid, hole over hole, and push the split pin in from above. An adult opens the legs under the lid loosely enough for the arm to turn and tapes over them. Put the lid back on the box.
7. Tape a coin about 2 cm across to the middle of the cube. Push 30 cm of string down through the arm, tape its lower end to the middle of the coin and its upper end to the pencil inside the cab. Turn the pencil until the cube rises and let go. If the cube sinks by itself, wrap more tape round the pencil where it passes the cab.
8. Tape the tower to the table in two places. Stick a strip of tape straight out from the middle of its wall and mark 4, 8 and 12 cm from the wall. These marks lie 10, 14 and 18 cm from the pin.
9. Centre the open box on the first mark and guess. Start with the arm turned aside and the cube above the box rim. Turn the arm over the line, wait until the cube hangs still and lower it with the pencil. The other hand holds the tower. Note a hit or a miss, lift the cube and move the box to the next mark. Stop if the tower rocks.

The simpler start leaves out the cab and the pencil. The child folds and pins the arm, threads the string and holds its upper end above the hole, as in the earlier build.

The 7–9 challenge moves the box to another wall. The pin sits in the middle of the tower, so the cube lands 8 cm from each wall. The 10–12 challenge asks for a landing 10 cm from the wall. That is 16 cm from the pin, so the new hole belongs 2 cm beyond the first one and 2 cm from the end of the arm. Pull the string out of the old hole before threading it through the new one.

## 📐 Geometry

The [model](scripts/rotating_crane.py) reads [nominal centimetre dimensions](dimensions.yaml). Results from `make model rotating-crane`:

- **Folds.** The 8 cm strip makes a 4 cm base and two 2 cm walls. The 14 cm strip makes a 4 cm roof and two 5 cm sides. The cab laps each arm wall by 2 cm. Its roof has the same nominal width as the arm, so the thin walls give by about one card thickness on each side.
- **Winch.** The pencil is 7.3 mm across. It leaves 0.64 cm of arm wall above its hole, 0.43 cm under the wound string and 6.44 cm to hold on each side. About 23.3 cm of the 30 cm string is needed. About 1.4 turns lower the cube from its start to the box floor.
- **Reach.** The string hole is 14 cm from the pin. The taut string leans on the near edge of its hole, so the cube hangs 0.18 cm closer to the pin. In the centred 5 cm box the cube keeps at least 0.82 cm on the tighter side when the faces are parallel, and 0.20 cm when it is turned diagonally.
- **Misses.** The box at the 4 cm mark is wholly inside the circle of the string, and at 12 cm it is wholly outside. The landing box may be up to 6 cm wide inside. The cube then overlaps the opening by 0.68 cm at the near mark and 0.32 cm at the far mark, less than half its width, so it still sits on the rim. The box clears the tower by 0.74 cm.
- **Clearances.** With 5 cm of string below the arm, the raised cube clears the tower by 3.21 cm through the sweep, sits 1.00 cm above the rim and can descend 3.70 cm to the box floor. The cab leaves 1.64 cm to the pin head and 7.75 cm to the edge of the string hole.

The opening picture shows the crane before a trial. The arm waits 56° beside the landing line with the cube raised, and the box is on the first mark, so the picture does not give away the answer.

The model does not establish the strength of the card, glue or tape, how firmly the holes brake the pencil, whether the cube and coin are heavy enough to pull the string through its hole, swinging behaviour, or how often a child can align the cube. The coin is there because a small foam cube alone may be too light to keep the string taut. Its effect has not been tried. Physical, child and print trials of the folded arm and the winch are pending.

## 🧻 Toilet-roll tower

The optional [toilet-roll tower sheet](drawings/craft.svg) swaps the box for a slim tower that looks more like a tower crane. The arm, cab, winch, cube, landing box and marks stay the same. The card keeps its box route, and its footer links to the sheet.

- Picture 1: an adult cuts the 7 cm top and 12 cm base from 2.6 mm packaging card. The 7 × 7 cm square is printed at full size as a pattern for the card. The child draws the diagonals on both sides of it, because the roll sits on one side and the cap on the other. The child stands a 10 cm toilet roll (4–5 cm across) on the cross and tapes it on four sides.
- Picture 2: the child turns the roll over so the square is on top, stands it on the cross of a 12 × 12 cm card base and tapes it the same way.
- Picture 3, a cut-away view: an adult makes a 3 mm hole in the centre of a plastic bottle cap, for example with an awl on a wooden offcut. The adult takes the arm off the box lid, aligns its pivot hole with the hole in the cap and inserts the split pin loosely from above so the arm can turn. The adult then spreads the two legs in opposite directions inside the cap, so the cap covers them.
- Picture 4: the child sets the cap, open side down, on the cross of the top square and holds it with four strips of tape. The strips stay below the cap's top, so the arm turns freely.
- Picture 5: two tape strips hold the base on the table and an adult steadies it. Keep fingers out of the arm’s path. Start with the arm turned aside and wind the cube above the box rim. Repeat the same turn, wait for the cube to settle and lower it with the pencil towards the same open box. Move only the box between trials. The marks are measured 4, 8 and 12 cm from the base edge. The base is as wide as the box, so they stay 10, 14 and 18 cm from the pivot.

The arm turns on the cap's smooth top, and the cap keeps it clear of the card. The sheet makes no claim about friction. The child can compare how the arm turns and where the cube lands on the two towers.

Model results from `make model rotating-crane`. The script builds the roll tower for 4 cm and 5 cm rolls and hides it from renders, so the opening image is unchanged.

- The arm rests 11.72 cm above the table, against 12.00 cm on the box. With the same 5 cm of hanging string, the raised cube is 0.72 cm above the box rim and can descend 3.42 cm to the floor.
- The top square leaves 1.50 cm of card round a 4 cm roll and 1.00 cm round a 5 cm roll. The swinging cube passes 6.75 cm from the top square's corner and 3.21 cm from the base corner.
- The split pin passes 0.18 cm of arm and cap, against 0.32 cm of arm and lid on the box, so the same pin fits. Its legs have 1.08 cm of room inside the cap. The pin's 0.05 cm of play is less than the cube's 0.20 cm margin in the middle box.
- The arm rests on a 1.5 cm cap radius instead of the 6 cm half-width of the box lid. If the closed pin leaves 0.1 cm of slack, the cord hole can drop 0.93 cm on the cap, against 0.23 cm on the lid. The winch now carries the cube on the arm, so the cube drops with it. The child winds it up again above the rim. The arm can wobble more, so the adult closes the pin legs snugly.
- A smooth-edged can lid was checked as the top. Its rim would leave the lid free to slide 0.95–1.45 cm on the roll, against the 0.20 cm margin, and pinning through it would need a hole in metal. The sheet therefore uses card for the top.

This is a geometry check. The roll length of 10 cm, roll widths of 4–5 cm and the 3 × 1.2 cm cap are design assumptions, not measured local parts. On a 9.5 cm roll the cube would hang only 0.22 cm above the rim, so the child should wind the string a little higher. The arm's weight sits beyond the roll, so tipping depends on the masses, which the model does not include. The adult therefore steadies the base and tape holds it down. The strength of the taped cap, how the cap is pierced and how evenly the arm turns still need a physical build, a print check of the 7 × 7 cm square and a child trial. The reused roll, cap and card cost nothing extra. No prices have been checked. The top square keeps its 7 cm size, because it only has to carry the cap and leave room for tape round the roll. An earlier version fixed the cap with hot glue. Tape removes the hot nozzle and the wait and lets the child do this step.

## 🧰 Supplies and safety

Reuse a box for the tower, a cereal box for the arm and cab, and packaging for the landing box. Borrow scissors, a glue stick, two pencils, a coin and a lump of modelling clay. Choose a blunt or unsharpened pencil for the winch, because its ends stick out. A clean foam packaging offcut can replace a foam block if it is cut to size by an adult. Allow an estimated CZK 5–20 for the consumed split pin, string and tape. Borrow a ruler. Use a lightweight cube only. An adult pierces the card and opens and covers the pin legs. The child holds the taped tower with one hand while turning the pencil. Stop if the tower tilts, the arm bends or the cord catches. Lower the cube before reaching into the landing box. Keep string away from necks and the pin, coin and other small parts away from toddlers. [HSE guidance for lifting operations](https://www.hse.gov.uk/work-equipment-machinery/planning-organising-lifting-operations.htm?+cr=2%2FOct2016) · [Health Canada guidance on toy cords](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html)

## 💡 Background

The load radius is the horizontal distance from the pivot to the hoist line. A fixed-length arm keeps that radius while it turns. The end moves around a circle, which is why the middle landing position can line up with the cord. Lowering the cube changes its height. The taped tower has no variable-reach boom or load rating. [Load radius definition in 29 CFR § 1910.180, via Cornell Law School](https://www.law.cornell.edu/cfr/text/29/1910.180)

## 🔬 Checked science

- A crane moves loads sideways by rotating about a vertical axis.[^1]
- The radius of a load is measured from the axis of rotation, so a fixed-length arm keeps the cube at the same distance from the pivot as it swings.[^2] The standard defines the radius to the centre of the hoist line. Real cranes change the radius by raising the boom or moving the trolley, and a loaded line swings. The card has a rigid arm and a short line.

## 📝 Changelog

- **v5.0** — Fold the arm into a braced channel, glue the cab to its walls and lift the cube with a pencil winch. Add a coin to the cube, one build step and a remedy for a slack string. Use the hand-held string as the simpler start. Raise the time to 35–70 minutes.
- **v4.0** — Add a simpler start and a link to *Elbow joint*. Set the suggested age to 7–12 instead of 8–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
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
