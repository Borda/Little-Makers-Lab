# 🛏️ A bedroom plan to scale

How far can the bed move along the top wall before it covers the desk? Use the same cutout, desk and wall each time. Predict the number of empty squares between the bed and desk, then compare the prediction with each placement. Mark an overlap with a cross. Only the bed moves. Leave the real furniture in place.

## 📐 Scale and geometry

Use a ruler to draw the plan on scrap paper. The card illustrations show the arrangement at a convenient size for reading. At 1:50, divide each real length by 50. The 400 × 200 cm room becomes 8 × 4 cm, the 120 × 60 cm desk becomes 2.4 × 1.2 cm and the 200 × 90 cm bed becomes 4 × 1.8 cm. Draw the row of ten 2 mm squares from the left edge of the desk towards the bed. The whole row measures 2 cm. One square spans 10 cm in the room.

The [Blender model](scripts/room_plan.py) uses the [dimensions](dimensions.yaml) and checks the evaluated bounds, wall alignment, paper contact and horizontal clearance. Running `make model room-plan` gave the following results. The middle position stays in the scene.

| Distance from left wall on paper (cm) | Space on paper (cm) | Space in room (cm) | What to record |
| ------------------------------------- | ------------------- | ------------------ | -------------- |
| 0                                     | 1.6 gap             | 80 gap             | 8 squares      |
| 1                                     | 0.6 gap             | 30 gap             | 3 squares      |
| 2                                     | 0.4 overlap         | 20 overlap         | Cross          |

The desk begins 5.6 cm from the left wall. Subtract the 4 cm bed length to find the last position that fits, 1.6 cm from the left wall. The calculation considers only the two footprints. A real room also needs space to move around, open doors and use the desk.

## ✂️ Family trial

Work seated at an indoor table. An adult supervises cutting and pauses if the paper moves unexpectedly. Ask the child to check the 2 cm strip and line up the long edge of the bed with the top wall. If the count is unclear, check the cutout length and the starting corner. Record the time, the three predictions and results, and where the child needed help. The 25 minutes and ages 8–12 are estimates. Printing, physical cutting accuracy and child trials remain unverified.

Reusing two scraps of paper and borrowing a pencil, millimetre ruler and children's scissors gives an estimated extra cost of CZK 0. No purchases or market prices were checked.

## 📚 Sources

- [Illustrative Mathematics, Scale drawings, lesson summary](https://cms-assets.illustrativemathematics.org/ho1948xmw5yvm6t4zemihcwp5ke9#page=4) explains the common factor for all lengths in a floor plan. The desk matches the [geometry lesson](../../chapters/geometry/langs/en.yaml). The room, bed and three placements are original design choices.
- [Leicestershire Partnership NHS Trust, Let me cut with scissors](https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2) recommends supervision and a good sitting position.

## 🔬 Checked science

- On a scale drawing every length is enlarged or reduced by the same factor, so at 1:50 a 200 cm bed becomes 4 cm and one 2 mm square stands for 10 cm.[^1] The source also says a drawing may leave out details, which is why the plan ignores doors, bed height and walking room.
- A child with scissors needs an adult watching all the time.[^2]
- Sitting well at a table helps a child control the scissors.[^3]

## 📝 Changelog

- **v1.1** — Replace the scissor source and add checked scale and scissor sources.
- **v1.0** — Reuse shared 3D helpers for length checks and bounding-box measurements after modifiers.
- **v1.0** — Introduce *A bedroom plan* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Lesson 4 Summary, Scale Drawings, Illustrative Mathematics. <https://cms-assets.illustrativemathematics.org/ho1948xmw5yvm6t4zemihcwp5ke9#page=4>. "Lengths on the drawing are enlarged or reduced by the same scale factor." Fetched 2026-12-15.

[^2]: Let me cut with scissors, Leicestershire Partnership NHS Trust. <https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2>. "Children with scissors should be supervised at all times." Fetched 2026-12-15.

[^3]: Let me cut with scissors, Leicestershire Partnership NHS Trust. <https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=3>. "Sitting well at a table and propping elbows onto the table can help with controlling scissors." Fetched 2026-12-15.
