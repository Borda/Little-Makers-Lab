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

## 📝 Changelog

- **v1.0** — Introduce *Which well is closest?* with Czech and English instructions, printable illustrations and a 3D assembly model.
