# 🚆 Train on a bend

## 🔎 Question and controls

Will the engine and carriage connect on a right-angle bend before the corners meet? Fix the engine with the centre of its joining face 2 cm from the vertex. Centre the carriage on the perpendicular leg and slide it towards the bend until either the free loop end reaches the middle of its joining face or the corners touch. Count a loop as sufficient only when it reaches while the corners are still clear. Keep the same boxes, centre marks, attachment heights and drawn angle for all three loops. Measure each loop lying flat and lightly taut, from the taped point to the free end. Extra length hidden under the tape does not count.

[Transport for NSW, RSU 200, §23.6](https://standards.transport.nsw.gov.au/_entity/annotation/e48193ab-a435-ed11-9db2-000d3ae019e0#page=78) specifies clearance between rolling-stock components through relative movement. The toy represents one pose on a very sharp bend, with sliding cardboard boxes representing the vehicle bodies and string loops representing the coupling reach.

## 🧰 Site and budget

Work on a steady indoor table. Keep the short pieces of string on the table and stop if a box or its tape slips. An adult can tie small knots and hold the engine while the child moves the carriage. Reuse two similarly sized kraft boxes for the train, a smaller carton for the cab and two scraps for a rolled chimney and a folded cab roof. Draw wheels and windows directly on both boxes. The chimney and roof identify the engine and its direction. Tape both ends of a suitable loop after the test to keep the train together. Save the A4 track and remaining loops to repeat the demo or draw a new route for play. Estimated paper, string and tape cost is CZK 5–20. Borrow scissors, a ruler, pencil and markers. No purchases recorded.

## 📐 Geometry

The model checks two 8 × 6 cm footprints at 90° with one end fixed 2 cm from the vertex. The minimum span at contact is 3.61 cm. The 2 cm and 3 cm spans would require 3.00 cm and 0.76 cm of footprint overlap. The 6 cm loop leaves 2.66 cm of clearance in the direction the carriage slides. The 2.4 × 4.4 × 2.7 cm cab and 1.85 cm high rolled paper chimney sit wholly inside the engine outline with 2.31 cm between them. The chimney has a nominal diameter of 1.24 cm. The 2.8 cm long card roof folds 0.45 cm down each cab side and leaves 0.76 cm to each edge of the engine. The mesh checks the rigid footprints, roof fit, and a held loop. String elasticity and physical assembly remain open.

## 🧻 Toilet-roll carriages

An optional printable page, *Vagónky z ruliček* (*Toilet-roll carriages*), adds light round carriages and turns the third challenge into a measurement. It holds a full-size 16 × 5 cm marking band, a 5 × 3 cm base to trace twice on cereal-box card, the 5 × 5 cm calibration square and six pictures.

1. 🧑 An adult cuts out the paper band. The child wraps it round a toilet roll level with one end and draws along the other edge.
2. 🧑 An adult cuts the roll on the line into two 5 cm carriages and cuts two bases from card. The adult symbol marks all three cuts beside the scissors.
3. The child tapes a card base under each half so it cannot roll, draws windows and wheels and dots the bottom of both rims.
4. On the same A4 bend, hold one rim 1 cm from the corner. Slide the other carriage along its line until the rims first touch at the star. Rest the ruler across the tops with zero over one blue dot. Read the distance at the other dot and write it in the field marked with a pencil.
5. Repeat with the two boxes at the same 1 cm offset. Compare the two readings to find which pair needs a shorter loop.
6. The two roll carriages are joined with the 3 cm loop from the card, and their rims stay apart on the bend.

The card route is unchanged apart from the third challenge, which now points to the page, and one added sentence in the adult box about cutting the roll. The gap is 1 cm rather than the card's 2 cm because a 4 cm roll at 2 cm would slide past the fixed one without touching. Measuring both pairs at the same gap keeps the comparison fair. The page asks for a ruler reading instead of a yes or no per loop, because the boxes miss the 3 cm loop at this gap by only 0.17 cm.

The [model](scripts/bending_train.py) builds both roll pairs on the bend for the narrowest and widest roll and hides them from the opening render. The box route output is unchanged.

| Check                                                    | Roll 4 cm across | Roll 5 cm across |
| -------------------------------------------------------- | ---------------- | ---------------- |
| Span between the dots when the rims touch (cm)           | 2.24             | 2.69             |
| Box span at the same 1 cm gap (cm)                       | 3.16             | 3.16             |
| Difference from the boxes (cm)                           | 0.93             | 0.47             |
| Rim clearance with the 3 cm loop (cm)                    | 0.83             | 0.33             |
| Moving rim past the fixed rear rim at 1 cm and 2 cm (cm) | 1.00 / 0.00      | 1.50 / 0.50      |
| Marking band overlap after one turn (cm)                 | 3.43             | 0.29             |

A 10 cm roll gives two 5 cm carriages. The 5 × 3 cm base stays inside every roll in plan, so the rims remain the parts that touch. Both loop ends sit at the bottom of the rims, at the same height, so the ruler reading equals the plan span.

The 10 cm roll length and the 4–5 cm diameter are design assumptions, not measurements of local rolls. A roll wider than 5 cm leaves less band overlap. A 5 cm roll leaves only 0.33 cm with the 3 cm loop, so a loop tied about 3 mm short can bump. A half-roll shorter than 5 cm leaves the base sticking out, so trim the base flush with the rims. Picture 5 draws the engine's cab and chimney closer to the rear than on the card, because the far end is cut off. Card stiffness, a squashed rim, a light roll pulled sideways by the string and the accuracy of a child's ruler reading are unverified. The roll and the cereal box are reused, and the string and tape come from the card, so the cost stays within the estimate above. Print, physical, picture-sequence and child trials of the page are pending.

## 🔍 Standalone proof

The Czech illustrated and vector exports each include three A4 pages, the third being the optional roll carriage page, at `build/labs/cs/bending-train.pdf` and `build/labs/vector/cs/bending-train.pdf`. Text matches across both editions and the vector export has no embedded bitmaps. The finished train, roof folds, moving carriage and fastened loop were reviewed on the rendered pages. Translation keys, list lengths and measurements match. Independent reconstruction, print and family trials remain pending.

## 🔬 Checked science

- On a tight curve the ends of coupled rail vehicles swing toward each other, so the coupling and the corners must keep a clearance.[^1][^2] The source is an Australian rolling-stock standard that tests exactly this swing at the tightest curves; the toy shows one sharp right-angle bend with cardboard boxes, and which loop length reaches in time is measured in the test, not taken from the standard.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Train on a bend* and revise the trial heading.
- **v2.0** — Add an optional household-parts build, *Toilet-roll carriages*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.2** — Add checked-science sources for the swing test and inter-vehicle clearance.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Train on a bend* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: RSU 200 Series, Minimum Operating Standards for Rolling Stock, section 23, Transport for NSW. <https://standards.transport.nsw.gov.au/_entity/annotation/e48193ab-a435-ed11-9db2-000d3ae019e0>. "A static vehicle-vehicle swing test is designed to ensure adequate inter-vehicle clearances and inter-vehicle coupling compatibility when negotiating the most extreme track curve radii." Fetched 2026-12-15.

[^2]: RSU 200 Series, Minimum Operating Standards for Rolling Stock, section 23.6, Transport for NSW. <https://standards.transport.nsw.gov.au/_entity/annotation/e48193ab-a435-ed11-9db2-000d3ae019e0>. "There shall be no interference or contact between any vehicle-vehicle components." Fetched 2026-12-15.
