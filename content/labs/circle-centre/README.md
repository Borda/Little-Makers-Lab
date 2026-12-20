# 📐 Finding the centre of a circle

Find the centre of a traced paper circle by folding twice and test the result with a school compass. The [string drawing compass](../string-compass/README.md) instead starts from a known pivot. Ages 8–12 and 20 minutes are estimates. Share a ruler and compass. Estimated cost is CZK 0 with scrap paper and card, a reused lid and borrowed tools.

## 🧪 Family trial

Work at a clear indoor table. Use a round, undamaged lid and let an adult cut along the trace. Ask a friend to mark their guess before you fold. Use two well-separated folds to put four landmarks round the same rim. Rest the circle on a scrap of card so the compass point cannot mark the table. Seat the point in the crease crossing, open the compass to A and rotate to B, C and D at the same opening. Record the lead's position relative to the rim and the absolute gap in millimetres. Close the compass after observing. For a repeat, trace a fresh disc. Stop if the compass slips and set the opening again at A. Uneven cutting or mismatched edges may produce nonzero gaps, and folds close together make the intersection harder to mark.

## 🔬 Checked science

- Folding the circle in two different directions while matching the curved edges produces two diameters whose intersection is the centre.[^fold]
- A circle's rim is equally far from the centre in every direction, so the compass opening can be transferred around the rim.[^radius]

## 📐 Geometry

The [model](scripts/circle_centre.py) measured a 16 cm diameter on the tracing and lid. Four compass spans are 8 cm. A short-cut control gives a 3 mm gap at one rim point. The 16 cm reference lid is a design choice. Real scissor accuracy, compass handling, printing and child trials are pending.

## 📝 Changelog

- **v1.0** — Introduce *Finding the centre of a circle* as a Czech and English activity card with illustrations, a checked 3D model.

[^fold]: Biology in a Box, Unit 6: Animal Kingdom, p. 24, University of Tennessee. <https://biologyinabox.utk.edu/wp-content/uploads/2017/02/Unit-6-Animal-Kingdom.pdf#page=24>. "When you unfold the paper, you should see a point where the two crease lines intersect inside the circle. That is the center point" Fetched 2026-12-20.

[^radius]: Geometry, 2.3 Geometric shapes – circles, The Open University. <https://www.open.edu/openlearn/science-maths-technology/mathematics-statistics/geometry/content-section-2.3>. "In a circle, all the points are the same distance from a point called the centre." Fetched 2026-12-20.
