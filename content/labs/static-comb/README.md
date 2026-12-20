# 🪮 Static electricity with a comb

How close must a comb come before a loose scrap of tissue jumps? This chapter 17 card tests the pull of a charged comb across an air gap. [Magnet and clip](../magnet-layers/README.md) instead tests a magnet lifting steel through layers of card. Here the child watches for the first upward jump before contact.

## 🧪 Family trial

Work indoors on a dry table away from draughts. Prepare an upright 2 × 4 cm piece of thin card with marks 1, 2 and 3 cm from the lower short edge. Tear three similar squares of about 0.5 × 0.5 cm from one ply of tissue. Keep the two spares away from the test area.

1. Predict yes or no for each target height. An adult steadies the card and watches the tooth tips from the side. Lay one scrap flat under the middle of the comb.
2. Run the same plastic comb gently through the same patch of dry hair five times. Hold the spine level with teeth pointing down. Start well above the highest mark and lower slowly to 3 cm. Wait two seconds.
3. Record yes for a jump during the approach or the wait, even if the scrap falls back. If it only slides or stays put, record no. Discard that trial if the comb touches the table or a draught moves the scrap. Clear the teeth and repeat with a fresh scrap and five new strokes for each of the 2 cm and 1 cm trials.
4. Compare the highest successful mark with the predictions. A jump on the way down only tells us it happened by that mark. It gives no exact threshold. If nothing jumps, record three no answers and try again on a drier day.

[TeachEngineering](https://www.teachengineering.org/activities/cub_electricity_lesson01_activity1) uses dry hair and a suspended cereal loop to explore electric forces and distance. [NZCER](https://arbs.nzcer.org.nz/resources/magic-comb) recommends dry conditions. Our loose tissue, scale, stroke count, wait and heights are design choices. Equal strokes do not guarantee identical charge. Humidity, residual charge and torn edges may change the result.

## 🧑 Safety and supplies

Use only the child’s own comb, following [CDC hair hygiene guidance](https://www.cdc.gov/hygiene/about/hair-and-scalp-hygiene.html). Stop if it catches or pulls. The adult can supply a scrap of clean tea carton with even edges. Keep the scraps away from younger siblings and clear them away afterwards.

Allow about 15 minutes for ages 7–12. Estimated extra cost is CZK 0 with leftover tissue and card, a personal plastic comb, a ruler and a pencil already at home. No purchase or local price was checked.

## 📐 Geometry

The [model](scripts/static_comb.py) reads [centimetres](dimensions.yaml). Running `make model static-comb` checked all 31 tooth tips of the 11 cm comb at 3.00, 2.00 and 1.00 cm above the tabletop against the three card marks. The middle tooth aligns with the centre of a flat 0.50 cm square. The card and paper rest on the table. The openings show the 2 cm setup. The small comparison simplifies the teeth and enlarges the paper for legibility.

The geometry check covers placement only. Charge, jumping, print usability and a child following the steps still need trials.

## 🔬 Checked science

- Rubbing two materials together moves electrons from one to the other, so both end up charged.[^1] The source does not say which way the electrons go between hair and a plastic comb, so the card now says “between your hair and the comb”.
- A charged object pulls on a neutral piece of paper without touching it, because the charges in the paper separate.[^2] The source shows polarization on metal spheres and an electroscope. Paper is an insulator, so its charges only shift a little inside each atom, and the card stays at “pulls the paper”.
- The electric force gets weaker with distance, so the paper jumps sooner when the comb is close.[^3] The source gives the rule for point charges (it falls as 1 over distance squared). A comb pulling a neutral scrap follows a steeper, more complicated law, so the card only says “harder up close”.
- Static cling in a clothes dryer comes from rubbing, as does a comb attracting bits of material.[^4] The source names clothes in a dryer, not hair on a jumper. The same rubbing cause applies.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Static electricity with a comb* and revise the trial instructions.
- **v1.2** — Add checked-science sources and replace the electrostatics links with TeachEngineering and NZCER.
- **v1.1** — Use regular spaces in the English title so PDF bookmarks display it correctly.
- **v1.0** — Introduce *Static electricity with a comb* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Static Electricity and Charge: Conservation of Charge, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge>. "When a piece of amber is rubbed with a piece of silk, the amber gains more electrons, giving it a net negative charge." Fetched 2026-12-15.

[^2]: Conductors and Insulators, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/18-2-conductors-and-insulators>. "Polarization is the separation of charges in an object that remains neutral." Fetched 2026-12-15.

[^3]: Coulomb’s Law, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/18-3-coulombs-law>. "the decrease of force with distance" Fetched 2026-12-15.

[^4]: Static Electricity and Charge: Conservation of Charge, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge>. "Static cling generated in a clothes dryer and the attraction of straw to recently polished amber also result from rubbing." Fetched 2026-12-15.
