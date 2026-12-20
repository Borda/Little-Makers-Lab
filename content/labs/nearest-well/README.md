# 🏘️ Which well is closest?

On a fictional map, predict the nearest well for each house, then measure from dot to dot with the same millimetre ruler. Only the starting house changes. Match each house to the colour of the closest well. If the shortest distances tie, use all the closest colours. The letters and numbers identify locations in greyscale as well as in colour. Count the centimetre squares to copy the map at working size.

## 📐 Geometry

The [scene](scripts/nearest_well.py) and [dimensions](dimensions.yaml) use a 12 × 6 cm grid on a 13.2 × 7.2 cm model sheet. The family can use a larger sheet. The grid origin is the lower left. In `make model nearest-well`, the marked centres fell within the grid and the sheet enclosed it. The model measured these distances from the centre meshes.

| House | A (cm) | B (cm) | C (cm) | Closest |
| ----- | -----: | -----: | -----: | ------- |
| 1     |  2.236 |  8.062 |  4.243 | A       |
| 2     |  8.062 |  2.236 |  4.243 | B       |
| 3     |  5.385 |  5.385 |  2.000 | C       |

The last challenge moves well C from (6, 5) to (1, 5). All three wells then sit √29 cm from house 3, so all three colours belong to it.

## 🧪 Family trial

Work at an indoor table. Help count grid squares or read millimetres as needed. Pause if the paper shifts or the ruler misses the centres. Restart that measurement from zero. The wells are map symbols, so no outdoor visit or water access is needed. The 20 minutes and ages 7–12 are estimates. Printing, the clarity of the map for a child and physical measurements remain unverified.

Reusing a scrap and borrowing the crayons, pencil and ruler gives an estimated extra cost of CZK 0. No purchases or market prices were checked.

## 📚 Sources

- [Masaryk University, Voronoi Diagrams](https://is.muni.cz/do/sci/UMS/el/geometricke-alg/pages/09-voronoi-diagrams.html) defines nearest sites by Euclidean distance. The card samples three individual houses in a fictional map. The layout and locations were designed for this lab.

## 🔬 Checked science

- The shortest distance between two points is the length of the straight segment that joins them, so measuring dot to dot compares the wells fairly.[^1]
- Dividing a plane by which point is nearest is a standard idea, the Voronoi diagram, which the three houses sample.[^2] Simplified: the card picks three houses and measures them, and does not draw the whole diagram.
- A house at equal distance from two wells lies on the border between their regions, and one equally far from three wells is a corner where regions meet, so a tie takes every closest colour.[^3]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Which well is closest?* and revise the trial instructions.
- **v1.1** — Add checked-science sources on shortest distance and ties, and clarify the measuring step.
- **v1.0** — Introduce *Which well is closest?* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 1.2: Book 1 Definitions, Modern Geometry by Wayne Bishop, LibreTexts Mathematics. <https://math.libretexts.org/Bookshelves/Geometry/Modern_Geometry_(Bishop)/01:_Euclids_Elements_Props_1-28_of_Book_1/1.02:_Book_1_Definitions>. "In other words, the shortest distance between any two points is (surprise, surprise) the length of the line segment that joins them." Fetched 2026-12-15.

[^2]: Voronoi Diagrams — A Survey of a Fundamental Geometric Data Structure, Franz Aurenhammer, 1991, Graz University of Technology (copy hosted by Johns Hopkins University). <https://www.cs.jhu.edu/~misha/Spring20/Aurenhammer91.pdf>. "their Voronoi diagram divides the plane according to the nearest-neighbor" Fetched 2026-12-15.

[^3]: Voronoi Diagrams — A Survey of a Fundamental Geometric Data Structure, Franz Aurenhammer, 1991, Graz University of Technology (copy hosted by Johns Hopkins University). <https://www.cs.jhu.edu/~misha/Spring20/Aurenhammer91.pdf>. "Each point on an edge is equidistant from exactly two sites, and each vertex is equidistant from at least three." Fetched 2026-12-15.
