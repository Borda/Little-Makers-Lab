# 🗺️ Algorithm on a square grid

Can routes made from the same four arrows have different numbers of turns? Arrange four arrow cards in three orders, move a block along each route and count its changes of direction. Unlike *Lost paper robot*, where one wrong command has to be found, every row here reaches the treasure and only the turns differ. Allow about 20 minutes for ages 7–12: about 10 for the map and cards and 10 for the guesses and three routes. The timing and age range are estimates.

## 🧪 Family trial

1. Draw a 15 × 15 cm square on paper, mark 5 and 10 cm on every side and join the opposite marks. Draw a cross in the top right square.
2. Draw four 4 × 4 cm squares on paper. Draw two right arrows and two up arrows, then cut the squares apart. Children aged 7 cut thin paper alone.
3. Write a guess for each row before the first run. Put the block in the bottom left square and lay out [row A](drawings/routes.svg). Keep every arrow pointing as drawn, because a card turned by hand gives a different command.
4. Read from left to right. Each arrow moves the block one square. The first move only sets the direction. Each later arrow that differs from the one before it counts as one turn. Write the finish and the count beside the guess, return the block to the start and repeat with rows B and C.

Two players sit side by side so that up and right mean the same to both.

Every row moves the block two squares right and two up in four steps. Row A turns once, row B twice and row C three times. The pond in the middle square of the last challenge lies on rows B and C. Row A and its mirror route, up, up, right, right, go around it. Results stay off the printed page so that the child finds them.

## 📐 Geometry

The [model](scripts/grid_algorithm.py) uses the [dimensions in centimetres](dimensions.yaml). The 17 cm square sheet carries a 15 cm grid with lines 0.15 cm wide. The 4 cm block rested on the sheet and the four loose cards rested separately on the table. At every stop on the three routes, the centred block cleared the nearest ink edge by at least 0.425 cm. That is half the spare centimetre in a square less half the line width. A smaller block or toy also fits. Four 4 cm cards need a strip of 16 × 4 cm, and the listed 16 × 8 cm sheet leaves a scrap for the pond.

The saved scene shows row A at the start. Only static geometry has been checked. A print trial and a child trial are pending. Check whether both players agree on orientation and whether the child counts the first move as a turn by mistake.

## 🧰 Supplies

The estimated extra cost is CZK 0 with scrap paper, a borrowed ruler, scissors, a marker or pencil and a toy block. No retail purchase is required for this estimate.

## 🔬 Checked science

- The order of the same instructions changes the outcome.[^grid-sequence] Here, two moves right and two up always give the same final square, while counting the neighbouring arrows that differ gives 1, 2 and 3 turns.
- A floor robot follows a programmed sequence.[^grid-robot]

## 📝 Changelog

- **v3.1** — Clarify step 3. Correct the English wording of the explanation.
- **v3.0** — Add a simpler start and a link to *Lost paper robot*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Algorithm on a square grid* and revise the trial instructions.
- **v1.1** — Clarify the starting square, arrow order and how to count turns along each route.
- **v1.0** — Introduce *Algorithm on a square grid* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^grid-sequence]: Same but different, National Centre for Computing Education. <https://teachcomputing.org/curriculum/key-stage-1/programming-a-robot-algorithms/same-but-different>. "They will create sequences using the same instructions in different orders. They will then test these sequences to see how the different orders affect the outcome." Fetched 2026-12-24.

[^grid-robot]: Same but different, National Centre for Computing Education. <https://teachcomputing.org/curriculum/key-stage-1/programming-a-robot-algorithms/same-but-different>. "I can use an algorithm to program a sequence on a floor robot". Fetched 2026-12-24.
