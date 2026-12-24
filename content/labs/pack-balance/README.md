# 🧪 Backpack lever

## 🔍 Trial design

Move one block along a paper backpack and count the blocks that lift it from a fixed place on the other side. Each half of a 30 cm ruler carries an equal 12 × 3 cm paper strip, so the empty lever is easy to balance and nothing hides the marks. A round marker about 15 mm thick lifts the free end by about 3 cm, which a child can see clearly.

The stack stands at 4 cm, not at 3 cm. Loads at 3, 6 and 9 cm then need a little more than 0, 1 and 2 blocks, so the first lift falls clearly at a whole block. A stack at 3 cm would balance exactly and leave the count to chance. The same check covers both challenges, two blocks at 3 cm and a stack at 7 cm.

The model shows only the turning effect. It does not measure posture or prescribe how to pack a backpack. Estimated consumables CZK 0–30. Blocks, marker and ruler are borrowed. Identical coins replace blocks and a glue stick replaces the marker.

## 🔬 Checked science

- The same force turns a lever more strongly when it pushes at a right angle farther from the pivot. This is why a door opens more easily when pushed farther from its hinges.[^1] In the model the marker is the pivot at the pack’s back.

## 📐 Geometry

Run `make model pack-balance` from the repository root. The model checks that the loads at 3, 6 and 9 cm and the stacks at 4 and 7 cm stay on their strips, that the pack end rests on the table and that every count is clear. It includes the lean of a tall stack on the tilted ruler and assumes equal blocks and a balanced empty lever.

## 🖨️ Czech proof

Checked the standalone illustrated and vector A4 pages in `build/labs/cs/pack-balance.pdf` and `build/labs/vector/cs/pack-balance.pdf`. English was checked against the Czech source. Physical trials, printing and child trials remain pending.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Boot sole pattern*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Backpack lever* and revise the trial instructions.
- **v1.1** — Balance the empty lever and count blocks at first lift while changing only the load position.
- **v1.0** — Split drawing sources onto one element per line. Rendered artwork is unchanged.
- **v1.0** — Introduce *Backpack lever* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 1, 10.6 Torque, OpenStax, Figure 10.31. <https://openstax.org/books/university-physics-volume-1/pages/10-6-torque>. "The same force as in (a) produces a smaller counterclockwise torque when applied at a smaller distance from the hinges." Fetched 2026-12-20.
