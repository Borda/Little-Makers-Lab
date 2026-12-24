# 📐 Finding the centre of a circle

Find the centre of a traced paper circle by folding it twice, then test a guess and the crossing with a ruler. The [string drawing compass](../string-compass/README.md) instead starts from a known pivot. Ages 7–12 and 20 minutes are estimates. Share a ruler. Estimated cost is CZK 0 with scrap paper, a borrowed lid or small plate and borrowed tools.

## 🧪 Family trial

Work at a clear indoor table. Use a round, undamaged lid of about 14 to 18 cm, so the tracing fits on an A4 sheet and a 15 cm ruler reaches from any reasonable guess to the rim. The child cuts with round-tipped scissors while an adult stays nearby. Each player marks a guess before the first fold. Make the second crease run well across the first, because creases close together make the crossing hard to mark. Put the zero line of the ruler, which may lie a few millimetres inside its end, on the dot and then on the cross. Read the distance at the rim. Uneven cutting or mismatched edges give small differences from the cross. For a repeat, trace a fresh circle.

## 🔬 Checked science

- Folding the circle in two different directions while matching the curved edges produces two diameters whose intersection is the centre.[^fold]
- A circle's rim is equally far from the centre in every direction, so the distances measured from the crossing to the four crease ends agree up to cutting and reading errors.[^radius]

## 📐 Geometry

The [model](scripts/circle_centre.py) measured a 16 cm diameter on the tracing and lid. The four distances from the crossing are 8 cm. The drawn guess lies 16 mm from the centre and gives distances from 7.1 to 9.1 cm. A short cut gives a 3 mm difference at one rim point. The 16 cm lid is a design choice. Real scissor accuracy, reading errors, printing and child trials are pending.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Discovering pi*. Set the suggested age to 7–12 instead of 8–12. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Finding the centre of a circle* and revise the trial instructions.
- **v1.0** — Introduce *Finding the centre of a circle* as a Czech and English activity card with illustrations, a checked 3D model.

[^fold]: The Magic Circle!, Ted Ostrander and Arthur Wiebe, p. 11, hosted by Colorado State University. <https://www.cns-eoc.colostate.edu/docs/math/mathactivities/june2007/The%20Magic%20Circle.pdf#page=1>. "Open the circle. Fold a second semi-circle. Mark the point where the diameters intersect." Fetched 2026-12-20.

[^radius]: Astronomy 2e, §3.1 The Laws of Planetary Motion, OpenStax. <https://openstax.org/books/astronomy-2e/pages/3-1-the-laws-of-planetary-motion>. "The distance from the center to anywhere on the circle is exactly the same." Fetched 2026-12-20.
