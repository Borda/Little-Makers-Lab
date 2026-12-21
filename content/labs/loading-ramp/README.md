# 📦 Loading ramp

How much pull starts the same box moving towards a shelf of books? Change the distance along one board from its foot to the book edge. The box, starting area, elastic loop, pulling direction and 6 cm stack stay the same. The spare cardboard projects beyond the books. The adult holds the support point throughout, especially at the shortest setting where the overhang exceeds half the board.

## 📏 Family trial

Use one stiff, flat 42 × 12 cm strip of packing cardboard. With the short edge on the table as zero, mark the side at 20, 30 and 40 cm. On the first trial place the 20 cm mark directly over the near edge of the top cover. Keep the wide books flat. The board's lower end rests on the table.

1. Tape one end of a thin, undamaged 8 cm loop, measured flat without tension, at the centre of the narrow uphill face of an empty 6 × 5 × 3 cm carton. Start with the back flush with the bottom edge. Draw a 0–10 cm scale beside the loop, zero level with the box front.
2. Predict the loop length in centimetres. Pinch the free tip and pull gently parallel to the slope. The adult reads the scale at the fingers just as the box starts moving. Record this length, including the original 8 cm. A reading of 9 cm would mean 1 cm of extension.
3. Bring the box front to the support mark, steady it and relax the band slowly. Reset the box at the foot before each new span. Compare the three readings with the predictions. If the differences are too small to see, record a tie. Try the optional 25 cm mark between the first two positions.

[From Here to There, Land Explorations, page 7](https://www.rmsc.org/files/resource-library/fromheretothere/edu_TEAMS_here2there_land.pdf#page=7) uses rubber band length to compare pulls up ramps. This version uses a single board, a light box and the instant motion starts. [TeachEngineering’s inclined plane activity](https://www.teachengineering.org/activities/cub_simple_lesson04_activity1) explains how a gentler slope trades distance for force and suggests investigating friction. The same band gives a rough comparison only. Surface friction, a stiff loop and the timing of the reading can mask a small difference.

## 🥽 Preparation

Work at a clear table indoors. Borrow two pairs of safety goggles. Keep faces to the side and use one intact, thin loop. Ease off slowly without letting go if the box slips backwards, the tape lifts, the board shifts or the loop reaches 10 cm. If the box has yet to move, leave the result blank and try a lighter box for all three settings. The 10 cm stop is a design limit for this trial. Avoid any damaged or stiff loop.

The [Education Bureau primary science safety handbook, section 2.8](https://www.edb.gov.hk/attachment/en/curriculum-development/kla/science-edu/pri-sci/PS_Safety_Handbook_Eng_2024.pdf#page=34) covers recoil and thin bands. The [Royal Society of Chemistry materials activity](https://www.abpischools.org.uk/media/qtadsgc5/testing-the-properties-of-materials.pdf#page=2) calls for goggles when testing elastic bands.

Allow an estimated 30 minutes for ages 8–12. With reused packaging and household tape and elastic, estimate CZK 0–10 in consumables. Use existing or borrowed books, a ruler, pencil and goggles. No purchases or family trials have been recorded.

## 📐 Geometry

Running `make model loading-ramp` checked the [Blender meshes](scripts/loading_ramp.py) against the [centimetre dimensions](dimensions.yaml). The board foot met the table and the underside met the top book at 6.00 cm for all spans of 20.00, 30.00 and 40.00 cm. The parcel started at zero on the deck. The band met its front and measured 8.00 cm. The scale aligned with that face at zero and continued in centimetre steps to 10 cm. The saved pose shows the 30 cm span. The straight loop illustrates the measuring direction.

Physical grip, board stiffness, tape adhesion, reading precision and child usability still need a family trial.

## 🔬 Checked science

- Pushing a load up a ramp takes less force than lifting it straight up, so a longer, gentler ramp needs a weaker pull.[^1] The source compares a ramp with lifting. The card’s step from “longer ramp” to “weaker pull” rests on the geometry of the ramp.
- The saving of force is ideal only when friction is negligible, so friction can hide the difference between ramps.[^2] Real ramps have friction, which the card names.
- A pram ramp has a gentle slope for this reason: unable to verify. No allowed source found in two attempts, so the family should decide whether to keep this example.

## 📝 Changelog

- **v2.1** — Clarify when to read the band length and reset the box between slopes.
- **v2.0** — Add family play and discovery tasks to *Loading ramp* and revise the trial heading.
- **v1.1** — Add checked-science sources and reword the ramp steps and the mark sequence.
- **v1.0** — Introduce *Loading ramp* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.5 Simple Machines, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/9-5-simple-machines>. "Pushing a cart up a plane is easier than lifting the same cart straight up to the top using a ladder." Fetched 2026-12-15.

[^2]: 9.5 Simple Machines, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/9-5-simple-machines>. "However, the work done in both cases (assuming the work done by friction is negligible) is the same." Fetched 2026-12-15.
