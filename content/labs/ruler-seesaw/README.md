# ⚖️ Ruler seesaw

Where can one block balance two? A child changes the distance of a stack from a pivot and finds the position of a single counterweight. The paper bridge asks how much a sheet can carry across two supports. Here the loads stay the same and the ruler pivots on one support.

## 🧪 Family trial

1. Work near the middle of a level indoor table. Tape an unsharpened hexagonal pencil flat at both ends, clear of the ruler. Slide the empty ruler across the pencil until it balances. Note the graduation directly over the pencil's axis. It can differ from the 15 cm mark.
2. Use three matching light cubes from one set, each with a 3 cm edge. Keep the same two stacked on the left. Measure to their common centre from the balance mark. Try 3, 4 and 5 cm in turn.
3. Predict the distance of the third cube on the right. Hold the ruler level, move the cube a little and release gently. Move it farther out if the left end drops, closer if the right end drops. Record the first distance that keeps both ends level and clear of the table for three seconds. Compare with the prediction.
4. Stop if anything slips. Remove the blocks, check the tape and balance the empty ruler again before retrying. Never strike or push down on an end. If the stack falls or the ruler bends, try lighter matching cubes. Record a failed trial if balance remains elusive.

Keep small pieces away from children under three, including during cleanup. The [US Consumer Product Safety Commission's toy safety advice](https://www.cpsc.gov/Newsroom/News-Releases/2023/CPSC-Reminds-Early-Holiday-Shoppers-to-Follow-These-Top-Safety-Tips) covers choking hazards to younger siblings. The blunt pencil, low support and slow movements are precautions for this design.

Plan for about 20 minutes with adult help from age seven. Estimated consumables cost under CZK 5 for 10 cm of tape from an existing roll. Reuse or borrow the pencil, blocks and ruler. These are planning estimates, with no purchases or timed family trials recorded.

## 📐 Geometry

The [model](scripts/ruler_seesaw.py) uses the [dimensions in centimetres](dimensions.yaml). The 30 cm scale has a 0.5 cm margin at each end. The ruler is 4 cm wide and 0.35 cm thick. Its underside touches the pencil 0.7 cm above the table. The centred cubes leave 0.5 cm free on each side.

The Blender checks in `make model ruler-seesaw` verified contact between pencil, ruler and cubes, the aligned stack, the positions of all three block centres and the following clearances. Only the middle arrangement remains in the scene.

| Left stack distance (cm) | Right cube distance (cm) | Clearance to right end (cm) |
| -----------------------: | -----------------------: | --------------------------: |
|                        3 |                        6 |                           8 |
|                        4 |                        8 |                           6 |
|                        5 |                       10 |                           4 |

## 💡 Why the distances differ

The [University of Michigan equilibrium exercise](https://structures1.tcaup.umich.edu/recitation/2024/Rec24_Equilibrium_VB.pdf#page=12) balances stacks of weights and measures from the pivot to the centre of each stack. This card uses light cubes and a pencil. With the ruler's centre of mass above the pivot, equal opposing turning effects require twice the distance for half the weight.

The table gives ideal model positions. A pencil has a flat contact surface, so several nearby positions may work. Differences in block mass and placement can also affect the readings. The static scene checks fit only. Motion, physical results, print handling and independent use by a child remain unverified.

## 📝 Changelog

- **v1.0** — Introduce *Ruler seesaw* with Czech and English instructions, printable illustrations and a 3D assembly model.
