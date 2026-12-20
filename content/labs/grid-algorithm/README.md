# 🗺️ Algorithm on a square grid

Can two routes to the same treasure take the same number of steps but have different numbers of turns? Arrange four arrow cards and test them alone or ask a friend to follow the instructions while you count changes of direction. Unlike *Lost paper robot*, all three sequences reach the treasure. Compare their turns. Allow about 20 minutes for ages 7–12. The timing and age range are estimates.

## 🧪 Family trial

1. Sit side by side at a clear indoor table so that up and right mean the same thing to both players. Draw nine 5 × 5 cm squares in three rows. Mark the top right square with an X. Start the block in the bottom left square.
2. Make two right arrows and two up arrows on separate scraps. Copy the first [row of cards](drawings/routes.svg). Predict the number of turns before moving the block.
3. Read left to right. Each arrow moves the block one square in the direction shown on the page. The first arrow sets the direction. Each subsequent arrow that differs from its predecessor counts as one turn. Pause if the cards move and restore the row from the picture before restarting.
4. Record the destination and the count beside the prediction. Return the same block to the same start, change only the order of the four cards and repeat for each remaining row.

Every row moves two squares right and two up in four steps. The first row changes direction once, the second twice and the third three times. Reversing the card order preserves the number of turns because the same adjacent pairs are compared in reverse. Keep the arrows pointing in their original directions when swapping positions.

## 📐 Geometry

The [model](scripts/grid_algorithm.py) uses the [dimensions in centimetres](dimensions.yaml). The 17 cm square sheet carries a 15 cm grid with lines 0.15 cm wide. The 4 cm block rested on the sheet and the four loose cards rested separately on the table. At every stop on the three routes, the centred block cleared the nearest ink edge by at least 0.425 cm. That is half the spare centimetre in a square less half the line width. The 4 cm card size and paper thickness are illustrative.

The saved scene shows the first row at the start. Only static geometry has been checked. A print trial and a child trial are pending. Check whether both players agree on orientation and whether the observer counts the first move as a turn by mistake.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with scrap paper, a borrowed ruler and marker or pencil, and a 4 cm toy block. No retail purchase is required for this estimate. Use age-appropriate toys and keep loose small parts away from children under three, following [CPSC toy guidance](https://www.cpsc.gov/id/Safety-Education/Toys).

[Teach Computing’s Same but different lesson](https://teachcomputing.org/curriculum/key-stage-1/programming-a-robot-algorithms/same-but-different) compares different orders of the same commands. This version uses a partner and a block, fixes the directions to the page and compares turn counts while keeping the destination constant.

## 🔬 Checked science

- An algorithm gives an ordered set of actions. The same arrow cards can yield different paths when rearranged. A programmed floor robot follows an ordered list in the same way.[^grid-sequence] For the printed rows, adding two moves right and two up gives the same final square, while counting adjacent arrows that differ gives 1, 2 and 3 turns.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Algorithm on a square grid* and revise the trial instructions.
- **v1.1** — Clarify the starting square, arrow order and how to count turns along each route.
- **v1.0** — Introduce *Algorithm on a square grid* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^grid-sequence]: Same but different, National Centre for Computing Education. <https://teachcomputing.org/curriculum/key-stage-1/programming-a-robot-algorithms/same-but-different>. "They will create sequences using the same instructions in different orders." Fetched 2026-12-20.
