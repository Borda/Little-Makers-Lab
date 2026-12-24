# 📐 Angles from a paper triangle

Draw three different triangles on one A4 sheet. Each stands on a 12 cm line and is 8 cm high. The top dot lies 4 cm along the line for triangle 1, above the end of the line for triangle 2 and 3 cm beyond it for triangle 3. Colour the corners, mark each tip with a dot, cut the triangles out and tear the corners off about 3 cm from the tips. Test one triangle at a time. Bring the tips to the same point and fit the original edges against each other without overlap. Slide the ruler up to the two free edges. The paper shape changes in each trial and the joining rule stays fixed.

The card shows the whole activity. The second page shows how to draw the triangles, tear a corner, tell its tip from the torn side and join the edges, with two common faults.

## 📐 Geometry

The [scene](scripts/triangle_angles.py) uses the [dimensions](dimensions.yaml) to model an acute, a right and an obtuse triangle. Running `make model triangle-angles` measured each corner from its mesh and checked that it touched the previous corner along the same ray. The original and rotated corner angles agreed within 0.0001°. The last edge pointed opposite the first, so each assembled set made one straight line. The joined corners measure 6 cm along the ruler.

| Shape | Base (cm) | Corner 1 (°) | Corner 2 (°) | Corner 3 (°) | Sum (°) |
| ----- | --------: | -----------: | -----------: | -----------: | ------: |
| 1     |        12 |       63.435 |       45.000 |       71.565 |     180 |
| 2     |        12 |       90.000 |       33.690 |       56.310 |     180 |
| 3     |        12 |       28.072 |      110.556 |       41.371 |     180 |

A damaged tip or a gap can spoil the physical demonstration. Try a new triangle if the tear reaches a tip.

## ✂️ Family trial

Work seated at an indoor table. Supervise children's scissors and put them down if the paper slips. The child draws, cuts, colours, tears and joins. For a younger child, an adult can cut out one big triangle. Age 7–12 and 30 minutes are estimates. Printing, physical tearing accuracy and child trials remain unverified.

Reusing paper and borrowing the pencils, ruler and children's scissors gives an estimated extra cost of CZK 0. No purchases or market prices were checked.

## 📚 Sources

- [Australian Mathematical Sciences Institute](https://amsi.org.au/ESA_middle_years/Year7/Year7_2cS/Year7_2cS_R2_pg1.html) demonstrates the 180° angle sum by tearing off triangle corners. The three trial shapes and ruler check are the lab's choices. The physical result illustrates the theorem.
- Use children's scissors, with supervision and a stable seat.

## 🔬 Checked science

- The three inside angles of a triangle always add up to 180°.[^1] Supported for every triangle as a theorem; the lab shows it for the three paper triangles it tests.
- Tearing off the corners and putting them together makes a straight angle.[^2] Simplified: tearing demonstrates the result for the triangles tried and is not a proof for every triangle, and a torn tip or a gap spoils the demonstration.
- A full turn is 360°, so a half turn is 180°, which is a straight angle.[^3] The half is a division of the 360° in the quote.
- A right angle is a quarter of a full turn, so four rectangle corners make a full turn of 360°.[^4] So two corners of the paper sheet make half a turn.
- Triangular tiles can cover a floor without gaps.[^5] Simplified: the source shows it for equilateral triangles and one obtuse triangle.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *String right angle*. Set the suggested age to 7–12 instead of 6–12. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Add a picture guide of 4 steps and troubleshooting. Revise the question, steps, supplies and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Angles from a paper triangle* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Replace inaccessible sources for *Angles from a paper triangle* and update the supporting notes.
- **v1.1** — Add checked-science sources, add a colour-the-corners step and rewrite the angle-sum explanation.
- **v1.0** — Introduce *Angles from a paper triangle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The sum of the interior angles of a triangle, Australian Mathematical Sciences Institute (AMSI). <https://amsi.org.au/ESA_middle_years/Year7/Year7_2cS/Year7_2cS_R2_pg1.html>. "The first important result about a triangle is that the sum of its three interior angles is always 180°." Fetched 2026-12-15.

[^2]: The sum of the interior angles of a triangle, Australian Mathematical Sciences Institute (AMSI). <https://amsi.org.au/ESA_middle_years/Year7/Year7_2cS/Year7_2cS_R2_pg1.html>. "Cut out a triangle. Tear the corners off and place them together so that they form a straight angle." Fetched 2026-12-15.

[^3]: 4.1: Angles and Basic Geometry, LibreTexts Mathematics (Cosumnes River College). <https://math.libretexts.org/Courses/Cosumnes_River_College/Math_384:_Foundations_for_Calculus/04:_Triangles_and_Circles/4.01:_Angles_and_Basic_Geometry>. "We define degree measure by dividing one full rotation into 360 equal parts." Fetched 2026-12-15.

[^4]: 4.1: Angles and Basic Geometry, LibreTexts Mathematics (Cosumnes River College). <https://math.libretexts.org/Courses/Cosumnes_River_College/Math_384:_Foundations_for_Calculus/04:_Triangles_and_Circles/4.01:_Angles_and_Basic_Geometry>. "A right angle is an angle whose measure is one-quarter of a full revolution" Fetched 2026-12-15.

[^5]: 10.5 Tessellations, Contemporary Mathematics, OpenStax. <https://openstax.org/books/contemporary-mathematics/pages/10-5-tessellations>. "equilateral triangles will tessellate the plane without gaps or overlaps" Fetched 2026-12-24.
