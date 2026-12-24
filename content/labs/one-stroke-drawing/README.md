# 🏠 One-stroke drawing

Draw a house with a square body, a triangular roof and both diagonals. Walk its lines with a finger and cover each used segment with a bean. Compare how many beans are left over from three starting points, then draw the house in one stroke. The learning goal is to explain why passing through a point uses two segments, so the two corners with three segments must be the ends of the route.

## 📐 Design and trial

Use one sheet of squared A4 paper with its long side towards the child, ten dry beans, a pencil, a crayon and a ruler at an indoor table. The 5 mm squares give a 10 cm side and right angles by counting. Plain paper works too, because only the connections matter for the result. Coins can replace the beans. The beans mark the used segments, which a finger alone cannot do, and clear away for the next try. The free half of the sheet takes the crayon drawing. For a friend, clear the beans and let them pick a start and guess what will be left. The outline, point numbers and illustrations were composed locally from the house geometry. The sources below supply the principle and an application, with no adapted figures or examples.

Points 1–2 are the bottom corners, 3–4 are the top corners, 5 is the roof tip and 6 is the crossing. Their respective degrees are 3, 3, 4, 4, 2 and 4. For instance, 1 → 3 → 5 → 4 → 3 → 6 → 4 → 2 → 6 → 1 → 2 covers each of the ten segments exactly once. Reverse the sequence to start at 2. From every other point at least one bean is left. With the bottom segment covered in advance, all degrees are even and all six starts work. Without the diagonals six segments remain and the starts 3 and 4 work.

Three tries per start keep the test short. A walk that picks each free segment at random from point 1 clears the house in about 74% of tries, so three tries succeed in about 98%. Allow about 8 minutes for the drawing, 12 for nine tries and 5 for the crayon drawing.

## 🔬 Checked science

- Passing through a point pairs an incoming segment with an outgoing one. The two endpoints of an open one-stroke route have one extra departure or arrival respectively.[^1]
- When the outline has exactly two odd-degree points, a complete one-stroke route exists between them.[^2]
- The same kind of route can model visiting every street once on a map.[^3]

## ✅ Model and proof

Blender reports a 2.37 cm ink margin on the A4 sheet, a 10.1 cm wide house on each 14.85 cm half and ten beans 1.4 cm long on segments of at least 6.4 cm. The fewest beans left from starts 1–6 are 0, 0, 1, 1, 1 and 1. With the bottom segment covered they are all 0. Without the diagonals starts 1–5 leave 1, 1, 0, 0 and 1. The enumeration checks only the drawn network. Physical print and child trials are pending.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Electric quiz*. Set the suggested age to 7–12 instead of 8–12. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *One-stroke drawing* and revise the trial instructions.
- **v1.0** — Introduce *One-stroke drawing* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: CS311H Discrete Mathematics, More Graph Theory, slide 13, University of Texas at Austin. <https://www.cs.utexas.edu/~isil/cs311h/lecture-graph4-revised.pdf#page=13>. “Except for (u, v), we must enter and leave each vertex same number of times”. Fetched 2026-12-20.

[^2]: CM Euler Circuits and Kwan’s Mail Carrier Problem, §15.2, University of Nebraska–Lincoln. <https://mathbooks.unl.edu/Contemporary/sec-graph-euler.html>. “A graph with exactly two vertices of odd degree will contain an Euler path, but not an Euler circuit.” Fetched 2026-12-20.

[^3]: CM Euler Circuits and Kwan’s Mail Carrier Problem, §15.2, University of Nebraska–Lincoln. <https://mathbooks.unl.edu/Contemporary/sec-graph-euler.html>. “covers every street with no repeats”. Fetched 2026-12-20.
