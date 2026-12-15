# 🐜 Ant on a box

Which edge gives an imaginary ant the shortest route across a carton? Work indoors at a clear table. Keep the two marked vertices and the box fixed. Change the length of the edge where the two faces meet. Choose a clean thin carton with three distinct edge lengths and a ruler long enough to span the flattened pair. The adult cuts along seams and removes flaps. Switch to thinner card if cutting requires force. Ages 8–12 and 30 minutes are estimates.

## 📐 Geometry

The [model](scripts/box_ant.py) uses a 12 × 8 × 5 cm box. It measures the three shared edges and the distances between opposite corners in the opened and bent paths. Shared edges of 5, 8 and 12 cm give routes of 20.62, 18.79 and 17.69 cm respectively. The opening shows the same box before cutting and a pair of its faces laid flat. Paper and print trials and a child trial are pending.

At the first point on the route with any coordinate at its maximum, some other coordinate must still be zero. Otherwise the route would be inside the box immediately before this point. That point lies on one of the tested shared edge types. The two straight surface segments, one on each face, achieve the lower bound given by the straight-line distances to that point. Laying the two faces flat finds the best crossing point on the edge. For lengths a, b and c the squared path through the edge of length c is a² + b² + c² + 2ab. The longest shared edge leaves the two shortest lengths in the product and gives the shortest path.

## 🧰 Supplies and sources

Estimated additional cost is CZK 0 with a reused box and borrowed tools. No retail purchase is needed.

- [Miller and Schaefer, The distance from a point to its opposite along the surface of a box](https://arxiv.org/abs/1502.01036) relates shortest surface paths to segments on flat unfoldings. This activity applies that approach to opposite vertices and compares the three possible common edge lengths.
- [Leicestershire Partnership NHS Trust, Let me cut with scissors](https://www.leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2) gives guidance on safe scissor activities. Here the adult handles cutting and switches to thinner card if needed.

## 🔬 Checked science

- On a flat sheet the shortest distance between two points is the straight segment that joins them.[^1]
- The shortest route over the faces of a box is a straight segment on some flattening of the box.[^2] Simplified: the source says only "some" flattening works, and the best flattening depends on the box and the two points, so the card tests three pairs of faces rather than every possible unfolding.
- A diagonal across a lawn is shorter than going round two of its sides, because two sides of a triangle together are longer than the third.[^3] The card now says only this and no longer claims that people in fact walk this way.
- An adult cuts the box with scissors.[^4]

## 📝 Changelog

- **v1.1** — Add checked-science sources and reword the face-pairing step and the unfolding reason.
- **v1.0** — Introduce *Ant on a box* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 1.2: Book 1 Definitions, Modern Geometry by Wayne Bishop, LibreTexts Mathematics. <https://math.libretexts.org/Bookshelves/Geometry/Modern_Geometry_(Bishop)/01:_Euclids_Elements_Props_1-28_of_Book_1/1.02:_Book_1_Definitions>. "In other words, the shortest distance between any two points is (surprise, surprise) the length of the line segment that joins them." Fetched 2026-12-15.

[^2]: The distance from a point to its opposite along the surface of a box, S. Michael Miller and Edward F. Schaefer, arXiv preprint. <https://arxiv.org/abs/1502.01036>. "The shortest path between the points is always a line segment for some planar flattening of the box by cutting along edges." Fetched 2026-12-15.

[^3]: 1.2: Book 1 Definitions, Modern Geometry by Wayne Bishop, LibreTexts Mathematics. <https://math.libretexts.org/Bookshelves/Geometry/Modern_Geometry_(Bishop)/01:_Euclids_Elements_Props_1-28_of_Book_1/1.02:_Book_1_Definitions>. "In any triangle, two sides taken together in any manner are greater than the remaining one." Fetched 2026-12-15.

[^4]: Let me cut with scissors, Leicestershire Partnership NHS Trust. <https://www.leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf>. "Children with scissors should be supervised at all times." Fetched 2026-12-15.
