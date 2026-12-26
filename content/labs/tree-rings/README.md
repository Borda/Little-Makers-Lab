# 🌳 Tree rings on a stump

Which ring is widest on three sides of the same stump? The child transfers the boundaries to straight paper strips. Each gap between marks shows how much wood grew along that radius.

## 🧪 Family trial

Use the full-size [template](drawings/craft.svg) at a table or a small existing garden stump with a visible centre and continuous rings. Check permission, site rules and weather first. Use the template if it rains, the ground is slippery or the surface is rough. The [CPSC handbook, section 3.4](https://www.cpsc.gov/s3fs-public/325_PublicPlaygroundSafetyHandbook2025_7-30-25.pdf#page=30) recommends smooth wood free of splinters for children. Apply that check before placing paper on the stump. Leave the wood untouched by tools and take all strips home.

1. Cut three strips, 10 × 2 cm, and letter them A, B and C. A bigger stump needs longer strips. Guess the widest ring for each side.
2. Start a long edge at the centre of the innermost ring. Mark where the outer edge of each dark band meets the strip. Stop at the bark or after the fifth mark. The first gap starts at the paper corner.
3. Number the gaps outwards from one. Find the widest by eye and measure only that one. Enter its number and width in millimetres. If two gaps look equal, measure and record both. Turn strip B over for the fourth side in the older challenge.

Allow about 25 minutes for ages 7–12: 5 for the strips, 5 for each side and 5 for comparing and talking. Reusing a sheet of scrap paper, a pencil, scissors and a millimetre ruler gives an estimated extra cost of CZK 0, excluding printing. No purchase or family trial has been recorded.

## 📐 Model and proof

The [model](scripts/tree_rings.py) uses [illustrative dimensions](dimensions.yaml) in centimetres. The template and the drawings use the same radii, and the template prints them at full size. Only the four small step pictures show a different stump, so they do not give away the widest ring of the template. The 10 × 2 cm strip starts at the centre on the 4 cm high face. The Blender check measured each dark boundary against the corresponding pencil tick, including the 0.012 cm paper thickness. All three placements passed. Only strip A remains in the view, without its ticks, so the opening does not give the widest ring away.

| Strip | Side in the model | Successive widths (mm) | Widest ring from centre (ordinal) |
| ----- | ----------------- | ---------------------- | --------------------------------- |
| A     | Right             | 12, 30, 15, 15         | 2nd                               |
| B     | Ahead             | 12, 18, 26, 16         | 3rd                               |
| C     | Left              | 12, 10, 24, 28         | 4th                               |

Ring 2 is 20 mm wider on side A than on side C. On the fourth side, opposite B, the calculated widths are 12, 22, 13 and 27 mm, so ring 4 is the widest. The illustration deliberately exaggerates uneven growth for visibility. Real stumps have more and narrower rings, and one ring may be the widest on every side.

## 💡 Sources

[NOAA’s Be a Tree Ring Detective](https://oceanservice.noaa.gov/education/dyw-tree-detective.html) explains lighter earlywood, darker latewood and missing or extra rings. [Reading Between the Rings, sheets 1–3](https://gml.noaa.gov/outreach/info_activities/pdfs/PSA_tree_rings.pdf) illustrates uneven growth around a trunk. The card adapts these observations to one visible surface and three sides. Ring widths alone cannot establish the tree's age or the cause of uneven growth.

## 🔬 Checked science

- A tree adds one ring of wood for each year of growth.[^1] The newest ring lies next to the bark.[^4]
- One light band and one dark band make a ring.[^2] The source calls them earlywood and latewood. Missing or extra rings occur, as noted above.
- In strong wind the wood grows faster on one side, so the same ring is wider there.[^3] The source also names leaning trunks. Simplified: the card gives wind as one cause and does not say why a particular stump grew unevenly.

## 📝 Changelog

- **v3.1** — Highlight the same ring on the slice and on both strips.
- **v3.0** — Add a simpler start and a link to *Buds on a twig*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Tree rings on a stump* and revise the trial instructions.
- **v1.1** — Add checked-science sources and clarify the ruler measuring steps.
- **v1.0** — Introduce *Tree rings on a stump* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Be a Tree Ring Detective, NOAA National Ocean Service. <https://oceanservice.noaa.gov/education/dyw-tree-detective.html>. "Each ring corresponds to one year of growth." Fetched 2026-12-15.

[^4]: Be a Tree Ring Detective, NOAA National Ocean Service. <https://oceanservice.noaa.gov/education/dyw-tree-detective.html>. "the youngest rings are at the outside of the trunk next to the bark" Fetched 2026-12-24.

[^2]: Be a Tree Ring Detective, NOAA National Ocean Service. <https://oceanservice.noaa.gov/education/dyw-tree-detective.html>. "“earlywood” appears light in color and its cells have thin walls; “latewood” appears dark in color" Fetched 2026-12-15.

[^3]: Reading Between the Rings, student sheet 2, NOAA Global Monitoring Laboratory. <https://gml.noaa.gov/outreach/info_activities/pdfs/PSA_tree_rings.pdf>. "its wood would grow faster (wider rings) on the side away from the wind than on the side facing the wind." Fetched 2026-12-24.
