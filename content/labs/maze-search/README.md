# 🧭 Backtracking maze

Mark the ends of each explored corridor and compare three turn orders on the same loop-free map. Count every move between adjacent points, in either direction. A move back to the last junction with an untried branch is a step in depth-first search. Choosing another direction first can change the number of moves to the same goal. [Cornell CS 2110, Graph Traversals](https://courses.cs.cornell.edu/cs2110/2026fa/lectures/lec22/)

## 📐 Geometry

The board holds 10 points and nine 3 cm corridors, connected without loops. The 1.65 cm counter fits at every point with at least 0.375 cm paper margin. The unblocked direct path is four moves. The three guided orders total 10, 4 and 14 moves in the drawn map including retraced edges. Completion time and ease for children need a family trial.

## 🧰 Materials

Use one sheet of paper, a pencil, eraser, ruler and toy counter. Estimated cost of consumed supplies is below CZK 5. Work on a clear table so play can pause without losing the last position.

## 🔬 Checked science

- In depth-first search you go back to the most recent choice point and try another path after a dead end.[^1]
- Keeping a record of the places already visited stops you from looping around.[^2] The source marks vertices in a graph; the paper maze marks both ends of each stretch.
- A different order of choices can lead to many more steps before the goal is reached.[^3]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Backtracking maze* and revise the trial instructions.
- **v1.2** — Clarify route priorities, backtracking and step counting, and add a worked start.
- **v1.1** — Add a walkthrough drawing and a junction rule for trying directions, with checked-science sources.
- **v1.0** — Introduce *Backtracking maze* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: CS 2110 Graph Traversals, Cornell University. <https://courses.cs.cornell.edu/cs2110/2026fa/lectures/lec22/>. "we backtrack to the most recent decision point, revise our choice, and explore an alternate path." Fetched 2026-12-15.

[^2]: CS 2110 Graph Traversals, Cornell University. <https://courses.cs.cornell.edu/cs2110/2026fa/lectures/lec22/>. "keep track of the vertices that we have already discovered so that we do not get caught looping." Fetched 2026-12-15.

[^3]: CS 2110 Graph Traversals, Cornell University. <https://courses.cs.cornell.edu/cs2110/2026fa/lectures/lec22/>. "if we are unlucky with our initial choices, then it may take a while before we backtrack all the way to the start." Fetched 2026-12-15.
