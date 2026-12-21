# ✂️ Cardboard scissor lift

Compare platform heights when the lower rails of one moving X are 13, 11 and 9 cm apart. The strips turn at a shared central pin. The upper rails support an empty platform. The [hydraulic lift](../hydraulic-lift/) transfers motion with water. The [crank and piston](../piston-crank/) moves a slider by turning a crank.

## 🧪 Family trial

1. On a clear indoor table, cut two equal 15 × 2 cm strips and one 18 × 8 cm platform from stiff cardboard. Round the strip ends into semicircles. Trim four paper drinking straws to 8 cm. Mark the centre of each strip. An adult makes the holes. Insert a split pin loosely through the overlap and tape its folded legs to the back strip. Verify that both strips swing freely.
2. Keep the strips face to face. Tape a straw across each short end, with the straw touching the end edge, its length pointing through the flat faces. Centre each straw so an end sticks out well beyond the cardboard on both sides. With the lower straws on the table, lay the platform flat across the upper two straws. Tape its underside to one of the upper straws. Leave the other upper straw free to slide underneath.
3. Predict each platform height. Hold only the exposed ends of the bottom straws and put their centres 13 cm apart. An adult reads the vertical height from the table to the top of the deck while the child holds the model still. Move both bottom straws in by 1 cm each to reach a 11 cm spacing, then repeat for 9 cm. Leave the platform empty. Compare all three heights with the predictions.

## 📐 Geometry

The [model](scripts/scissor_lift.py) uses [nominal centimetre dimensions](dimensions.yaml). The 15 cm strips touch the 0.8 cm diameter rails at their ends, giving 15.8 cm between rail centres on a strip. The geometry checks all three poses and retains the middle one for the opening. The nominal platform heights are 10.00, 12.36 and 14.01 cm. The tightest clearance between a rounded strip end and the table is 0.20 cm at the 13 cm spacing. The grip at each end of a straw extends 3.74 cm beyond the nearest cardboard face. The 9 cm minimum trial spacing leaves 8.2 cm of clear space between the outside edges of the lower straws. The pivot itself closes like a pair of scissors and must stay clear of fingers.

The model assumes straight strips and coincident rail axes at either end of each strip. Paper straw compression, tape strength, friction and sideways wobble are pending a physical build. Family and print trials are pending.

## 🧰 Supplies and safety

Reuse stiff packaging card and paper straws. Allow an estimated CZK 5–20 for a split pin, straws and tape from household supplies and CZK 0 for borrowed scissors and a ruler. Use foldable split pins with short legs. An adult pierces the card, folds and covers the metal legs and puts the parts away after the test. Stop if the strips snag or a join peels. Keep fingers and objects away from the pivot and the space below the deck. Use an empty deck and keep small parts away from toddlers. The full-size hazard informed the choice to grip outside the linkage. [JLG 260MRT operation and safety manual, crushing and collision hazards](https://csapps.jlg.com/OnlineManuals/Manuals/JLG/JLG%20Scissor%20Lifts/260MRT/Operation%20Manual/SN%200200000100%20to%200200269760/3121219_J_260MRT_JLG_Operation_English.pdf#page=19) · [Health Canada toy safety tips](https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html)

## 💡 Background

The cross pin joins the two strips halfway up. The horizontal distance and the height are two perpendicular sides of a triangle whose diagonal stays the same length. When the bottom rails come closer, the strips stand steeper and the top rails push the platform up. The open-top mechanism here uses one crossed pair and a lightweight deck so a child can see both motions. [University of Wyoming description of scissor lifts, p. 4](https://www.uwyo.edu/safety/_files/docs/plans/aerialscissorlifts.pdf#page=4) · [OpenStax on the Pythagorean theorem](https://openstax.org/books/prealgebra-2e/pages/9-3-use-properties-of-angles-triangles-and-the-pythagorean-theorem) · [Height calculation for this lift](scripts/scissor_lift.py)

## 🔬 Checked science

- A scissor lift raises its platform with crossed beams that work like scissors.[^1]
- Bringing the bottom rails closer makes the strips stand up and lifts the deck: unable to verify. No allowed source was found in two attempts. The nominal heights of 10.00, 12.36 and 14.01 cm in the lab geometry model support it for this card.
- A garage jack lifts a car this way: unable to verify for the scissor shape.[^2] The source supports a screw jack lifting the corner of a car. It does not cover scissor-shaped jacks, so "this way" is stronger than the source. Listed for the family.

## 📝 Changelog

- **v3.0** — Add the printable *Lift strips and track* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Cardboard scissor lift* and revise the trial instructions.
- **v1.2** — Replace the unavailable scissor lift definition with university safety guidance.
- **v1.2** — Replace inaccessible sources for *Cardboard scissor lift* and update the supporting notes.
- **v1.2** — Add checked-science sources and reword the height-reading steps.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cardboard scissor lift* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Aerial Work Platforms and Scissor Lifts, University of Wyoming Safety Office, p. 4. <https://www.uwyo.edu/safety/_files/docs/plans/aerialscissorlifts.pdf#page=4>. "the lifting mechanism moves the work platform straight up and down using crossed beams functioning in a scissor-like fashion." Fetched 2026-12-20.

[^2]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "The screw shown here is used to lift very heavy objects, like the corner of a car or a house a short distance." Fetched 2026-12-15.
