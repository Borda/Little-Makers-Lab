# ⚙️ Forwards and backwards

Three equal cardboard gears, each with a printed fish, are pinned to the bottom of a shoebox that stands on its long side. A child turns the blue gear a quarter turn so its fish swims forwards and watches which way the orange fish swims. In the first test blue drives orange directly. In the second, orange moves one dot along and green goes in between. Equal gears reverse direction at every contact, so one contact sends the orange fish backwards and two contacts send it forwards again. [Science Playground gear train](https://science-playground.com/exhibits/me-gears)

The activity is for ages 10–12. The child glues, cuts, measures the height of the dots, widens the holes, pins the gears and runs both tests. The adult pierces three gears and three dots with an awl and cuts teeth with a knife only if scissors fail.

## 📐 Geometry

The [model](scripts/gear_direction.py) and the [cutting-sheet generator](scripts/gear_drawings.py) share a twelve-tooth [profile](dimensions.yaml) with a 25° pressure angle, 8 cm pitch diameter and 9.3 cm tip diameter. Each tooth is about 1 cm wide and can be cut with scissors. A printed paper strip on the box spaces the three pins 8 cm apart, so the child does not have to measure the spacing. [KHK pressure angle guidance](https://www.khkgears.us/media/1213/understand-the-choice-of-pressure-angle-in-the-design-of-spur-or-helical-gearing.pdf)

Model results from `make model gear-direction`.

- At 8 cm the nominal tip-to-root clearance is 0.2 cm and the calculated flank contact ratio is 1.29. The outlines clear each other at 61 sampled positions across a tooth period, midway through the backlash. The same geometry applies to both contacts of the three-gear train.
- The 0.45 cm hole of a gear turns on a 0.35 cm pin that fits tightly in the box. The play can bring two gears to 7.9 or 8.1 cm. The clearance is then 0.1 or 0.3 cm, the contact ratio 1.42 or 1.17, and the outlines still clear each other at all 61 positions.
- A 2 cm pin passes through 0.3 cm of gear and 0.2 cm of box, which leaves legs 1.5 cm long to spread inside.
- Each gear lies with its whole face against the box, so it cannot tilt out of the plane of its neighbour. No washers are needed.
- On the smallest box front, 29 × 17 cm, the row stays 1.85 cm from the sides, 3.35 cm above the table and 4.35 cm below the top edge. The hole for the extra fourth gear lies 1 cm below the top edge. The modelled box measures 30 × 18 × 10 cm.
- The fish lies 1.23–3.03 cm from the axle, inside the 3.15 cm tooth roots. Its nose points clockwise on every gear, so forwards means clockwise seen from the front.

The step pictures are editable SVG files drawn from the same profile. The model uses a round shaft for the pin and does not cover cardboard strength, hand-cut teeth, wear of the holes, friction against the box or how often the legs of a pin can be bent. The first physical trial should check these, and whether a child can pass the pin through the awl hole in the box. Print, physical and child trials are pending.

## 🧰 Supplies and safety

Reuse a sturdy shoebox with a bottom of at least 29 × 17 cm and a 22 × 25 cm piece of flat corrugated card, and buy a few 2 cm split pins. Allow an estimated CZK 10–40 and borrow scissors, a ruler and an awl. No prices have been checked. The adult pierces the gears over a cutting mat and the box while it lies bottom up with no hand inside, then puts the awl away. The legs of the pins stay inside the box and are taped after the last test. The child turns the gears by their flat faces, clear of the teeth. Keep loose pieces away from toddlers and stop if gears jam. [Health Canada toy safety tips](https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html)

## 🧢 Bottle-cap gears

The optional [bottle-cap sheet](drawings/craft.svg) builds three smaller gears from matching drink caps with toothpick teeth. It stands on a table and does not use the shoebox. The cardboard route stays complete without it. The footer links to the sheet.

- The sheet prints a full-size star with twelve rays and a 7 cm circle, a 4 × 4 cm card square for under each cap, a 2.8 cm tooth, a strip with three dots 6 cm apart and the 5 × 5 cm check square. Seven numbered pictures follow.
- 🧑 An adult snips both points off 18 toothpicks and cuts each in half, so every tooth has two blunt ends. The adult also halves the three cotton buds. Adult symbols mark these cuts and the awl. The child cuts the card squares and the paper strip.
- The child lays twelve teeth flat on the paper star, each outer end on the 7 cm circle. More than half of each tooth hangs beyond the cap rim, so a tooth laid loose on the cap would tip off. Instead the child sticks a loop of tape, sticky side out, on the cap face, presses the cap face down onto the inner ends and turns it over. Two crossed strips of tape go over the inner ends. One tooth on each cap is coloured blue, green or orange, so the child can follow the direction without fish.
- 🧑 An adult then pierces the centre of the taped cap and a card square together with an awl over a lump of clay, so the hole goes cleanly through the tape.
- The child flattens three balls of modelling clay, 3 cm across, into cakes 1.5 cm high. Picture 6 shows a loose half cotton bud above the axle hole and the fitted position. The stem goes through the cap and card square into the stand, cotton end up. The stands stand on the dots of the strip, so the axles are 6 cm apart. The cap gears are smaller than the card gears, which stand 8 cm apart. The cap gear is turned by the side of the cap, because tape covers its face. Picture 7 pairs the two trains. Turn blue clockwise a quarter turn in each and compare orange.
- The first gear is turned and the last gear watched, as in the card trial. The picture shows the turning arrow on the first gear and a question mark on the last.

Model results from `make model gear-direction`. The script builds two rows of four cap gears behind the card gears and hides them from renders.

- The tips reach 3.5 cm from the axle, on a 7 cm circle. The inner tooth ends sit 0.7 cm from the axle, clear of the 0.35 cm hole and the cotton head.
- In plan, round 0.2 cm teeth were turned through one tooth at 61 poses. At 6 cm the closest gap between teeth is 0.32 cm and a gear can rock 17.5° between its neighbour's teeth. With tips placed 0.2 cm short or long and axles 0.3 cm closer or further apart, the gap stays between 0.03 and 0.56 cm and the rocking stays below 22.8°. In every case the neighbour turns the opposite way at every pose.
- A quarter turn of the first gear therefore turns the third by at least 44°.

| Cap across × tall (cm) | Tooth on the cap (cm) | Tooth beyond the rim (cm) | Teeth above the table (cm) | Tip to the next cap, tightest (cm) | Bud in the clay (cm) |
| ---------------------- | --------------------: | ------------------------: | -------------------------- | ---------------------------------: | -------------------: |
| 3 × 1.2                |                  0.80 |                      2.00 | 3.00–3.20                  |                               0.40 |                 1.15 |
| 3.5 × 1.5              |                  1.05 |                      1.75 | 3.30–3.50                  |                               0.15 |                 0.85 |

This is a plan geometry check. It cannot show teeth wedging tip to tip, teeth bending, tape letting go, a cap tilting on its bud or how hard a cap is to pierce. Long teeth with the axles 5.7 cm apart leave only 0.03 cm, so the strip keeps the spacing. Caps wider than 3.5 cm, sizes of half cotton bud other than 3.75 cm with a 1 cm head and toothpicks other than 6.5 × 0.2 cm are outside the checked range. A print trial of the sheet, a physical build and a child trial are pending. An estimated CZK 40–80 extra covers a pack of toothpicks and cotton buds. No prices have been checked. The full-size star, tooth and strip use the values in `dimensions.yaml` and must be redrawn if they change.

## 🔬 Checked science

- Two meshed gears turn in opposite directions.[^1]
- A tooth of one gear pushes the tooth of its neighbour at the point where they touch.[^2]
- Each pair of external gears in contact reverses the direction, so a middle gear reverses it twice and the end gears turn the same way.[^3] The source gives this as a rule for gear trains. The card applies it to three equal external gears in a row.

## 📝 Changelog

- **v5.0** — Rebuild *Forwards and backwards* on a standing shoebox: split pins now hold the gears flat against the box, and a printed strip spaces them 8 cm apart. Remove the straws, clay stands and washers from the main route. Add clay to the supplies of the bottle-cap gears. Update the template, the steps, the troubleshooting and the drawings. Set the time to 45–80 minutes.
- **v4.0** — Add a simpler start and a link to *Cardboard reel drive*. Set the suggested age to 10–12 instead of 8–12. Set the time to 60 minutes instead of 45. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance. Update the model dimensions.
- **v3.1** — Mark the stands and check for movement before interpreting gear direction.
- **v3.0** — Add family play and discovery tasks to *Forwards and backwards* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Bottle-cap gears*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.1** — Add checked-science sources and clarify the gear turning direction instructions.
- **v1.0** — Introduce *Forwards and backwards* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 11.2 Belt- and Gear-Driven Systems, Engineering LibreTexts (Mechanics Map). <https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Mechanics_Map_(Moore_et_al.)/11:_Rigid_Body_Kinematics/11.2:_Belt-_and_Gear-Driven_Systems>. "meshed gears rotate in opposite directions (if one gear rotates clockwise, the other will rotate counterclockwise)" Fetched 2026-12-15.

[^2]: Electric Motors and Drives, EML 2322L Design and Manufacturing Laboratory, University of Florida, Gearing, PDF p. 11. <https://web.mae.ufl.edu/designlab/Lab%20Assignments/EML2322L-Electric%20Motors%20and%20Drives.pdf>. "the forces transmitted between the teeth in contact must be equal (and opposite)" Fetched 2026-12-20.

[^3]: Gears for Motors, Physical Computing Makerspace, University of Massachusetts Amherst, Direction and idler gears. <https://make.cs.umass.edu/uc/gears.html>. "An idler gear between them makes the output turn in the same direction as the input." Fetched 2026-12-20.
