# ⚽ Sorting by diameter

What is the smallest hole that lets each ball through? The [track switch](../marble-diverter/README.md) chooses a route by moving a flap. Here the holes stay in place and the same three size thresholds apply to every ball. Grain grading sieves likewise separate material with known openings. [U.S. corn grading sieve specifications, § 810.402(g)](https://www.law.cornell.edu/cfr/text/7/810.402)

## 🧪 Family trial

Use a stable indoor table. Cut the three openings across the middle of stiff cardboard with 2 cm between neighbouring cut edges. The adult cuts on a mat and puts the knife away before the tests. Tape one long edge to the matching side of the open box so the lid can lift to retrieve each ball. Stop if the lid bends or the hinge peels.

Make three tightly crumpled, fully taped scrap-paper balls. Check their diameters in two directions to spot obvious flattening and keep each at least 5 cm across. Use only large, light balls with no detachable pieces. The U.S. small ball definition uses a 44.4 mm opening and a gravity test. The 5 cm minimum here is a project design choice. [CPSC small ball factsheet](https://www.cpsc.gov/s3fs-public/282.pdf)

Predict the first suitable hole for each ball, then lower it to the centre of one aperture at a time in increasing order and release without pushing. If it stays in place, lift it out and move to the next hole. Lift the lid and retrieve the ball after a drop. Compare the first opening it fits through with the prediction. In the last challenge, keep all parts the same and start instead at the largest opening. Each ball fits through that opening in the static model. Reclaimed corrugated board, a box and scrap paper with about CZK 5–20 of tape are sufficient. Borrow the marking and cutting tools. Ages 7–12 and 30 minutes are estimates.

## 📐 Model

The [model](scripts/diameter_sorter.py) checks the fixed aperture walls and compares them with the three finished sphere meshes. The smallest unobstructed space from an aperture edge to a box wall is 0.35 cm, and the 11 cm box clears the 9 cm ball inside. The static fit check gives first openings of 6, 8 and 10 cm for balls measuring 5, 7 and 9 cm. This gives 1 cm of diametral clearance in each first passing combination. Cut tolerances, paper roundness, hinge handling and the family print remain for a physical trial.

## 🔬 Checked science

- A diameter is a chord through the centre of a circle, so it is the widest straight distance across the ball or hole.[^1]
- A coin machine uses a slot sized to a coin's diameter to sort coins.[^2] The source also says the machine identifies a coin by its material, so the card's "in a similar way" is accurate and "the same way" would not be.
- U.S. corn grading uses sieves with round holes of two specified diameters.[^3] The card uses three larger openings so children can see which balls fit.
- The U.S. small-ball threshold is a 44.4 mm diameter, so the 5 cm minimum ball here stays above it.[^4] The factsheet states the diameter only; the 5 cm minimum is a design choice of this lab.

## 📝 Changelog

- **v3.0** — Add the printable *Three circles for the lid* sheet and revise the illustrated instructions.

- **v2.0** — Add family play and discovery tasks to *Sorting by diameter* and revise the trial instructions.

- Drop cutting and craft supervision links and keep the practical notes.

- **v1.1** — Cite the US corn grading standard for round sieve openings.

- **v1.1** — Add checked-science sources and an adult-set compass step for drawing the circles.

- **v1.0** — Introduce *Sorting by diameter* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 7.2: Circles, Elementary College Geometry, LibreTexts Mathematics. <https://math.libretexts.org/Bookshelves/Geometry/Elementary_College_Geometry_(Africk)/07:_Regular_Polygons_and_Circles/7.02:_Circles>. "A diameter is a chord which passes through the center." Fetched 2026-12-15.

[^2]: How a Coin Tester Works, MIT course 2.972. <https://web.mit.edu/2.972/www/reports/coin_tester/coin_tester.htm>. "Each sorting weigher is pivoted and contains a slot dimensioned to diameter of specific coin." Fetched 2026-12-15.

[^3]: United States Standards for Corn, 7 CFR § 810.402(g), U.S. Department of Agriculture, via Cornell Law School’s Legal Information Institute. <https://www.law.cornell.edu/cfr/text/7/810.402>. "A metal sieve 0.032 inch thick with round perforations 0.1875 (12/64) inch in diameter" Fetched 2026-12-15.

[^4]: Child Safety Protection Act Fact Sheet, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/282.pdf>. "Any ball with a diameter of 1.75 inches (44.4mm) or less that is intended for use by children younger than 3 years of age." Fetched 2026-12-15.
