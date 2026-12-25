# 🚠 Cable car

At which start height do the passengers reach the other station? One adult holds the marked string above an indoor table while the child measures, releases and observes. Allow about 50–95 minutes for ages 7–12 with help.

## 🧪 Family trial

Print the template at 100% and check both sides of the calibration square before cutting. Draw passengers in the windows of one red paper side and name the stations. The other side can wait until after the test. Tape the rough-cut cabin net and hanger strip to the grey face of cereal box card. Press the broken and blue lines through the paper with a pencil and ruler, then cut both layers together. The grooves mark the folds and the middle lines on the card. Every fold bends away from the grooves.

Tape the 10 cm straw across the middle of the hanger strip, fold the strip over it and glue the two arms together. Glue the red sides and the feet of the hanger while the net is still flat and can be pressed against the table. Glue and tape the four corners, then tuck in the floor and tape its three free edges. Keep the openings of the straw clear. For a simpler start, tape the straw along the long edge of a 10 × 5 cm paper rectangle. Use the same cabin for a complete series.

The inside edges of the tape flags mark the stations 5 cm from each end of the 40 cm string. Hold at the same marks without wrapping the string around fingers. Keep the line straight and the finish 8 cm above the table. As the start rises from 10 to 18 to 26 cm, bring the hands closer horizontally to preserve the same 30 cm of sloping line. Before the series, slide the cabin gently by hand between the flags to check whether it hangs straight, rubs, touches the table or catches. Stop if a joint opens.

Predict how far each ride goes. Set the upper end of the straw against the start flag and let go without a push. Record where it stops, allowing ties. Slide it back to reset. A younger helper can announce the station when the cabin reaches it. With another child, swap who releases and who announces. For the lowest-start challenge, keep the finish fixed and change the start in 1 cm steps. Compare how often the cabin reaches the finish with repeated releases from the same height.

A family built the earlier paper box with the straw taped to its roof, and it ran. No distances were recorded. Nobody has built the card cabin with the folded hanger yet, so its prototype check is open. A first build should record the time for each step, whether the glue holds on the printed face of the card, whether the arms grip the straw, how much the string sags and where the cabin stops from each start.

Planned time (minutes): drawing and copying the lines 11, cutting and folding 8, hanger 5, gluing the sides and hanger 4, closing the cabin 6, stations 4, trials 7. The child does all the drawing, cutting and gluing. The adult holds the string for the check and the trials, about 8.5 of the 50–95 minutes. These are desk estimates.

## 📐 Model

The [Blender assembly](scripts/cable_car.py) uses the [dimensions in centimetres](dimensions.yaml). The 10 cm sleeve gives a 20 cm stroke between the 30 cm station marks. The example 0.2 cm cord touches the top of the 0.5 cm bore with 0.30 cm of space beneath it. The roof hangs 2.54 cm and the floor 6.54 cm below the centre of the straw. The model weighs the card areas and finds the balance point 4.02 cm below the straw. On the steepest line the weight pulls 3.01 cm from the middle of the straw, inside its 5 cm half-length, so both ends stay on the string. With a fixed angle and straight path the lowest position is the finish.

| Start height (cm) | Cabin clearance at finish (cm) | Flat paper clearance at finish (cm) |
| ----------------- | ------------------------------ | ----------------------------------- |
| 10                | 1.39                           | 2.86                                |
| 18                | 2.03                           | 3.14                                |
| 26                | 3.25                           | 3.88                                |

The scene shows the middle slope with both station flags and the adult hands outside the picture. The static check assumes a taut line and rigid card. It does not test grip, friction, speed, sag, or the effect of tape, glue and drawings on balance.

## 🧰 Supplies and safety

Reuse a clean straw, smooth string, tape and one wall of a cereal box. Print the template on one sheet of white paper. Allow CZK 0–30 for material used and borrow scissors, coloured pencils, a pencil, a glue stick and a ruler. These are planning estimates for household stock.

Use a clear indoor table. Keep the line away from necks, babies and toddlers.[^3] One adult holds both ends, releases them if tangled and stores the string after the activity. Do not tie it across a room.

## 🔬 Checked science

- Down a slope, the component of weight along it increases as the slope steepens. In the model the string stands in for a rigid slope.[^1]
- Sliding friction acts against motion between the straw and the string. The same forces act when someone slides down an inclined playground slide.[^1][^2]
- The cord precautions follow the U.S. Consumer Product Safety Commission's warning about cord strangulation.[^3]

## 📝 Changelog

- **v4.0** — Build the cabin from cereal box card with sloping ends, glued and taped corners and a folded hanger that holds the straw. Add printed sides for the passengers, two build steps and two remedies. Use the flat paper version as the simpler start. Return the prototype check to pending. Set the time to 50–95 minutes.
- **v3.0** — Add a simpler start and a link to *Laundry pulley*. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance. Update the model dimensions. Record a family build with the box-shaped cabin.
- **v2.0** — Build a folded cabin with passenger windows and compare arrivals from marked starting heights.
- **v1.1** — Clarify the friction explanation and reason text, and add checked-science sources.
- **v1.0** — Introduce *Cable car* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: Strings, Cords and Necklaces Can Strangle Infants, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5095.pdf>. "Never tie pacifiers, necklaces, toys, or other items around a child's neck. Never leave cords of any kind near an infant." Fetched 2026-12-20.

[^1]: 6.2 Friction, OpenStax University Physics Volume 1, definition and Example 6.14. <https://openstax.org/books/university-physics-volume-1/pages/6-2-friction>. "Friction is a force that opposes relative motion between systems in contact." Fetched 2026-12-20.

[^2]: Slide Right on by Using an Inclined Plane, TeachEngineering. <https://www.teachengineering.org/lessons/cub_simple_lesson04>. "Wheelchair ramp, sidewalk curb that turns into a ramp for strollers and bicycles, playground slide". Fetched 2026-12-20.
