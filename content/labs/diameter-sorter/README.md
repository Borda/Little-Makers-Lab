# ⚽ Sorting by diameter

What is the smallest hole that lets each ball through? The [track switch](../marble-diverter/README.md) chooses a route by moving a flap. Here the holes stay in place and the same three size thresholds apply to every ball. Grain grading sieves likewise separate material with known openings.[^3]

## 🧪 Family trial

Use a stable indoor table. The child cuts three paper circles from the pattern and traces them onto stiff cardboard. Each circle carries a line through its centre. Its end meets a mark 3, 11 or 21 cm from one short edge, which leaves 2 cm between the openings. A child without a printer draws the same circles with a compass. The adult cuts the cardboard to size and the openings on a mat and puts the knife away before the tests. Tape one long edge to the back wall of the open box so the lid lifts to retrieve each ball. The lid of a shoebox at least 33 cm long works without tape. Stop if the lid bends.

Make three tightly crumpled, fully taped scrap-paper balls. The estimate of 20 sheets of A4 covers the balls and the roll in the last challenge and depends on how firmly the paper is crumpled. Measure each ball between two upright books in two directions, because a ruler held against a round side misses the widest place. Keep each ball at least 5 cm across and use no detachable pieces. The U.S. small ball definition uses a 44.4 mm limit.[^4] The 5 cm minimum here is a project design choice.

The child writes a guess for every ball before the first drop. Lower the ball to the centre of one opening at a time in increasing order and release it without pushing. If it stays in place, move to the next wider hole. Lift the lid and retrieve the ball after a drop. The last challenge keeps one paper roll, 5 cm wide and 8 cm long, and changes only the way it is turned. Lying flat it measures 9.4 cm from corner to corner, so it still clears the 10 cm hole. Reclaimed cardboard, a box and scrap paper with about CZK 5–20 of tape are sufficient. Ages 7–12 and 40 minutes are estimates: about 10 minutes for the circles, 5 for the adult’s cuts and the lid, 15 for the balls and 10 for the test.

## 📐 Model

The [model](scripts/diameter_sorter.py) checks the fixed aperture walls and compares them with the three finished sphere meshes. The balls wait in mixed order, so the opening picture does not pair them with their holes. The smallest unobstructed space from an aperture edge to a box wall is 0.35 cm, and the 11 cm box clears the 9 cm ball inside. The static fit check gives first openings of 6, 8 and 10 cm for balls measuring 5, 7 and 9 cm. This gives 1 cm of diametral clearance in each first passing combination. Cut tolerances, paper roundness, hinge handling and the family print remain for a physical trial.

## 🔬 Checked science

- A diameter is a chord through the centre of a circle, so it is the widest straight distance across the ball or hole.[^1]
- A coin machine uses a slot sized to a coin's diameter to sort coins.[^2] The source also says the machine identifies a coin by its material, so the card says only that such machines use diameter too.
- U.S. corn grading uses sieves with round holes of two specified diameters.[^3] The card uses three larger openings so children can see which balls fit.
- The U.S. small-ball threshold is a 44.4 mm diameter, so the 5 cm minimum ball here stays above it.[^4] The factsheet states the diameter only; the 5 cm minimum is a design choice of this lab.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Magnetic Sorter*. Set the time to 40 minutes instead of 30. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v3.0** — Add the printable *Three circles for the lid* sheet and revise the illustrated instructions.

- **v2.0** — Add family play and discovery tasks to *Sorting by diameter* and revise the trial instructions.

- Drop cutting and craft supervision links and keep the practical notes.

- **v1.1** — Cite the US corn grading standard for round sieve openings.

- **v1.1** — Add checked-science sources and an adult-set compass step for drawing the circles.

- **v1.0** — Introduce *Sorting by diameter* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: United States Standards for Corn, 7 CFR § 810.402(g), U.S. Department of Agriculture, via Cornell Law School’s Legal Information Institute. <https://www.law.cornell.edu/cfr/text/7/810.402>. "A metal sieve 0.032 inch thick with round perforations 0.1875 (12/64) inch in diameter" Fetched 2026-12-15.

[^4]: Child Safety Protection Act Fact Sheet, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/282.pdf>. "Any ball with a diameter of 1.75 inches (44.4mm) or less that is intended for use by children younger than 3 years of age." Fetched 2026-12-15.

[^1]: 7.2: Circles, Elementary College Geometry, LibreTexts Mathematics. <https://math.libretexts.org/Bookshelves/Geometry/Elementary_College_Geometry_(Africk)/07:_Regular_Polygons_and_Circles/7.02:_Circles>. "A diameter is a chord which passes through the center." Fetched 2026-12-15.

[^2]: How a Coin Tester Works, MIT course 2.972. <https://web.mit.edu/2.972/www/reports/coin_tester/coin_tester.htm>. "Each sorting weigher is pivoted and contains a slot dimensioned to diameter of specific coin." Fetched 2026-12-15.
