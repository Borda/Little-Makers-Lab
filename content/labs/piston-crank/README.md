# ⚙️ Piston and crank

What happens to the distance between the piston’s two turning points when the crank pin moves further from the centre? The child draws a crocodile on the moving piston and a fish beside a printed tick on the lower rail. The child chooses a hole, turns the crank by hand and compares the stroke with the pin’s distance from the pivot. The [steering axle](../steering-axle/README.md) changes the direction of a moving car. This linkage changes circular motion into a straight return journey on a tabletop.

## 🧪 Family trial

1. Print the template at 100% and check both sides of the 5 × 5 cm square. The child draws the 26 × 14 cm base, cuts out the seven coloured paper parts, glues them to flat corrugated cardboard and cuts them out again with strong scissors. The colours on the sheet match the drawings and the render. If scissors cannot cope, an adult cuts the parts with a knife on a mat.
2. An adult pierces nine holes with an awl on a mat: three in the crank, two in the rod, one in the piston, one in each square and one at O in the base. The child twirls a pin in every hole. The flat heads must stay wider than the holes. Keep tools and loose pieces away from younger siblings.
3. The child tapes down the rails, draws the crocodile with its snout at the right edge of the piston and draws the fish to the right of the printed tick, which is 2.2 cm from the right end of the lower rail.
4. The child joins the parts with split pins, spreads the legs flat on the back and covers them with tape. An adult checks the taped legs before the first turn. Stop if anything catches, tears or exposes a sharp tip.
5. Pick A or B for the longer stroke. Move pin A slowly clockwise around O. At each reversal, mark the top rail at the piston’s right edge. Record the distance between the marks, then cross them out. Measure three strokes.
6. The child removes the pivot first, then lifts the crank and removes the pin at A. Keep both squares. Use fresh pins at B and O and tape the ends as before. Keep the same rod, piston, rails, turning direction, pace and measuring edge. Measure three strokes and compare with the prediction.
7. Invite a friend to guess whether the crocodile will reach the fish tick. Turn the crank and use the marks to explain what the friend sees.

The full activity suits ages 10–12. The child cuts, joins, tests and measures. The adult pierces the holes and checks the pins. Allow an estimated 60–75 minutes. Plan under CZK 50 for five paper fasteners, tape and one printed page with reclaimed card. Borrow the ruler, scissors, pencils, glue stick and adult tools. This is a materials estimate. Local prices and actual build time remain unverified.

## 📐 Geometry

The [model](scripts/piston_crank.py) and the [cutting sheet](scripts/crank_diagrams.py) share [centimetres](dimensions.yaml). The step pictures are editable SVG files that use the same sizes, so redraw them if a dimension changes. The 26 × 14 cm base has a fixed pivot 6 cm from the left. The rod holes are 10 cm apart. The right edge of the piston is 5.5 cm beyond its pin. At the two turning points the pins lie along the centre line, so the distance to the right edge from the left of the board is 6 + 10 + 5.5 cm plus or minus the crank radius.

Running `make model piston-crank` checked 12 static poses at 30° intervals per setting, including the two extremes. These are geometric measurements, separate from the family’s results.

| Hole | Radius (cm) | Left limit (cm) | Right limit (cm) | Stroke (cm) |
| ---- | ----------: | --------------: | ---------------: | ----------: |
| A    |         1.5 |           20.00 |            23.00 |        3.00 |
| B    |         3.0 |           18.50 |            24.50 |        6.00 |

The fish tick is 23.8 cm from the left edge of the board. The piston’s right edge stops 0.8 cm short with A and reaches 0.7 cm beyond the tick with B. The fish sits to the right of the tick, so the snout never passes over it with A. The model checks that both drawings fit on their pieces. The 4 cm piston leaves 0.10 cm on each side inside the 4.2 cm track. The two 0.3 cm spacers raise the rod 0.18 cm above the fixed pin head. The crank corners sweep inside a radius of 4.61 cm, short of the rails starting 5 cm to the right of O. The opening picture and the render show B with the pin on the way, so they do not give away how far the crocodile gets. The first trial uses A.

The model assumes flat stock, 0.25 cm pins in 0.30 cm holes and low heads 0.12 cm high. It approximates the legs and tape with thin flat layers. The first family trial should check whether the fasteners move freely, the pin clears the rod, the piston stays between its rails and the marks are easy to repeat. Friction, play, print scale on paper and use by children remain untested.

The cutting sheet keeps the part outlines and the 50 × 50 mm calibration square. The parts already use the width that the 26 cm base and its 15 cm rails allow, so they are not enlarged. The paper layer adds about 0.01 cm to each part, which the model leaves out.

## 🧻 Toilet-roll cylinder

The optional [toilet-roll sheet](drawings/craft.svg) turns the same linkage into a piston that slides inside a real cylinder. It is the eighth page, linked from the footer of every instruction page. Its parts are not enlarged, because they must fit a 4–5 cm roll and a 9–10 cm lid.

- Tape the base to the table at the corners. The base keeps its rails, centre line and fish mark. The red crank and the card piston come off.
- An adult shortens a toilet roll to 8.5 cm using the full-size strip and cuts a 2 cm slot along the top, open at one end and stopping 1.8 cm before the other. The roll lies on the centre line between the rails, its closed end level with the fish mark, and is taped to the base along both sides.
- A plastic lid 9–10 cm across, rim up, turns on the split pin at O. An adult pierces it at O, A (1.5 cm) and B (3 cm), so the strokes stay 3 and 6 cm.
- A narrower piston, 7 × 3.4 cm, joins the rod with a square and a split pin as in steps 6 and 7 and slides into the open end of the roll. Its long edges ride on the inside of the roll.
- Half a cotton bud, cotton end up, goes down through the rod, 4–6 squares and hole A. The squares lift the rod level with its piston end. The bud is the crank pin and the handle. With an adult present, move the bud, rod and stack from A to B and back to A. Start each clockwise turn with the holes pointing right.
- The crocodile's eye sits 2.5 cm from the piston pin, at the dot on the full-size piston. The child marks the tape beside the slot at the eye at each turning point and measures between the two marks from zero on the ruler. The snout leaves the roll by the fish only when the bud is in B.

Model results from `make model piston-crank`. The script builds the roll, lid, squares and bud beside the card model and hides them from renders, so the opening image is unchanged.

| Roll across (cm) | Piston above roll floor (cm) | Squares on lid | Rod off level (cm) | Rod above lid rim (cm) | Handle above rod (cm) | Side gap A / B (cm) |
| ---------------: | ---------------------------: | -------------: | -----------------: | ---------------------: | --------------------: | ------------------: |
|                4 |                         1.05 |              6 |              +0.15 |                   0.75 |                  1.55 |         0.69 / 0.30 |
|                5 |                         0.71 |              4 |              -0.11 |                   0.30 |                  2.04 |         0.89 / 0.49 |

- The roll's open end sits 15.3 cm and its closed end 23.8 cm from the left edge of the base. The piston's right edge runs from 20.00 to 23.00 cm with A and from 18.50 to 24.50 cm with B, so the strokes measure 3.00 and 6.00 cm as on the rails. At least 4.70 cm (A) and 3.20 cm (B) of piston stay inside the roll.
- The eye travels from 17.00 to 20.00 cm with A and from 15.50 to 21.50 cm with B. The slot ends at 22.0 cm, so the eye stays in view and every mark lands at least 0.2 cm inside the open end.
- The side gap is the smallest space between the rod and the inside of the roll, sampled every 5° of a full turn. A 4 cm roll left at 10 cm long rubs the rod at B, which is why the strip shortens it.
- The lid stays at least 0.42 cm from the rail corners, 5.42 cm from O. The pivot pin's legs fold 1.10 cm under the base. The squares at B stay inside a 9 cm lid.

This is a geometry check with assumed household sizes: rolls 4–5 cm across with 0.1 cm walls, a lid rim 1 cm high, a cotton-bud stick 0.25 cm thick and 3.75 cm long. With the 5 cm roll, a rim higher than about 1.3 cm would touch the rod. Friction of the piston in the roll, whether it rocks round the roll, stiffness of a paper cotton-bud stick, wear of the holes and use by children remain untested. The roll route needs two split pins again, at O and at the piston joint. Estimated extra material cost is under CZK 50 for a cotton bud, two split pins, a reused roll and lid, and one more printed page. No prices have been checked. The full-size parts use the values in `dimensions.yaml` and must be redrawn if they change.

## 📚 Sources and adaptations

- The Marine Corps Institute’s [Automotive Engine Maintenance and Repair](https://files.eric.ed.gov/fulltext/ED258045.pdf) (figure 1-18 and following paragraph) describes the two extremes of piston travel half a revolution apart.[^3] The cardboard linkage isolates that geometry. Two pin holes let the child change the crank radius while keeping the connecting rod length fixed.
- The US Consumer Product Safety Commission’s [small parts guidance](https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products) informs the storage precautions. Piercing holes, using a knife and checking the taped pins are adult jobs here.

## 🔬 Checked science

- For a slider whose rails run through the crank centre, the stroke is twice the crank length, so the stroke is twice the distance from O to the pin.[^1] This holds only for the in-line layout of the card. The loose pin holes can change the reading a little.
- A crank and rod turn round-and-round motion into back-and-forth motion.[^2]
- In a sewing machine the motor turns a crank shaft, and a bar from its lever to the needle rod moves the needle up and down.[^4]

## 📝 Changelog

- **v4.1** — Clarify the supplies.
- **v4.0** — Add a simpler start and a link to *Forwards and backwards*. Set the suggested age to 10–12 instead of 9–12. Set the time to 60–75 minutes instead of 45–60. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance.
- **v3.0** — Add family play and discovery tasks to *Piston and crank* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Piston in a toilet roll*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add a check-square step, correct the rail offset to 21 mm and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Piston and crank* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: Automotive Engine Maintenance and Repair, Marine Corps Institute, figure 1-18 and following paragraph. <https://files.eric.ed.gov/fulltext/ED258045.pdf>. "From the top-dead-center (TDC) position of the piston to the bottom-dead-center (BDC) position of the piston, the crankshaft rotates 180°." Fetched 2026-12-20.

[^1]: 7.2 Slider Crank Mechanisms, METU OpenCourseWare. <https://ocw.metu.edu.tr/pluginfile.php/3960/mod_resource/content/9/ch7/7-2.htm>. "the stroke is twice the crank length (s = 2a2)" Fetched 2026-12-15.

[^2]: 7.2 Slider Crank Mechanisms, METU OpenCourseWare. <https://ocw.metu.edu.tr/pluginfile.php/3960/mod_resource/content/9/ch7/7-2.htm>. "It is mainly used to convert rotary motion to a reciprocating motion or vice versa." Fetched 2026-12-15.

[^4]: How The Stiching Mechanism of A Sewing Machine Works, 2.972 course report, MIT. <https://web.mit.edu/2.972/www/reports/sewing_machine/sewing_machine.htm-1>. "Since the needle rod can only travel up and down, the bar transfers only the vertical movement" Fetched 2026-12-23.
