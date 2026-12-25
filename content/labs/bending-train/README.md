# 🚆 Train on a bend

## 🔎 Question and controls

Will a loop join the engine and carriage on a right-angle bend before their corners bump? Fold an A4 sheet in half both ways, so the creases cross at a right angle without a set square. Trace two of them. Tape the engine to the left crease with its rear 2 cm from the crossing. Stand the carriage on the upper crease with its front 7 cm from the crossing. The child holds the loop taut with a pencil tip and slides the carriage towards it. A trial ends when the tip meets the carriage's dot (yes) or the inner corners bump first (no). Keep the same boxes, dots, start and track for all three loops, and put the carriage back at the start each time.

Measure each loop from the edge of its tape to the fold of the string. About 1 cm of both ends is hidden under the tape and does not count, so the strings are cut 6, 8 and 14 cm long for loops of 2, 3 and 6 cm. Dots and loops sit on the roof edges, where the child can see them meet.

[Transport for NSW, RSU 200, §23.6](https://standards.transport.nsw.gov.au/_entity/annotation/e48193ab-a435-ed11-9db2-000d3ae019e0#page=78) specifies clearance between rolling-stock components through relative movement. The toy represents one pose on a very sharp bend, with sliding cardboard boxes representing the vehicle bodies and string loops representing the coupling reach. The picture beside the explanation shows one loop on straight track and on the bend and does not name a tested length.

## 🧰 Site and budget

Work on a steady indoor table. Taping the engine down frees both hands, so one child can run the test. Folded and taped loops replace small knots, so the card route needs no adult operation. Keep string and tape away from toddlers. Reuse two similarly sized kraft boxes for the train, a smaller carton of at most 4 × 5 cm for the cab and two scraps for a rolled chimney and a folded cab roof. Draw wheels and windows directly on the boxes. The chimney and roof identify the engine and its direction. Tape both ends of a loop that reached to keep the train together. Save the folded sheet and remaining loops to repeat the demo. Estimated paper, string and tape cost is CZK 5–20. Borrow scissors, a ruler, pencil and markers. No purchases recorded.

## 📐 Geometry

The model checks two 8 × 6 cm footprints at 90° with one end fixed 2 cm from the crossing. The minimum span at contact is 3.61 cm. The 2 cm and 3 cm spans would require 3.00 cm and 0.76 cm of footprint overlap. The 6 cm loop leaves 2.66 cm of clearance in the direction the carriage slides. The 7 cm start lies 1.34 cm beyond the reach of the longest loop. With the 2 cm gap the 3 cm loop also falls short for boxes 5 to 7 cm wide, whose contact spans are 3.20 and 4.03 cm.

The 2.4 × 4.4 × 2.7 cm cab and 1.85 cm high rolled paper chimney sit wholly inside the engine outline with 1.26 cm between them. The roof behind the cab leaves 2.00 cm for the 1.5 cm tape tab of a loop. The chimney has a nominal diameter of 1.24 cm. A cab box up to 4 cm long and 5 cm wide also fits: with 2 cm free behind it, 2 cm of the 8 cm roof remains for the chimney. The 2.8 cm long card roof folds 0.45 cm down each cab side and leaves 0.76 cm to each edge of the engine. The taped engine fits on its half of the crease. The far end of the carriage reaches 0.15 cm past the sheet at the start and moves inwards. The opening shows this start with the three loops lying loose, so it does not reveal the result. The mesh checks the rigid footprints, roof fit, and a held loop. String elasticity and physical assembly remain open.

## 🧻 Toilet-roll carriages

An optional printable page, *Vagónky z ruličky* (*Toilet-roll carriages*), adds light round carriages. The oldest group uses it to find the shortest loop for a different shape. It holds a full-size 16 × 5 cm marking strip, two 5 × 3 cm bases to tape on cereal-box card, the 5 × 5 cm calibration square and six pictures.

1. The child cuts out the strip, wraps it round a toilet roll level with one end and draws along the other edge.
2. 🧑 An adult cuts the roll on the line into two 5 cm carriages.
3. The child tapes the printed bases to card, cuts them out and tapes one under each half so it cannot roll. Dots go on top of both rims.
4. On the same folded sheet, tape one carriage with its rim 1 cm from the crossing. Slide the other along its line until the rims first touch at the star.
5. Rest the ruler across the tops with zero at one dot. Read the distance at the other dot and write it in the field.
6. A loop slightly longer than that reading joins the carriages with their rims apart.

The gap is 1 cm rather than the card's 2 cm because a 4 cm roll at 2 cm would slide past the fixed one without touching. Compare rolls with boxes only at the same gap. The page asks for a ruler reading because the boxes miss the 3 cm loop at this gap by only 0.17 cm. The strip must match the roll's circumference and half its length, and the bases must stay narrower than the roll, so these parts cannot grow to fill the page.

The [model](scripts/bending_train.py) builds both roll pairs on the bend for the narrowest and widest roll and hides them from the opening render. The box route output is unchanged.

| Check                                                    | Roll 4 cm across | Roll 5 cm across |
| -------------------------------------------------------- | ---------------- | ---------------- |
| Span between the dots when the rims touch (cm)           | 2.24             | 2.69             |
| Box span at the same 1 cm gap (cm)                       | 3.16             | 3.16             |
| Difference from the boxes (cm)                           | 0.93             | 0.47             |
| Rim clearance with the 3 cm loop (cm)                    | 0.83             | 0.33             |
| Moving rim past the fixed rear rim at 1 cm and 2 cm (cm) | 1.00 / 0.00      | 1.50 / 0.50      |
| Marking band overlap after one turn (cm)                 | 3.43             | 0.29             |

A 10 cm roll gives two 5 cm carriages. The 5 × 3 cm base stays inside every roll in plan, so the rims remain the parts that touch. Both dots sit on top of the rims, at the same height, so the ruler reading equals the plan span.

The 10 cm roll length and the 4–5 cm diameter are design assumptions, not measurements of local rolls. A roll wider than 5 cm leaves less band overlap. A 5 cm roll leaves only 0.33 cm with a 3 cm loop, so a loop about 3 mm too short can bump. A half-roll shorter than 5 cm leaves the base sticking out, so trim the base flush with the rims. Card stiffness, a squashed rim, a light roll pushed sideways by the string and the accuracy of a child's ruler reading are unverified. The roll and the cereal box are reused, and the string and tape come from the card, so the cost stays within the estimate above. Print, physical, picture-sequence and child trials of the page are pending.

## 🔍 Standalone proof

The Czech illustrated and vector exports each include four A4 pages at `build/labs/cs/bending-train.pdf` and `build/labs/vector/cs/bending-train.pdf`. Page 1 is the card, pages 2 and 3 show seven building stages and two visible faults, and page 4 is the optional roll carriage page. Translation keys, list lengths and measurements match. Independent reconstruction, print and family trials remain pending.

## 🔬 Checked science

- On a tight curve the ends of coupled rail vehicles swing toward each other, so the coupling and the corners must keep a clearance.[^1][^2] The source is an Australian rolling-stock standard that tests exactly this swing at the tightest curves; the toy shows one sharp right-angle bend with cardboard boxes, and which loop length reaches in time is measured in the test, not taken from the standard.

## 📝 Changelog

- **v4.1** — Clarify the supplies and building step 2. Correct the English wording of the explanation, the adult help, the household build, step 4 and building step 7.
- **v4.0** — Add a simpler start and a link to *Model spine*. Set the suggested age to 7–12 instead of 6–12. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Train on a bend* and revise the trial heading.
- **v2.0** — Add an optional household-parts build, *Toilet-roll carriages*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.2** — Add checked-science sources for the swing test and inter-vehicle clearance.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Train on a bend* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: RSU 200 Series, Minimum Operating Standards for Rolling Stock, section 23, Transport for NSW. <https://standards.transport.nsw.gov.au/_entity/annotation/e48193ab-a435-ed11-9db2-000d3ae019e0>. "A static vehicle-vehicle swing test is designed to ensure adequate inter-vehicle clearances and inter-vehicle coupling compatibility when negotiating the most extreme track curve radii." Fetched 2026-12-15.

[^2]: RSU 200 Series, Minimum Operating Standards for Rolling Stock, section 23.6, Transport for NSW. <https://standards.transport.nsw.gov.au/_entity/annotation/e48193ab-a435-ed11-9db2-000d3ae019e0>. "There shall be no interference or contact between any vehicle-vehicle components." Fetched 2026-12-15.
