# 🧵 Length of a winding trail

Draw a sketch map at an indoor table. Join two dots 12 cm apart by a straight line, by trail 1 with one large bend and by trail 2 with three small bends. Keep each trail shorter than the 30 cm string and the ruler. An adult cuts the string in advance. Write a guess for each route, hold the start of the string on the left dot and lead it along the route. Pinch it at the right dot, put the start at zero on the ruler, pull it straight without stretching it and read the whole centimetres. The child’s own freehand bends decide which trail is longer, so the page never names a winner. Paper and reused string cost an estimated CZK 0–10.

## 📐 Geometry

The [model](scripts/trail_bends.py) checks matching endpoints, available string length, fit on paper and the measured lengths of all three routes. The example trails are half circles: one with a radius of 6 cm and three with a radius of 2 cm. Both measure 18.85 cm beside the 12 cm straight line, so the opening picture gives no hint. At 1 cm to 10 m and rounded to whole centimetres this represents 190 m, 190 m and 120 m on flat ground. The opening shows the whole string laid along the large bend with its spare end past the right dot. String placement in the bends affects real measurements. The flat map gives the horizontal distance, and a slope adds distance along a trail. Physical print and child trials are pending.

## 📚 Sources

- [BBC Teach and Ordnance Survey map-distance activity](https://teach.files.bbci.co.uk/teach/geography/maps_and_navigation/using-map-to-calculate-distance-notes.pdf) winds a piece of string along a route on a map and holds it against a ruler.[^4] This version uses a hand-drawn map and holds the endpoints fixed.

## 🔬 Checked science

- The shortest distance between two points is the straight line joining them, so a trail with a bend between the same two points is longer.[^1] The source states it for a triangle; a smoothly curved trail follows the same rule.
- A path measured along its twists is longer than the straight gap between its ends: the distance travelled is the length of the path.[^2]
- A map is drawn to scale, so a small length on paper stands for a larger length on the ground.[^3] The 1 cm to 10 m ratio is this lab's own choice, not a standard map scale.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Time for a hike*. Set the suggested age to 7–12 instead of 8–12. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Length of a winding trail* and revise the trial instructions.
- **v1.2** — Add checked-science sources and reword the trail-length steps and reason.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Length of a winding trail* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^4]: Using maps to calculate distance, BBC Teach and Ordnance Survey. <https://teach.files.bbci.co.uk/teach/geography/maps_and_navigation/using-map-to-calculate-distance-notes.pdf>. "a piece of string can be used to wind between the points between the locations. This can then be held against a ruler to help measure a distance." Fetched 2026-12-24.

[^1]: 1.2: Book 1 Definitions, Modern Geometry by Wayne Bishop, LibreTexts Mathematics. <https://math.libretexts.org/Bookshelves/Geometry/Modern_Geometry_(Bishop)/01:_Euclids_Elements_Props_1-28_of_Book_1/1.02:_Book_1_Definitions>. "the shortest distance between any two points is (surprise, surprise) the length of the line segment that joins them." Fetched 2026-12-15.

[^2]: 2.1 Displacement, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/2-1-displacement>. "Distance traveled is the total length of the path traveled between two positions" Fetched 2026-12-15.

[^3]: Grade 7 Lesson 8: Scale Drawings and Maps, Illustrative Mathematics (Kendall Hunt). <https://im.kendallhunt.com/MS/students/2/1/8/index.html>. "A scale tells how the measurements in a scale drawing represent the actual measurements of the object." Fetched 2026-12-20.
