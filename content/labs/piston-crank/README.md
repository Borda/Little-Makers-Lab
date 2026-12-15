# ⚙️ Piston and crank

What happens to the distance between the piston’s two turning points when the crank pin moves further from the centre? The child draws a crocodile on the moving piston and a fish beside a target tick on the lower rail. The child chooses a hole, turns the crank by hand and compares the stroke with the pin’s distance from the pivot. The [steering axle](../steering-axle/README.md) changes the direction of a moving car. This linkage changes circular motion into a straight return journey on a tabletop.

## 🧪 Family trial

1. Print the last page at 100% and check both sides of the 5 × 5 cm square. Trace seven parts onto flat corrugated cardboard. Draw the base separately. The colours identify parts in the drawings and render. Plain card works for all of them.
2. On a cutting mat an adult cuts the cardboard, punches holes that let the pins turn and fits all split pins. The flat heads must stay wider than the holes. Cover the spread legs with tape on the underside of each joint. Keep tools and loose pieces away from younger siblings. Stop if anything catches, tears or exposes a sharp tip.
3. Draw the crocodile’s snout at the right edge of the piston. Draw the fish by a target tick 2.2 cm from the right end of the lower rail. Pick A or B for the longer stroke. Move pin A slowly clockwise around O. At each reversal, mark the top rail at the piston’s right edge. Record the distance between consecutive marks, then cross them out. Measure three strokes.
4. An adult removes the pivot first, then lifts the assembly and removes the pin at A. Keep both spacers. Use fresh pins at B and O. Tape the ends as before. Keep the same rod, piston, rails, turning direction, pace and measuring edge. Repeat three times and compare with the prediction.
5. Invite a friend to guess whether the crocodile will reach the fish tick. Turn the crank and use the measurements from the two holes to explain what the friend sees.

Allow an estimated 45–60 minutes for ages 9–12 with an adult. Plan under CZK 50 for five paper fasteners, tape and one printed page with reclaimed card. Borrow the ruler, scissors, pencil and adult tools. This is a materials estimate. Local prices and actual build time remain unverified.

## 📐 Geometry

The [model](scripts/piston_crank.py) and [drawings](scripts/crank_diagrams.py) share [centimetres](dimensions.yaml). The 26 × 14 cm base has a fixed pivot 6 cm from the left. The rod holes are 10 cm apart. The right edge of the piston is 5.5 cm beyond its pin. At the two turning points the pins lie along the centre line, so the distance to the right edge from the left of the board is 6 + 10 + 5.5 cm plus or minus the crank radius.

Running `make model piston-crank` checked 12 static poses at 30° intervals per setting, including the two extremes. These are geometric measurements, separate from the family’s results.

| Hole | Radius (cm) | Left limit (cm) | Right limit (cm) | Stroke (cm) |
| ---- | ----------: | --------------: | ---------------: | ----------: |
| A    |         1.5 |           20.00 |            23.00 |        3.00 |
| B    |         3.0 |           18.50 |            24.50 |        6.00 |

The fish tick is 23.8 cm from the left edge of the board. The piston’s right edge stops 0.8 cm short with A and reaches 0.7 cm beyond the tick with B. The model checks that both drawings fit on their pieces. The 4 cm piston leaves 0.10 cm on each side inside the 4.2 cm track. The two 0.3 cm spacers raise the rod 0.18 cm above the fixed pin head. The crank corners sweep inside a radius of 4.61 cm, short of the rails starting 5 cm to the right of O. The render shows B. The first trial uses A.

The model assumes flat stock, 0.25 cm pins in 0.30 cm holes and low heads 0.12 cm high. It approximates the legs and tape with thin flat layers. The first family trial should check whether the fasteners move freely, the pin clears the rod, the piston stays between its rails and the marks are easy to repeat. Friction, play, print scale on paper and use by children remain untested.

The six-page Czech guide was proofed in both editions. The PDF cutting sheet retains the original part outlines and 50 × 50 mm calibration square. The links to the sheet and back to the guide were checked.

## 📚 Sources and adaptations

- [NASA’s Bore and Stroke](https://www.grc.nasa.gov/www/K-12/airplane/stroke.html) describes the two extremes of piston travel half a revolution apart. The cardboard linkage isolates that geometry. Two pin holes let the child change the crank radius while keeping the connecting rod length fixed.
- The US Consumer Product Safety Commission’s [Art and Craft Safety Guide](https://www.cpsc.gov/Safety-Education/Safety-Guides/hobbies/art-and-craft-safety-guide) and [small parts guidance](https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products) inform the supervision and storage precautions. Cutting cardboard, piercing holes and handling split pins are adult jobs here.

## 🔬 Checked science

- For a slider whose rails run through the crank centre, the stroke is twice the crank length, so the stroke is twice the distance from O to the pin.[^1] This holds only for the in-line layout of the card. The loose pin holes can change the reading a little.
- A crank and rod turn round-and-round motion into back-and-forth motion.[^2]
- A crank inside a sewing machine moves the needle up and down: unable to verify. The pages found did not state this, so the family should decide whether to keep this example.

## 📝 Changelog

- **v1.1** — Add a check-square step, correct the rail offset to 21 mm and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Piston and crank* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 7.2 Slider Crank Mechanisms, METU OpenCourseWare. <https://ocw.metu.edu.tr/pluginfile.php/3960/mod_resource/content/9/ch7/7-2.htm>. "the stroke is twice the crank length (s = 2a2)" Fetched 2026-12-15.

[^2]: 7.2 Slider Crank Mechanisms, METU OpenCourseWare. <https://ocw.metu.edu.tr/pluginfile.php/3960/mod_resource/content/9/ch7/7-2.htm>. "It is mainly used to convert rotary motion to a reciprocating motion or vice versa." Fetched 2026-12-15.
