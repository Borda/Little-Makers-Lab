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

- [American Chemical Society, Waterproof Wonders](https://www.acs.org/education/activities/waterproof-wonders.html) demonstrates applying wax crayon to paper to resist wetting. The card replaces the roof and rain test with equally timed drops on one flat sheet.
- [Sesame Workshop, Science Experiments Using Water](https://sesameworkshop.org/resources/science-experiments-using-water/) describes adult help and the contrast between a bead on waxed paper and water soaking into absorbent paper.
- [US Consumer Product Safety Commission, Art Materials](https://www.cpsc.gov/FAQ/art-materials) covers children's crayons and safety labelling. Follow the [family water guidance](../../guide/langs/en.md) during the trial.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Waxed paper* with Czech and English instructions, printable illustrations and a 3D assembly model.
