# 📐 Angles from a paper triangle

Draw and cut three different triangles. Tear off the corners across the paper, keeping the tip and both original side edges. Test one triangle at a time. Bring the tips to the same point and fit the original edges against each other without overlap. Check the two outside edges with the same ruler. The paper shape changes in each trial and the joining rule stays fixed.

## 📐 Geometry

The [scene](scripts/triangle_angles.py) uses the [dimensions](dimensions.yaml) to model an acute, a right and an obtuse triangle. Running `make model triangle-angles` measured each corner from its mesh and checked that it touched the previous corner along the same ray. The original and rotated corner angles agreed within 0.0001°. The last edge pointed opposite the first, so each assembled set made one straight line.

| Shape | Base (cm) | Corner 1 (°) | Corner 2 (°) | Corner 3 (°) | Sum (°) |
| ----- | --------: | -----------: | -----------: | -----------: | ------: |
| 1     |         8 |       59.036 |       45.000 |       75.964 |     180 |
| 2     |         7 |       90.000 |       35.538 |       54.462 |     180 |
| 3     |         8 |       21.801 |      116.565 |       41.634 |     180 |

The outer straight edges should end up parallel to the ruler and lie on the same line, even when they have different lengths. A damaged tip or a gap can spoil the physical demonstration. Try a new triangle if the tear reaches a tip.

## ✂️ Family trial

Work seated at an indoor table. Supervise children's scissors and put them down if the paper slips. The child can draw the triangles, tear the corners and check the alignment even if an adult helps to cut. Age 6–12 and 20 minutes are estimates. Printing, physical tearing accuracy and child trials remain unverified.

Reusing paper and borrowing a pencil, ruler and children's scissors gives an estimated extra cost of CZK 0. No purchases or market prices were checked.

## 📚 Sources

- [Australian Mathematical Sciences Institute](https://amsi.org.au/ESA_middle_years/Year7/Year7_2cS/Year7_2cS_R2_pg1.html) demonstrates the 180° angle sum by tearing off triangle corners. The three trial shapes and ruler check are the lab's choices. The physical result illustrates the theorem.
- [NHS Gloucestershire Health and Care, Children's Occupational Therapy](https://www.ghc.nhs.uk/our-teams-and-services/children-and-young-people/physical-health/childrens-occupational-therapy/) recommends suitable children's scissors, supervision and a stable sitting position.

## 🔬 Checked science

- The three inside angles of a triangle always add up to 180°.[^1] Supported for every triangle as a theorem; the lab shows it for the three paper triangles it tests.
- Tearing off the corners and putting them together makes a straight angle.[^2] Simplified: tearing demonstrates the result for the triangles tried and is not a proof for every triangle, and a torn tip or a gap spoils the demonstration.
- A full turn is 360°, so a half turn is 180°, which is a straight angle.[^3] The half is a division of the 360° in the quote.
- A right angle is a quarter of a full turn, so four rectangle corners make a full turn of 360°.[^4]
- A child using scissors needs supervision and a good sitting position.[^5]

## 📝 Changelog

- **v1.1** — Replace inaccessible sources for *Angles from a paper triangle* and update the supporting notes.
- **v1.1** — Add checked-science sources, add a colour-the-corners step and rewrite the angle-sum explanation.
- **v1.0** — Introduce *Angles from a paper triangle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The sum of the interior angles of a triangle, Australian Mathematical Sciences Institute (AMSI). <https://amsi.org.au/ESA_middle_years/Year7/Year7_2cS/Year7_2cS_R2_pg1.html>. "The first important result about a triangle is that the sum of its three interior angles is always 180°." Fetched 2026-12-15.

[^2]: The sum of the interior angles of a triangle, Australian Mathematical Sciences Institute (AMSI). <https://amsi.org.au/ESA_middle_years/Year7/Year7_2cS/Year7_2cS_R2_pg1.html>. "Cut out a triangle. Tear the corners off and place them together so that they form a straight angle." Fetched 2026-12-15.

[^3]: 4.1: Angles and Basic Geometry, LibreTexts Mathematics (Cosumnes River College). <https://math.libretexts.org/Courses/Cosumnes_River_College/Math_384:_Foundations_for_Calculus/04:_Triangles_and_Circles/4.01:_Angles_and_Basic_Geometry>. "We define degree measure by dividing one full rotation into 360 equal parts." Fetched 2026-12-15.

[^4]: 4.1: Angles and Basic Geometry, LibreTexts Mathematics (Cosumnes River College). <https://math.libretexts.org/Courses/Cosumnes_River_College/Math_384:_Foundations_for_Calculus/04:_Triangles_and_Circles/4.01:_Angles_and_Basic_Geometry>. "A right angle is an angle whose measure is one-quarter of a full revolution" Fetched 2026-12-15.

[^5]: Children's Occupational Therapy, NHS Gloucestershire Health and Care. <https://www.ghc.nhs.uk/our-teams-and-services/children-and-young-people/physical-health/childrens-occupational-therapy/>. "Your child will need supervision and a good sitting position to use scissors safely" Fetched 2026-12-15.
