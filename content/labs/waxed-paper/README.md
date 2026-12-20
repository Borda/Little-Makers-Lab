# 🖍️ Waxed paper

Does a drop still stand above the sheet after 30 seconds? The child colours one half of a sheet and tests the two surfaces side by side. The three pairs test the effect of a coating on wetting. They do not measure how much water a sheet can hold.

## 💧 Family trial

Use one flat, uncoated, absorbent sheet, such as a scrap of plain drawing paper. Place it horizontally on a washable kitchen table. Cover the right half evenly with a cold wax crayon. Use one plastic dropper throughout, or let single drops fall from the same teaspoon edge. Keep the water, drop height and waiting time alike. Test one spot at a time, left then right in each row. Look across the surface after 30 seconds and record whether a bead still projects above the paper. A damp mark alone counts as no.

Coated paper, a water-soluble crayon or gaps between strokes can make results hard to interpret. Accept matching results. If a spill reaches the other sites, stop, dry the table and start with fresh paper. To test more wax, repeat on the same kind of paper with a second pass over the right half. No physical or child trial is recorded yet. Check whether the paper shows a clear difference in the chosen time and whether children can judge the profile from the side.

## 📐 Model

The [local model](scripts/waxed_paper.py) uses the [dimensions in centimetres](dimensions.yaml). Running `make model waxed-paper` confirmed a 15 × 10 cm sheet with a 7.5 cm wide coating on the right, three rows spaced 3 cm apart and six separate contacts with the appropriate surfaces. The drops are 0.56 cm across and 0.24 cm high. The opening shows all six starting positions together. The smaller diagram illustrates a possible contrast between a damp patch and a raised bead. Drop size, paper and wax thicknesses and the crayon are illustration choices. The model cannot predict wetting or establish lasting water resistance.

## 🧰 Supplies and adult help

The 15-minute duration and ages 5–12 with assistance are estimates. Allow about CZK 1–10 for paper, crayon wear and tap water. Reusing a cup, teaspoon and timer adds no purchase cost. These are planning estimates, with no price check or purchase. An adult should help with the water, use a small amount and wipe spills promptly. Use an age-appropriate children's crayon as directed on its label. No heating or cutting is needed.

## 📚 Sources

- [Harn Museum of Art, Watercolor Resist Painting](https://harn.ufl.edu/resources/watercolor-resist-painting/) shows how wax crayon marks repel the water in watercolour paint. The card compares plain water drops on coated and uncoated halves of the same sheet after 30 seconds.
- [Sesame Workshop, Science Experiments Using Water](https://sesameworkshop.org/resources/science-experiments-using-water/) describes adult help and the contrast between a bead on waxed paper and water soaking into absorbent paper.
- Use labelled children's crayons. Follow the [family water guidance](../../guide/langs/en.md) during the trial.

## 🔬 Checked science

- A drop on waxed paper stays a drop because the wax repels the water and the water sticks to itself.[^1] The source uses wax paper, not a wax crayon layer, so gaps in the crayon can still let water through.
- Absorbent paper soaks the drop in.[^2]
- A drop pulls into a rounded shape because of the cohesive forces of the water surface.[^3]
- Drops can seep through gaps in the wax: unable to verify, no allowed source found.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Waxed paper* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Refresh the sources and supporting notes for *Waxed paper*.
- **v1.1** — Add checked-science sources on drop shape and seepage through wax gaps.
- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Waxed paper* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Science Experiments Using Water, Sesame Workshop. <https://sesameworkshop.org/resources/science-experiments-using-water/>. "The wax paper repels the water, and the water molecules continue to stick to themselves" Fetched 2026-12-15.

[^2]: Science Experiments Using Water, Sesame Workshop. <https://sesameworkshop.org/resources/science-experiments-using-water/>. "The paper towel attracts the water and it soaks in." Fetched 2026-12-15.

[^3]: 11.8 Cohesion and Adhesion in Liquids: Surface Tension and Capillary Action, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/11-8-cohesion-and-adhesion-in-liquids-surface-tension-and-capillary-action>. "Cohesive forces between molecules cause the surface of a liquid to contract to the smallest possible surface area." Fetched 2026-12-15.
