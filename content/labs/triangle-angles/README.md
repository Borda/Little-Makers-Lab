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

- [Open University, Teaching mathematics, week 7](https://www.open.edu/openlearn/mod/oucontent/view.php?id=83403&section=3.2) demonstrates the 180° angle sum by tearing off triangle corners. The three trial shapes and ruler check are the lab's choices. The physical result illustrates the theorem.
- [NHS Gloucestershire Health and Care, Children's Occupational Therapy](https://www.ghc.nhs.uk/our-teams-and-services/children-and-young-people/physical-health/childrens-occupational-therapy/) recommends suitable children's scissors, supervision and a stable sitting position.

## 📝 Changelog

- **v1.0** — Introduce *Angles from a paper triangle* with Czech and English instructions, printable illustrations and a 3D assembly model.
