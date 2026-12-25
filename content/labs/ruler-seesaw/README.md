# ⚖️ Ruler seesaw

Where can one block balance two? A child changes the distance of a stack from a pivot and finds the position of a single counterweight. The paper bridge asks how much a sheet can carry across two supports. Here the loads stay the same and the ruler pivots on one support.

## 🧪 Family trial

1. Stick a 3 cm strip of tape along the bottom edge of two of the three cubes and draw a line at 1.5 cm. The line shows the cube's centre against the scale. Work near the middle of a level indoor table. Tape an unsharpened hexagonal pencil flat at both ends with 5 cm strips, clear of the ruler.
2. Slide the empty ruler across the pencil until both ends clear the table. Stick the last 3 cm strip on it above the pencil and draw a line over the pencil's axis. The line can differ from the 15 cm mark. Count every distance from it.
3. Use three matching wooden cubes from one set, each with a 3 cm edge. Keep the same two stacked on the left, the marked one below. Measure from the line to their common centre. Try 3, 4 and 5 cm in turn.
4. Predict the distance of the other marked cube, then start it 3 cm to the right. Move it in steps of half a centimetre and release the ruler gently. Move it farther out if the left end drops, closer if the right end drops. Several neighbouring places can keep both ends clear of the table for three seconds. Record the middle one and compare it with the prediction.
5. Stop if anything slips. Remove the blocks and put the line back above the pencil before retrying. Never strike or push down on an end. If the ruler bends, try lighter matching cubes. Record a failed trial if balance remains elusive.

The child does every step. An adult only watches that nobody presses on the ruler and that small siblings stay away. The construction pages split the build into six stages and show two likely faults, a line that has left the pencil and a fallen upper cube.

Keep small pieces away from children under three, including during cleanup. The [US Consumer Product Safety Commission's toy safety advice](https://www.cpsc.gov/Newsroom/News-Releases/2023/CPSC-Reminds-Early-Holiday-Shoppers-to-Follow-These-Top-Safety-Tips) covers choking hazards to younger siblings. The blunt pencil, low support and slow movements are precautions for this design.

Plan for about 20 minutes from age seven. Estimated consumables cost under CZK 5 for 19 cm of tape from an existing roll. Reuse or borrow the pencil, blocks, ruler and marker. These are planning estimates, with no purchases or timed family trials recorded.

## 📐 Geometry

The [model](scripts/ruler_seesaw.py) uses the [dimensions in centimetres](dimensions.yaml). The 30 cm scale has a 0.5 cm margin at each end. The ruler is 4 cm wide and 0.35 cm thick. Its underside touches the pencil 0.7 cm above the table. The centred cubes leave 0.5 cm free on each side.

The Blender checks in `make model ruler-seesaw` verified contact between pencil, ruler and cubes, the aligned stack, the positions of all three block centres and the following clearances. After the checks the scene shows how a trial starts. The stack holds the left end on the table and the single cube still waits beside the ruler, so the opening picture does not give the answer away.

| Left stack distance (cm) | Right cube distance (cm) | Clearance to right end (cm) |
| -----------------------: | -----------------------: | --------------------------: |
|                        3 |                        6 |                           8 |
|                        4 |                        8 |                           6 |
|                        5 |                       10 |                           4 |

## 💡 Why the distances differ

The [OpenStax seesaw example, Figure 9.8](https://openstax.org/books/college-physics-2e/pages/9-2-the-second-condition-for-equilibrium) shows why the lighter child sits farther from the pivot to balance the heavier child. This card uses wooden cubes and a pencil. With the ruler's centre of mass above the pivot, equal opposing turning effects require twice the distance for half the weight.

The table gives ideal model positions. A pencil has a flat contact surface, so several nearby positions may work. The flat is about 0.4 cm wide. With an assumed 15 g per cube and 30 g for the ruler, the single cube could sit up to about 1 cm on either side of the ideal place. The first level place would then read too short, so the card asks for the middle one. Very light cubes widen this band, so the card asks for wooden ones. These are estimates, not measurements. Differences in block mass and placement can also affect the readings. The static scene checks fit only. Motion, physical results, print handling and independent use by a child remain unverified.

## 🔬 Checked science

- A block placed farther from the pivot turns the ruler harder, because the turning effect grows with the distance from the pivot.[^1]
- The ruler stays level when the turning effects on both sides cancel, so one block balances two at about twice the distance.[^2] The “twice as far” value is the ideal case. The ruler’s own weight and the flat contact with the pencil shift it a little, as the card admits.
- A door pushed close to its hinges is hard to open.[^3] The card asks for a push at the handle and in the middle, away from the hinges, where fingers could be trapped.
- Small blocks and parts are a choking hazard for children under three.[^4]

## 📝 Changelog

- **v3.1** — Clarify step 3.
- **v3.0** — Add a simpler start and a link to *Coat hanger scales*. Redraw the illustrations in the shared style. Add a picture guide of 6 steps and troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Ruler seesaw* and revise the trial instructions.
- **v1.1** — Cite OpenStax on torque and balance.
- **v1.1** — Add a tape line marking the pivot, a third tape strip and checked-science sources.
- **v1.0** — Introduce *Ruler seesaw* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.2 The Second Condition for Equilibrium, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/9-2-the-second-condition-for-equilibrium>. "Also, the magnitude of the torque is greater when the lever arm is longer." Fetched 2026-12-15.

[^2]: 9.2 The Second Condition for Equilibrium, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/9-2-the-second-condition-for-equilibrium>. "Now, the second condition necessary to achieve equilibrium is that the net external torque on a system must be zero." Fetched 2026-12-15.

[^3]: 9.2 The Second Condition for Equilibrium, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/9-2-the-second-condition-for-equilibrium>. "If you apply your force too close to the hinges, the door will open slowly, if at all." Fetched 2026-12-15.

[^4]: Small Parts for Toys and Children’s Products, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-For-Toys-And-Childrens-Products>. "that present a choking, aspiration, or ingestion hazard because of small parts are banned hazardous substances" Fetched 2026-12-15.
