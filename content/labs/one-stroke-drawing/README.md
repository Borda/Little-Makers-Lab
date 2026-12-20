# 🏠 One-stroke drawing

Draw six copies of a house with a square body, a triangular roof and both diagonals. Compare all six starting points on matching cards. The intersection has a dot and works as a junction. The learning goal is to explain why each interior visit consumes an incoming and outgoing segment, then distinguish a failed attempt from an impossible start.

## 📐 Design and trial

Use paper scraps at least 7 × 9 cm, a ruler and two pencils at an indoor table. Materials are reusable or ordinary household scraps. The child can offer a fresh copy to a friend, ask them to pick a start and demonstrate a route from the other bottom corner. Try paths with a finger before committing to colour. If the coloured trace goes wrong, redraw the house on the back of the card. The outline, numerical labels and illustrations were composed locally from the house geometry. The sources below supply the principle and an application, with no adapted figures or examples.

Points 1–2 are the bottom corners, 3–4 are the top corners, 5 is the roof tip and 6 is the crossing. Their respective degrees are 3, 3, 4, 4, 2 and 4. For instance, 1 → 3 → 5 → 4 → 3 → 6 → 4 → 2 → 6 → 1 → 2 covers each of the ten segments exactly once. Reverse the sequence to start at 2. At any intermediate point, an arrival and a departure pair up two segments. Only the bottom corners have an unpaired segment, so the complete trace starts at one and ends at the other. When the bottom segment is omitted, there are nine segments and all degrees are even. The challenge then gives a closed trace back to the chosen start.

## 🔬 Checked science

- Passing through a point pairs an incoming segment with an outgoing one. The two endpoints of an open one-stroke route have one extra departure or arrival respectively.[^1]
- When the outline has exactly two odd-degree points, a complete one-stroke route exists between them.[^2]
- The same kind of route can model visiting every street once on a map.[^3]

## ✅ Model and proof

Blender reports six 7 × 9 cm cards with a 0.965 cm minimum ink margin. Complete routes by start are 120, 120, 0, 0, 0 and 0. With the base segment omitted, they are 32, 32, 64, 64, 32 and 64. Enumeration counts routes in opposite directions separately and checks only the drawn network. Physical print and child trials are pending.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *One-stroke drawing* and revise the trial instructions.
- **v1.0** — Introduce *One-stroke drawing* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: CS311H Discrete Mathematics, More Graph Theory, slide 13, University of Texas at Austin. <https://www.cs.utexas.edu/~isil/cs311h/lecture-graph4-revised.pdf#page=13>. “Except for (u, v), we must enter and leave each vertex same number of times”. Fetched 2026-12-20.

[^2]: CM Euler Circuits and Kwan’s Mail Carrier Problem, §15.2, University of Nebraska–Lincoln. <https://mathbooks.unl.edu/Contemporary/sec-graph-euler.html>. “A graph with exactly two vertices of odd degree will contain an Euler path, but not an Euler circuit.” Fetched 2026-12-20.

[^3]: CM Euler Circuits and Kwan’s Mail Carrier Problem, §15.2, University of Nebraska–Lincoln. <https://mathbooks.unl.edu/Contemporary/sec-graph-euler.html>. “covers every street with no repeats”. Fetched 2026-12-20.
