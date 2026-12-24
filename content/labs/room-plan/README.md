# 🛏️ A bedroom plan to scale

How far can the bed move along the top wall before it covers the desk? Use the same cutout, desk and wall each time. Predict the number of free squares between the bed and the desk, then compare the prediction with each placement. Mark an overlap with a cross. Only the paper bed moves. Leave the real furniture in place.

## 📐 Scale and geometry

Draw on A4 squared paper with 5 mm squares, so the child counts whole squares and follows printed lines. At 1:20, one square spans 10 cm in the room. The 400 × 200 cm room becomes 20 × 10 cm, the 120 × 60 cm desk becomes 6 × 3 cm and the 200 × 80 cm bed becomes 10 × 4 cm. The bed is cut from the bottom right corner of the same sheet with two straight cuts.

The [Blender model](scripts/room_plan.py) uses the [dimensions](dimensions.yaml) and checks the evaluated bounds, wall alignment, paper contact and horizontal clearance. Running `make model room-plan` gave the following results. The opening scene shows the bed waiting in the middle of the room, away from the tested wall, so it does not give the answer away.

| Distance from left wall on paper (cm) | Space on paper (cm) | Space in room (cm) | What to record |
| ------------------------------------- | ------------------- | ------------------ | -------------- |
| 0                                     | 4 gap               | 80 gap             | 8 squares      |
| 2.5                                   | 1.5 gap             | 30 gap             | 3 squares      |
| 5                                     | 1 overlap           | 20 overlap         | Cross          |

The desk begins 14 cm from the left wall. Subtract the 10 cm bed length to find the last position that fits, 4 cm or 8 squares from the left wall. A bed turned upright against the left wall is 8 squares wide and leaves 20 squares, 12 more than before. Its 20 squares of length just fit the depth of the room. The calculation considers only the footprints. A real room also needs space to move around, open doors and use the desk.

## ✂️ Family trial

Work seated at an indoor table. An adult supervises cutting and pauses if the paper slips. Ask the child to line up the long side of the bed with the top wall. If the count is unclear, check the cutout length and the starting corner. Record the time, the three predictions and results, and where the child needed help. The 30 minutes and ages 7–12 are estimates. Printing, physical cutting accuracy and child trials remain unverified.

One sheet of squared paper and a borrowed pencil, coloured pencil, ruler and children's scissors give an estimated extra cost of CZK 0. No purchases or market prices were checked.

## 📚 Sources

- [Illustrative Mathematics, Scale drawings, lesson summary](https://cms-assets.illustrativemathematics.org/ho1948xmw5yvm6t4zemihcwp5ke9#page=4) explains the common factor for all lengths in a floor plan. The room, bed and three placements are original design choices.
- Supervise cutting with the child seated well.

## 🔬 Checked science

- On a scale drawing every length is reduced by the same factor, so at 1:20 a 200 cm bed becomes 10 cm and one 5 mm square stands for 10 cm.[^1] The source also says a drawing may leave out details, which is why the plan ignores doors, bed height and walking room.
- A town map is reduced in the same way as the room plan.[^1]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Which well is closest?*. Set the suggested age to 7–12 instead of 8–12. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Room and furniture at 1 : 50* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *A bedroom plan* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Replace the scissor source and add checked scale and scissor sources.
- **v1.0** — Reuse shared 3D helpers for length checks and bounding-box measurements after modifiers.
- **v1.0** — Introduce *A bedroom plan* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Lesson 4 Summary, Scale Drawings, Illustrative Mathematics. <https://cms-assets.illustrativemathematics.org/ho1948xmw5yvm6t4zemihcwp5ke9#page=4>. "Lengths on the drawing are enlarged or reduced by the same scale factor." Fetched 2026-12-23.
