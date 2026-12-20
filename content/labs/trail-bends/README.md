# 🧵 Length of a winding trail

Draw a sketch map at an indoor table, using the same two endpoints for all three routes. Keep each trail shorter than the available thread and ruler. Lay a non-stretch thread along the centreline. Hold down the thread at each bend or ask a helper. Pinch the thread at the finish, straighten it without stretching it and place the start at zero on the ruler. Compare the lengths with the straight line. Stop if the work surface becomes crowded. Paper and reused string cost an estimated CZK 0–10.

## 📐 Geometry

The [model](scripts/trail_bends.py) checks matching endpoints, available thread length, fit on paper and the measured lengths of all three route centrelines. The example routes measure 12 cm, 20 cm and 24 cm. At 1 cm to 10 m, this represents 120 m, 200 m and 240 m on flat ground. The opening shows thread laid along the upper trail. String placement at corners affects real measurements. The flat map gives the horizontal distance, and a slope adds distance along a trail. Physical print and child trials are pending.

## 📚 Sources

- [BBC Teach and Ordnance Survey map-distance activity](https://teach.files.bbci.co.uk/teach/geography/maps_and_navigation/using-map-to-calculate-distance-notes.pdf) uses string to trace a winding route and a map scale to convert the resulting measurement. This version uses a hand-drawn map and holds the endpoints fixed.

## 🔬 Checked science

- The shortest distance between two points is the straight line joining them, so a trail with a bend between the same two points is longer.[^1] The source states it for a triangle; a smoothly curved trail follows the same rule.
- A path measured along its twists is longer than the straight gap between its ends: the distance travelled is the length of the path.[^2]
- A map is drawn to scale, so a small length on paper stands for a larger length on the ground.[^3] The 1 cm to 10 m ratio is this lab's own choice, not a standard map scale.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Length of a winding trail* and revise the trial instructions.
- **v1.2** — Add checked-science sources and reword the trail-length steps and reason.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Length of a winding trail* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 1.2: Book 1 Definitions, Modern Geometry by Wayne Bishop, LibreTexts Mathematics. <https://math.libretexts.org/Bookshelves/Geometry/Modern_Geometry_(Bishop)/01:_Euclids_Elements_Props_1-28_of_Book_1/1.02:_Book_1_Definitions>. "the shortest distance between any two points is (surprise, surprise) the length of the line segment that joins them." Fetched 2026-12-15.

[^2]: 2.1 Displacement, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/2-1-displacement>. "Distance traveled is the total length of the path traveled between two positions" Fetched 2026-12-15.

[^3]: Grade 7 Lesson 8: Scale Drawings and Maps, Illustrative Mathematics (Kendall Hunt). <https://im.kendallhunt.com/MS/students/2/1/8/index.html>. "A scale tells how the measurements in a scale drawing represent the actual measurements of the object." Fetched 2026-12-20.
