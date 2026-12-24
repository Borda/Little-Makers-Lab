# 🏘️ Which well is closest?

On a fictional map, guess the nearest well for each house, then measure from dot to dot with the same millimetre ruler. Only the starting house changes. Colour each house to match its nearest well. The letters and numbers identify locations in greyscale as well as in colour. Squared paper with 5 mm squares replaces a hand-ruled grid. The child traces every second line, so the paper looks like the printed map and one big square is 1 cm.

## 📐 Geometry

The [scene](scripts/nearest_well.py) and [dimensions](dimensions.yaml) use a 12 × 6 cm grid on a 13.2 × 7.2 cm model sheet. The family can use a larger sheet. The grid origin is the lower left. In `make model nearest-well`, the marked centres fell within the grid and the sheet enclosed it. The model measured these distances from the centre meshes.

| House | A (cm) | B (cm) | C (cm) | Closest |
| ----- | -----: | -----: | -----: | ------- |
| 1     |  2.236 |  5.385 |  2.828 | A       |
| 2     |  5.099 |  2.828 |  2.236 | C       |
| 3     |  9.487 |  4.472 |  5.000 | B       |

The two nearest wells of every house differ by 5 to 6 mm. The eye finds that hard to judge and a millimetre ruler still tells them apart. The model stops when a gap falls below 5 mm.

The first challenge follows the grid lines. House 3 is then 6 big squares from B and 5 from C, so the nearest well changes. The last challenge moves well C from (6, 5) to (1, 5). House 2 then changes to B, and houses 1 and 3 keep their wells.

## 🧪 Family trial

Work at an indoor table. Check the dots before measuring, because one dot on the wrong crossing can change the result. Help to find zero or read millimetres as needed. Pause if the paper shifts or the ruler misses the centres. Restart that measurement from zero. The wells are map symbols, so no outdoor visit or water access is needed. The 25 minutes and ages 7–12 are estimates. They allow about 6 minutes for tracing, 5 for the marks, 3 for colours and guesses, 8 for nine measurements and 3 for the results. Printing, the clarity of the map for a child and physical measurements remain unverified.

Reusing a sheet from a squared exercise book and borrowing the colouring pencils, pencil and ruler gives an estimated extra cost of CZK 0. No purchases or market prices were checked.

## 📚 Sources

- [Masaryk University, Voronoi Diagrams](https://is.muni.cz/do/sci/UMS/el/geometricke-alg/pages/09-voronoi-diagrams.html) defines nearest sites by Euclidean distance. The card samples three individual houses in a fictional map. The layout and locations were designed for this lab.

## 🔬 Checked science

- The shortest distance between two points is the length of the straight segment that joins them, so measuring dot to dot compares the wells fairly and a path that turns a corner is longer.[^1]
- Dividing a plane by which point is nearest is a standard idea, the Voronoi diagram, which the three houses sample.[^2] Simplified: the card picks three houses and measures them, and does not draw the whole diagram.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Wildlife crossing*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Which well is closest?* and revise the trial instructions.
- **v1.1** — Add checked-science sources on shortest distance and ties, and clarify the measuring step.
- **v1.0** — Introduce *Which well is closest?* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 1.2: Book 1 Definitions, Modern Geometry by Wayne Bishop, LibreTexts Mathematics. <https://math.libretexts.org/Bookshelves/Geometry/Modern_Geometry_(Bishop)/01:_Euclids_Elements_Props_1-28_of_Book_1/1.02:_Book_1_Definitions>. "In other words, the shortest distance between any two points is (surprise, surprise) the length of the line segment that joins them." Fetched 2026-12-15.

[^2]: Voronoi Diagrams — A Survey of a Fundamental Geometric Data Structure, Franz Aurenhammer, 1991, Graz University of Technology (copy hosted by Johns Hopkins University). <https://www.cs.jhu.edu/~misha/Spring20/Aurenhammer91.pdf>. "their Voronoi diagram divides the plane according to the nearest-neighbor" Fetched 2026-12-15.
