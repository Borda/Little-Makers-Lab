# 🌳 Tree rings on a stump

Does the same ring come out widest on three sides of the same stump? The child transfers the boundaries to straight paper strips. Each gap between marks shows how much wood grew along that radius.

## 🧪 Family trial

Use the [flat drawing](drawings/directions.svg) at a table or a small existing garden stump with a visible centre and continuous rings. Check permission, site rules and weather first. Use the drawing if it rains, the ground is slippery or the surface is rough. The [CPSC handbook, section 3.4](https://www.cpsc.gov/s3fs-public/325_PublicPlaygroundSafetyHandbook2025_7-30-25.pdf#page=30) recommends smooth wood free of splinters for children. Apply that check before placing paper on the stump. Leave the wood untouched by tools and take all strips home.

1. Predict whether the same ring will win. Keep your position, sample, starting point and marking convention fixed. Use a fresh strip for each direction.
2. Start a long edge at the centre of the innermost ring. Mark where the outer edge of each dark band meets the strip. Stop before the bark. The first gap starts at the paper corner.
3. Count outwards from one. Enter the widest gap's number and width in millimetres. If two gaps look equal, record both. Turn a used strip over for the optional fourth direction.

Allow about 20 minutes for ages 7–12. Reusing three paper scraps, a pencil and a millimetre ruler gives an estimated extra cost of CZK 0, excluding printing. No purchase or family trial has been recorded.

## 📐 Model and proof

The [model](scripts/tree_rings.py) uses [illustrative dimensions](dimensions.yaml) in centimetres. The 8 × 1 cm strip starts at the centre on the 2.4 cm high face. The Blender check measured each dark boundary against the corresponding pencil tick, including the 0.012 cm paper thickness. All three placements passed. Only the rightward strip remains in the view.

| Direction | Successive widths in the model (cm) | Widest ring from centre (ordinal) |
| --------- | ----------------------------------- | --------------------------------- |
| Right     | 0.8, 1.8, 0.9, 0.8                  | 2nd                               |
| Ahead     | 0.8, 1.0, 1.8, 0.8                  | 3rd                               |
| Left      | 0.8, 0.4, 1.5, 1.8                  | 4th                               |

The practice diagram preserves the order and proportions along those three directions at reduced scale. Measure the drawing itself in millimetres. A family print trial should check whether a child can distinguish the last two gaps on the left. The illustration deliberately exaggerates growth for visibility. Results on real wood can differ.

## 💡 Sources

[NOAA’s Be a Tree Ring Detective](https://oceanservice.noaa.gov/education/dyw-tree-detective.html) explains lighter earlywood, darker latewood and missing or extra rings. [Reading Between the Rings, sheets 1–3](https://gml.noaa.gov/outreach/info_activities/pdfs/PSA_tree_rings.pdf) illustrates uneven growth around a trunk. The card adapts these observations to one visible surface and three directions. Ring widths alone cannot establish the tree's age or the cause of uneven growth.

## 🔬 Checked science

- A tree adds one ring of wood for each year of growth.[^1]
- One light band and one dark band make a ring.[^2] The source calls them earlywood and latewood; the card says "usually" because missing or extra rings occur, as the README notes.
- In a good year the ring grows wider.[^3] Narrow rings may also come from drought or disease, so ring width alone does not prove the cause.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Tree rings on a stump* and revise the trial instructions.
- **v1.1** — Add checked-science sources and clarify the ruler measuring steps.
- **v1.0** — Introduce *Tree rings on a stump* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Be a Tree Ring Detective, NOAA National Ocean Service. <https://oceanservice.noaa.gov/education/dyw-tree-detective.html>. "Each ring corresponds to one year of growth." Fetched 2026-12-15.

[^2]: Be a Tree Ring Detective, NOAA National Ocean Service. <https://oceanservice.noaa.gov/education/dyw-tree-detective.html>. "“earlywood” appears light in color and its cells have thin walls; “latewood” appears dark in color" Fetched 2026-12-15.

[^3]: Be a Tree Ring Detective, NOAA National Ocean Service. <https://oceanservice.noaa.gov/education/dyw-tree-detective.html>. "If the rings are wide, then conditions were probably favorable for tree growth." Fetched 2026-12-15.
