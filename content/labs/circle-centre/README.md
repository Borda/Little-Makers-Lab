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

- **v2.0** — Add family play and discovery tasks to *Finding the centre of a circle* and revise the trial instructions.
- **v1.0** — Introduce *Finding the centre of a circle* as a Czech and English activity card with illustrations, a checked 3D model.

[^fold]: The Magic Circle!, Ted Ostrander and Arthur Wiebe, p. 11, hosted by Colorado State University. <https://www.cns-eoc.colostate.edu/docs/math/mathactivities/june2007/The%20Magic%20Circle.pdf#page=1>. "Open the circle. Fold a second semi-circle. Mark the point where the diameters intersect." Fetched 2026-12-20.

[^radius]: Astronomy 2e, §3.1 The Laws of Planetary Motion, OpenStax. <https://openstax.org/books/astronomy-2e/pages/3-1-the-laws-of-planetary-motion>. "The distance from the center to anywhere on the circle is exactly the same." Fetched 2026-12-20.
