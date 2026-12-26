# 🪮 Static electricity with a comb

How close must a comb come before a loose scrap of tissue jumps? This chapter 17 card tests the pull of a charged comb across an air gap. [Magnet and clip](../magnet-layers/README.md) instead tests a magnet lifting steel through layers of card. Here the child watches for the first upward jump before contact.

## 🧪 Family trial

Work indoors on a dry table away from draughts. The child cuts a 4 × 4 cm square from thin card, such as an empty tea box, draws lines 1, 2 and 3 cm from the lower edge and folds it across the lines. Opened like a book, the card stands without a helper. Tear three similar squares of about 5 × 5 mm from one ply of tissue. Keep the two spares away from the test area.

1. Predict yes or no for each height. Lay one scrap flat beside the card, under the middle of the teeth.
2. Run the same plastic comb gently through the same patch of dry hair five times. Hold it by the end with the teeth pointing down. Start well above the highest line, look along the line at eye level and lower slowly to 3 cm. Wait two seconds.
3. Record yes for a jump during the approach or the wait, even if the scrap falls back. If it only slides or stays put, record no. Discard that trial if the comb touches the table or a draught moves the scrap. Clear the teeth and repeat with a fresh scrap and five new strokes at 2 cm and at 1 cm.
4. Compare the highest successful line with the predictions. A jump on the way down only tells us it happened by that line. It gives no exact threshold. If nothing jumps, record three no answers and try again on a drier day.

[TeachEngineering](https://www.teachengineering.org/activities/cub_electricity_lesson01_activity1) attracts cereal with a charged comb.[^5] [NZCER](https://arbs.nzcer.org.nz/resources/magic-comb) recommends dry days.[^6] The loose tissue, scale, stroke count, wait and heights are design choices. Equal strokes do not guarantee identical charge. Humidity, residual charge and torn edges may change the result.

## 🧑 Safety and supplies

Use only the child’s own comb. The hygiene reason is unable to verify, because the health page refused the request. Stop if the comb catches or pulls. Keep the scraps away from younger siblings and clear them away afterwards.

Allow about 15 minutes for ages 7–12. The child does every step alone. Estimated extra cost is CZK 0 with a tissue, an empty tea box, a personal plastic comb, a ruler, scissors and a pencil already at home. No purchase or local price was checked.

## 📐 Geometry

The [model](scripts/static_comb.py) reads [centimetres](dimensions.yaml). Running `make model static-comb` checks all 25 tooth tips of the 11 cm comb at 3.00, 2.00 and 1.00 cm above the tabletop against the three card lines. The middle tooth aligns with the centre of a flat 0.50 cm square. Both halves of the folded card, the paper and the lying comb rest on the table. The openings show the parts before the test. The small drawings enlarge the paper for legibility and the hands are drawn smaller than life, so they do not hide the line.

The geometry check covers placement only. Charge, jumping, print usability and a child following the steps still need trials.

## 🔬 Checked science

- Rubbing two materials together moves electrons from one to the other, so both end up charged.[^1] The source does not say which way the electrons go between hair and a plastic comb, so the card says “between your hair and the comb”.
- A charged comb can lift neutral paper.[^7] The charges in the paper separate.[^2] Paper is an insulator, so its charges only shift a little, and the card stays at “pulls the scrap”.
- The electric force gets weaker with distance.[^3] The source gives the rule for point charges. A comb pulling a neutral scrap follows a more complicated law, so the card only says “harder up close”.
- The scrap leaves the table when the upward pull is larger than its weight, because motion follows the net force.[^8]
- Static cling in a clothes dryer comes from rubbing.[^4]

## 📝 Changelog

- **v3.1** — Move the comb closer to the card and bring both closer in the opening picture.
- **v3.0** — Add a simpler start and a link to *Charged paper pendulum*. Redraw the illustrations in the shared style. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Static electricity with a comb* and revise the trial instructions.
- **v1.2** — Add checked-science sources and replace the electrostatics links with TeachEngineering and NZCER.
- **v1.1** — Use regular spaces in the English title so PDF bookmarks display it correctly.
- **v1.0** — Introduce *Static electricity with a comb* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^5]: Static Cling, TeachEngineering (University of Colorado Boulder). <https://www.teachengineering.org/activities/cub_electricity_lesson01_activity1>. "Expect the cereal to swing toward the comb" Fetched 2026-12-24.

[^6]: Magic comb, NZCER Assessment Resource Banks. <https://arbs.nzcer.org.nz/resources/magic-comb>. "Static electricity experiments work the best on dry days." Fetched 2026-12-24.

[^1]: Static Electricity and Charge: Conservation of Charge, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge>. "When a piece of amber is rubbed with a piece of silk, the amber gains more electrons, giving it a net negative charge." Fetched 2026-12-15.

[^7]: Conductors and Insulators, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/18-2-conductors-and-insulators>. "If you run a plastic comb through your hair, the charged comb can pick up neutral pieces of paper." Fetched 2026-12-24.

[^2]: Conductors and Insulators, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/18-2-conductors-and-insulators>. "Polarization is the separation of charges in an object that remains neutral." Fetched 2026-12-15.

[^3]: Coulomb’s Law, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/18-3-coulombs-law>. "the decrease of force with distance" Fetched 2026-12-15.

[^8]: Newton’s Second Law of Motion, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/4-3-newtons-second-law-of-motion-concept-of-a-system>. "a net external force causes acceleration" Fetched 2026-12-24.

[^4]: Static Electricity and Charge: Conservation of Charge, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge>. "Static cling generated in a clothes dryer and the attraction of straw to recently polished amber also result from rubbing." Fetched 2026-12-15.
