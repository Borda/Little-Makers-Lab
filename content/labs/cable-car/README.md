# 🚠 Cable car

Does raising the top station make the cabin travel faster? An adult holds the marked string above an indoor table while the child measures, releases and observes. Allow about 25 minutes for ages 7–12 with help.

## 🧪 Family trial

Use the long edge of the 8 × 5 cm paper for the 8 cm straw. Leave the openings clear. The inside edges of the tape flags mark the stations 5 cm from each end of the 40 cm string. Hold at the same marks without wrapping the string around fingers. Keep the line straight and the finish 8 cm above the table. As the start rises from 10 to 18 to 26 cm, bring the hands closer horizontally to preserve the same 30 cm of sloping line.

Predict a ride for each height. Put the upper end of the straw against the start flag and let go without a push. Record still, slow or fast by eye. Allow ties and note a partial run if the cabin stops short. Repeat uncertain runs. Keep the same cabin, straw, string and grip points throughout. For the lowest-start challenge, lower the start towards the finish height in 1 cm steps.

These are qualitative comparisons. A quick run over 22 cm is too short for a useful hand-timed speed on this card. Test whether children can distinguish the rides and whether the string sags or the straw catches. No physical or child trial has been recorded.

## 📐 Model

The [Blender assembly](scripts/cable_car.py) uses the [dimensions in centimetres](dimensions.yaml). The 8 cm sleeve leaves 22 cm of travel between the marks. The example 0.2 cm cord touches the top of the 0.5 cm bore with 0.30 cm of space beneath it. The model checks both end positions for each slope. The bottom corner of the paper at the finish clears the table by 2.86 cm, 3.14 cm and 3.88 cm for starts of 10 cm, 18 cm and 26 cm respectively. With a fixed angle and straight path the lowest position occurs at the finish.

Only the middle slope remains in the scene. The opening focuses on the cabin, with hands outside the picture. The static check assumes a taut line and rigid paper. It does not test grip, friction, speed or sag.

## 🧰 Supplies and safety

Reuse a clean straw, scrap paper, smooth string and tape. Allow CZK 0–20 for material used and borrow scissors, coloured pencils and a ruler at no cost. These are planning estimates for household stock. No purchase or retail price check is assumed.

The [US Consumer Product Safety Commission alert on cords](https://www.cpsc.gov/s3fs-public/5095.pdf) describes the risk of strangulation. Keep the line away from necks, babies and toddlers. An adult holds both ends, releases them if tangled and stores the string immediately after the activity. Do not tie it across a room.

## 💡 Background

[TeachEngineering’s inclined plane lesson](https://www.teachengineering.org/lessons/cub_simple_lesson04) explains how slope affects the component of weight along a surface. The card applies this to a straw sliding on string. A steeper line gives gravity a larger pull along the line. Friction can prevent a start.

## 🔬 Checked science

- Friction pushes against the motion, so it slows the cabin.[^1]
- Down a slope, a part of the weight pulls the object along the slope and friction acts against it. On a shallow slope friction can balance that pull, and the cabin stops.[^2] The card simplifies the string and the slide to a plain slope with constant friction.
- Keep long strings away from toddlers and necks: partly supported. The Health Canada checklist names long cords and strings as a toy hazard, and it does not state strangulation for them.[^3]

## 📝 Changelog

- **v1.1** — Clarify the friction explanation and reason text, and add checked-science sources.
- **v1.0** — Introduce *Cable car* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 6.2 Friction, OpenStax University Physics Volume 1. <https://openstax.org/books/university-physics-volume-1/pages/6-2-friction>. "is always in a direction that opposes motion or attempted motion of the systems relative to each other." Fetched 2026-12-15.

[^2]: 6.2 Friction, OpenStax University Physics Volume 1. <https://openstax.org/books/university-physics-volume-1/pages/6-2-friction>. "These forces act in opposite directions, so when they have equal magnitude, the acceleration is zero." Fetched 2026-12-15.

[^3]: Toy safety tips, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html>. "Toys can be recalled for a variety of safety reasons, like small parts, accessible batteries and long cords." (WebFetch only) Fetched 2026-12-15.
