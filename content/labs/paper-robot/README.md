# 🤖 Lost paper robot

Which second command gets the paper robot to its star? In the [grid algorithm](../grid-algorithm/README.md), children compare turns on different working routes. Here, they isolate the first failing command and try one replacement at a time. Allow about 25–50 minutes for ages 7–12. The timing and age range are estimates.

## 🧪 Family trial

Copy the map with 6 cm squares from the [building pictures](drawings/build-1.svg) and take the three rows from the [command rows](drawings/commands.svg). Sit side by side at a clear indoor table so both players read directions the same way. Draw the robot's face, six arrows and a second cross on a 16 × 8 cm sheet ruled into eight 4 × 4 cm squares, then cut them apart. The cross card waits for the challenge for ages 10–12. Read each row from left to right, sliding the robot one square at a time without rotating it. Stop before entering the cross or leaving the board. If the paper shifts, reset the affected parts and restart that row.

The robot is a figure that stands on the map. The child presses a toilet roll flat, cuts it across the middle and makes one half round again. It stands on a 5 × 5 cm foot of thin card, such as the side of a tea box. Four 4 cm pieces of paper tape run from the roll over the edges and under the foot, one on each side, and two more hold the face card on the front. Tape needs no drying time and the whole build is the child's own work. Half a roll is used instead of a whole one for two reasons. It is as low as its foot is wide, so it tips less easily when it is pushed, and it hides less of the next square. Push low down at the foot. For a quick start without the roll, lay the face card flat on the map and slide that. The second half of the roll can make a robot for a friend.

Start at the lower-left circle every time. Keep the map and cards one, three and four fixed. From the middle-left square, row 1 points to the cross and row 2 points off the board. Row 3 points to the top-left square and the two final commands reach the top-right star. Record cross, edge or star for each trial. The first two runs stop at the same legal square for different reasons. In the challenge for ages 7–9, those runs are one square long and the third is four. In the challenge for ages 10–12, the cross card on any empty square of the route of row 3 still leaves the route right, right, up, up, which the six arrows can build.

## 📐 Geometry

The [model](scripts/paper_robot.py) reads [centimetres](dimensions.yaml). The 20 cm sheet holds a 3 × 3 grid with 6 cm spacing and fits on A4. The 5 × 5 cm robot foot sits on the sheet and all six command cards clear the sheet and each other. In the static fit check, the robot cleared the nearest ink edge by at least 0.430 cm on every legal square visited. The first two routes stopped at command 2 at the same legal square. The third finished at the star after four commands. The half roll stands inside the foot for every assumed roll width of 4–5 cm. It leaves 0.50 cm of foot on each side of a 4 cm roll and none beside a 5 cm roll, where the tape goes straight down over the edge. The robot is 5.05 cm tall. The tape under the foot and the creases left by pressing the roll flat are not modelled. How firmly the robot stands, how it slides on its tape, family play and print proofs remain pending.

## 🧻 Big robot on feet

An optional printable page, *Velký robot na nohách* (*Big robot on feet*), builds a 13 cm robot from a whole roll for a larger map. It follows the same command cards. An adult cuts two joined cups out of an egg carton. The child turns them over, tapes a toilet roll on top across both domes and draws a face. This robot is too wide for the 6 cm squares, so the child tapes four A4 sheets two by two and draws the same map with 12 cm squares. The circle, cross and star sit in the same squares as on the card. The child lays out the same row of cards and lifts the robot one square per card. The last picture shows the large map at an angle, row 1 with its second card framed and the two spare cards. Both robots start each row on the circle. The robot is never turned, so its face always looks at the child and every arrow keeps its meaning on the map. The child then compares the end square on the large map with the end recorded for the paper robot. The page names no result. The adult box covers cutting the cups, and the footer link *Robot* leads to the page.

The [model](scripts/paper_robot.py) builds the large map and the robot for the narrowest and widest roll and cups. It walks every row with the same code as the small robot and hides both from the opening render.

| Check                                           | 4 cm roll, 4 cm cups     | 4 cm roll, 5 cm cups     | 5 cm roll, 4 cm cups     | 5 cm roll, 5 cm cups     |
| ----------------------------------------------- | ------------------------ | ------------------------ | ------------------------ | ------------------------ |
| Height above the map (cm)                       | 13.000                   | 13.000                   | 13.000                   | 13.000                   |
| Footprint, width × depth (cm)                   | 8.00 × 4.00              | 10.00 × 5.00             | 8.00 × 5.00              | 10.00 × 5.00             |
| Roll rim inside the edge of each cup floor (cm) | 1.30                     | 1.30                     | 0.80                     | 1.80                     |
| Smallest gap to a line on the large map (cm)    | 1.930                    | 0.930                    | 1.930                    | 0.930                    |
| End square with second command R / L / U        | (0, 1) / (0, 1) / (2, 2) | (0, 1) / (0, 1) / (2, 2) | (0, 1) / (0, 1) / (2, 2) | (0, 1) / (0, 1) / (2, 2) |

The two cups touch at the joined rim and the roll stands centred over that joint, so its rim lands on the flat floor of each cup. The cards are the same, so the robot ends on the same squares as the small robot by construction: rows 1 and 2 stop at command 2 on the middle-left square, and row 3 reaches the star. The model checks that the robot fits inside every square it enters on the way. Four A4 sheets give 42 × 59.4 cm, which holds the 36 cm grid. Even the narrowest pair of feet is 8 cm wide, more than the 5.86 cm between the lines of a 6 cm square, so the robot cannot share the small map.

The 4–5 cm roll and cup widths, the 3 cm cup height and the 0.7 cm narrowing from rim to floor are design assumptions, not measurements of local rolls and cartons. The flat carton rim round the cups and the tape are not modelled. The robot is 13 cm tall on feet only 4–5 cm deep, so it can tip forwards or backwards if it is slid instead of lifted. The roll, carton and paper are reused, and a few strips of household tape are the only addition. Physical, picture-sequence and child trials of the page are pending.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with paper scraps, a used toilet roll, a piece of packaging card, household tape, a borrowed ruler, scissors and a pencil or dark marker. One A4 sheet is enough for the map and the cards. The artwork colours the pieces to make them easy to spot. Plain paper works, because the symbols carry the meaning.

[Teach Computing’s Robot algorithms unit](https://teachcomputing.org/curriculum/key-stage-1/programming-a-robot-algorithms) asks children to predict outcomes by logical reasoning.[^3] This card uses a paper robot and sets one fault on a fixed map so the effects of three choices for the same command can be compared.

## 🔬 Checked science

- Fixing the commands is called debugging: finding and correcting errors in a program.[^1]
- A row of commands run in order is an algorithm, a set of ordered steps a person can follow.[^2]
- Predicting an outcome by logical reasoning is part of primary computing.[^3]

## 📝 Changelog

- **v6.0** — Make the robot a standing figure from half a toilet roll on a card foot. Enlarge the squares to 6 cm instead of 5 cm and set the time to 25–50 minutes. Rename the optional page *Big robot on feet*. Redraw the opening and the building pictures.
- **v5.0** — Add a simpler start and a link to *Backtracking maze*. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v4.0** — Add family play and discovery tasks to *Lost paper robot* and revise the trial instructions.
- **v3.0** — Add an optional household-parts build, *Toilet-roll robot*, with numbered pictures, adult marks and a print-size check, and update the adult help.
- **v2.0** — Replace the Improve idea with a path-counting challenge and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Lost paper robot* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: Programming A: Robot algorithms, Teach Computing (National Centre for Computing Education). <https://teachcomputing.org/curriculum/key-stage-1/programming-a-robot-algorithms>. "the use of logical reasoning to predict outcomes." Fetched 2026-12-15.

[^1]: Primary computing glossary, Teach Computing (National Centre for Computing Education). <https://teachcomputing.org/primary-computing-glossary>. "The process of finding and correcting errors in a program." Fetched 2026-12-15.

[^2]: Primary computing glossary, Teach Computing (National Centre for Computing Education). <https://teachcomputing.org/primary-computing-glossary>. "A precise set of ordered steps that can be followed by a human and implemented on a computer to achieve a task." Fetched 2026-12-15.
