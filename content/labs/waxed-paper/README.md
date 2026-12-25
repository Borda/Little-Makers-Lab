# 🖍️ Waxed paper

Does a drop still stand above the sheet after 30 seconds? The child colours one half of a sheet and tests the two surfaces side by side, one pair of drops at a time. The three pairs test the effect of a coating on wetting. They do not measure how much water a sheet can hold.

## 💧 Family trial

Use one flat, uncoated, absorbent sheet, such as a scrap of plain drawing paper. An adult first tries a drop on the second sheet, because many papers are treated and may not soak it up within 30 seconds. Place the test sheet horizontally on a washable kitchen table. Divide the sheet with a crayon line and cover one half evenly with a cold wax crayon. Use one plastic dropper throughout, or let single drops fall from the same teaspoon edge. Keep the water, drop height and waiting time alike. Put one drop on the paper and the next on the wax straight away, then wait once for the pair. Look across the surface after 30 seconds and draw a bump or a patch in the table with the crayon, so a child who does not write yet can keep the record. A damp mark alone counts as a patch.

Coated paper, a water-soluble crayon or gaps between strokes can make results hard to interpret. Accept matching results. If a spill reaches the other sites, stop, dry the table and start with fresh paper. The oldest group leaves gaps in the wax on a dry part of the second sheet and guesses the new count. No physical or child trial is recorded yet. Check whether the paper shows a clear difference in the chosen time and whether children can judge the profile from the side.

## 📐 Model

The [local model](scripts/waxed_paper.py) uses the [dimensions in centimetres](dimensions.yaml). Running `make model waxed-paper` confirmed a 15 × 10 cm sheet with a 7.5 cm wide coating on the right, three rows spaced 3 cm apart and six separate contacts with the appropriate surfaces. The drops are 0.56 cm across and 0.24 cm high. The opening shows all six starting positions together. The smaller diagram illustrates a possible contrast between a damp patch and a raised bead. Drop size, paper and wax thicknesses and the crayon are illustration choices. The model cannot predict wetting or establish lasting water resistance.

## 🧰 Supplies and adult help

The 15-minute duration and ages 4–12 are estimates: about 5 minutes to colour the half and three waits of 30 seconds, with time to drip, look and draw. Allow about CZK 1–10 for paper, crayon wear and tap water. Reusing a cup, teaspoon and timer adds no purchase cost. These are planning estimates, with no price check or purchase. An adult should try the paper in advance, pour a small amount of water and wipe spills promptly. Use an age-appropriate children's crayon as directed on its label. No heating or cutting is needed.

## 📚 Sources

- [Harn Museum of Art, Watercolor Resist Painting](https://harn.ufl.edu/resources/watercolor-resist-painting/) shows how wax crayon marks repel the water in watercolour paint. The card compares plain water drops on coated and uncoated halves of the same sheet after 30 seconds.
- [Sesame Workshop, Science Experiments Using Water](https://sesameworkshop.org/resources/science-experiments-using-water/) describes adult help and the contrast between a bead on waxed paper and water soaking into absorbent paper.
- Use labelled children's crayons. Follow the [family water guidance](../../guide/langs/en.md) during the trial.

## 🔬 Checked science

- A drop on waxed paper stays a drop because the wax repels the water and the water sticks to itself.[^1] The source uses wax paper, not a wax crayon layer, so gaps in the crayon can still let water through.
- Absorbent paper soaks the drop in.[^2]
- A drop pulls into a rounded shape because of the cohesive forces of the water surface.[^3]
- Wax keeps water from sticking and covers the leaves of some plants.[^4]
- Drops can seep through gaps in the wax: unable to verify, no allowed source found. The card makes no such claim and leaves it as a test for ages 10–12.

## 📝 Changelog

- **v3.1** — Correct the English wording of the challenges and step 2. Redraw the walkthrough.
- **v3.0** — Add a simpler start and a link to *Material detective*. Set the suggested age to 4–12 instead of 5–12. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Waxed paper* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Refresh the sources and supporting notes for *Waxed paper*.
- **v1.1** — Add checked-science sources on drop shape and seepage through wax gaps.
- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Waxed paper* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Science Experiments Using Water, Sesame Workshop. <https://sesameworkshop.org/resources/science-experiments-using-water/>. "The wax paper repels the water, and the water molecules continue to stick to themselves" Fetched 2026-12-15.

[^2]: Science Experiments Using Water, Sesame Workshop. <https://sesameworkshop.org/resources/science-experiments-using-water/>. "The paper towel attracts the water and it soaks in." Fetched 2026-12-15.

[^3]: 11.8 Cohesion and Adhesion in Liquids: Surface Tension and Capillary Action, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/11-8-cohesion-and-adhesion-in-liquids-surface-tension-and-capillary-action>. "Cohesive forces between molecules cause the surface of a liquid to contract to the smallest possible surface area." Fetched 2026-12-15.

[^4]: 3.3 Lipids, Biology 2e, OpenStax. <https://openstax.org/books/biology-2e/pages/3-3-lipids>. "Because of waxes' hydrophobic nature, they prevent water from sticking on the surface" and "Wax covers some aquatic birds' feathers and some plants' leaf surfaces." Fetched 2026-12-24.
