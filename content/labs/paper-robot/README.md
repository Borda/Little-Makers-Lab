# 🤖 Lost paper robot

Which second command gets the paper robot to its star? In the [grid algorithm](../grid-algorithm/README.md), children compare turns on different working routes. Here, they isolate the first failing command and try one replacement at a time. Allow about 20 minutes for ages 7–12. The timing and age range are estimates.

## 🧪 Family trial

Copy the [map and command rows](drawings/commands.svg). Sit side by side at a clear indoor table so both players read directions the same way. Read each row from left to right, translating the token one square at a time without rotating it. Stop before entering the cross or leaving the board. If the paper shifts, reset the affected parts and restart that row.

Start at the lower-left circle every time. Keep the map and cards one, three and four fixed. From the middle-left square, row 1 points to the cross and row 2 points off the board. Row 3 points to the top-left square and the two final commands reach the top-right star. Record cross, edge or star for each trial. The first two runs stop at the same legal square for different reasons.

## 📐 Geometry

The [model](scripts/paper_robot.py) reads [centimetres](dimensions.yaml). The 17 cm sheet holds a 3 × 3 grid with 5 cm spacing. The 4 × 4 cm robot card sits on the sheet and all six command cards clear the sheet and each other. In the static fit check, the robot cleared the nearest ink edge by at least 0.430 cm on every legal square visited. The first two routes stopped at command 2 at the same legal square. The third finished at the star after four commands. Family play and print proofs remain pending.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with paper scraps, a borrowed ruler and a dark marker or pencil. The adult can help copy the map at an indoor table. Paper colours in the artwork make the pieces easy to spot, and the symbols carry their meaning.

[Teach Computing’s Robot algorithms unit](https://teachcomputing.org/curriculum/key-stage-1/programming-a-robot-algorithms) includes predicting and debugging instruction sequences. This card uses a paper token and sets one fault on a fixed map so the effects of three choices for the same command can be compared.

## 🔬 Checked science

- Fixing the commands is called debugging: finding and correcting errors in a program.[^1]
- A row of commands run in order is an algorithm, a set of ordered steps a person can follow.[^2]
- Predicting what a sequence of commands does, then debugging it, is taught as primary computing.[^3]

## 📝 Changelog

- **v2.0** — Replace the Improve idea with a path-counting challenge and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Lost paper robot* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Primary computing glossary, Teach Computing (National Centre for Computing Education). <https://teachcomputing.org/primary-computing-glossary>. "The process of finding and correcting errors in a program." Fetched 2026-12-15.

[^2]: Primary computing glossary, Teach Computing (National Centre for Computing Education). <https://teachcomputing.org/primary-computing-glossary>. "A precise set of ordered steps that can be followed by a human and implemented on a computer to achieve a task." Fetched 2026-12-15.

[^3]: Programming A: Robot algorithms, Teach Computing (National Centre for Computing Education). <https://teachcomputing.org/curriculum/key-stage-1/programming-a-robot-algorithms>. "the use of logical reasoning to predict outcomes." Fetched 2026-12-15.
