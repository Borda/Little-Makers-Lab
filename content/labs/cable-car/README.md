# 🚠 Cable car

At which start height do the passengers reach the other station? One adult holds the marked string above an indoor table while the child measures, releases and observes. Allow about 30 minutes for ages 7–12 with help.

## 🧪 Family trial

Print the net at 100% and check both sides of the calibration square before cutting. Draw passengers in the windows and name the stations. Fold and tape the 8 × 4 × 4 cm box before the first release. Centre the 8 cm straw on the roof so 1 cm extends beyond each end. Keep the openings clear. For a quicker setup, tape the straw along the long edge of an 8 × 5 cm paper rectangle. Use the same cabin for a complete series.

The inside edges of the tape flags mark the stations 5 cm from each end of the 40 cm string. Hold at the same marks without wrapping the string around fingers. Keep the line straight and the finish 8 cm above the table. As the start rises from 10 to 18 to 26 cm, bring the hands closer horizontally to preserve the same 30 cm of sloping line. Before the series, slide the cabin gently by hand between the flags to check whether it hangs straight, rubs, touches the table or catches. Stop if a joint opens.

Predict how far each ride goes. Set the upper end of the straw against the start flag and let go without a push. Record where it stops, allowing ties. Slide it back to reset. A younger helper can announce the station when the cabin reaches it. With another child, swap who releases and who announces. For the lowest-start challenge, keep the finish fixed and change the start in 1 cm steps. Compare how often the cabin reaches the finish with repeated releases from the same height.

A family follow-up can compare the folded and flat routes as two separate series. Record each child's own choice, whether they ask to try again, what catches or needs help and what they point to when explaining the result. Balance, repeatability, visibility at the table and child play are pending.

A family built the cable car with a box-shaped cabin and it ran. The box is now the cabin on the printed pages. No distances were recorded.

## 📐 Model

The [Blender assembly](scripts/cable_car.py) uses the [dimensions in centimetres](dimensions.yaml). The 10 cm sleeve gives a 20 cm stroke between the 30 cm station marks. The example 0.2 cm cord touches the top of the 0.5 cm bore with 0.30 cm of space beneath it. The model puts the equally weighted paper faces symmetrically below the sleeve and checks attachment and clearance at both ends of all three runs. With a fixed angle and straight path the lowest position is the finish.

| Start height (cm) | Folded cabin clearance at finish (cm) | Flat cabin clearance at finish (cm) |
| ----------------- | ------------------------------------- | ----------------------------------- |
| 10                | 3.63                                  | 2.86                                |
| 18                | 4.14                                  | 3.14                                |
| 26                | 5.04                                  | 3.88                                |

Only the middle slope and the folded cabin remain in the scene. The opening focuses on the cabin, with adult hands outside the picture. The static check assumes a taut line and rigid paper. It does not test grip, friction, speed, sag, or the effect of tape and decoration on balance.

## 🧰 Supplies and safety

Reuse a clean straw, smooth string, tape and one sheet of white printer paper. Allow CZK 0–20 for material used and borrow scissors, coloured pencils and a ruler. These are planning estimates for household stock.

Use a clear indoor table. Keep the line away from necks, babies and toddlers.[^3] One adult holds both ends, releases them if tangled and stores the string after the activity. Do not tie it across a room.

## 🔬 Checked science

- Down a slope, the component of weight along it increases as the slope steepens. In the model the string stands in for a rigid slope.[^1]
- Sliding friction acts against motion between the straw and the string. The same forces act when someone slides down an inclined playground slide.[^1][^2]
- The cord precautions follow the U.S. Consumer Product Safety Commission's warning about cord strangulation.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Laundry pulley*. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance. Update the model dimensions. Record a family build with the box-shaped cabin.
- **v2.0** — Build a folded cabin with passenger windows and compare arrivals from marked starting heights.
- **v1.1** — Clarify the friction explanation and reason text, and add checked-science sources.
- **v1.0** — Introduce *Cable car* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: Strings, Cords and Necklaces Can Strangle Infants, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5095.pdf>. "Never tie pacifiers, necklaces, toys, or other items around a child's neck. Never leave cords of any kind near an infant." Fetched 2026-12-20.

[^1]: 6.2 Friction, OpenStax University Physics Volume 1, definition and Example 6.14. <https://openstax.org/books/university-physics-volume-1/pages/6-2-friction>. "Friction is a force that opposes relative motion between systems in contact." Fetched 2026-12-20.

[^2]: Slide Right on by Using an Inclined Plane, TeachEngineering. <https://www.teachengineering.org/lessons/cub_simple_lesson04>. "Wheelchair ramp, sidewalk curb that turns into a ramp for strollers and bicycles, playground slide". Fetched 2026-12-20.
