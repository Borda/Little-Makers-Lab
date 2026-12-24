# 🧪 Mug mountain

## 🔍 Trial design

A mug of dry sand poured onto one spot makes a cone. The child parks a toy car at its foot, first leaves the hill alone and then changes the slope in two ways: a second mug poured onto the top, and three scrapes with a finger at the foot on the side away from the car. A circle or a dot answers one question for all three, whether the sand slides, so no reading or measuring is needed. The car shows whether the foot of the hill moves outwards.

With a slope of 33 degrees, 250 ml of sand makes a hill about 14 cm wide and 5 cm tall. With 500 ml it is about 18 cm wide and 6 cm tall. The foot should therefore move about 2 cm outwards and reach a car parked against it. Both hills fit a 40 × 30 cm tray.

The sand must be dry. Bought play sand is often damp and a scraped hollow then stays open, so the adult spreads it out to dry beforehand. A physical trial must confirm the drying time, the pouring from a mug by a young child, the size of the slides and the reach of the second mug.

The oldest group wets the sand last, because damp sand holds a steeper slope. It then has to dry again.

Everything except the sand comes from home. About 1 kg of play sand costs an estimated CZK 10–50 and can be used again. The hill takes about 3 minutes, the two tests about 5 and one challenge about 5.

## 📐 Geometry

Run `make model pouring-sand-hill` from the repository root. The model derives both hills from the mug volume and a slope of 33 degrees. It also checks that both fit the tray, that the car is longer than a child's mouth, clears the first hill and stands within reach of the second, that the mug holds 250 ml and that no parts overlap.

## 🔬 Checked science

- A sand pile has a steepest slope that it may not exceed.[^1] The model uses 33 degrees, slightly less than the 35 degrees that the same page lists for a pile of dry sand. This is a design choice.
- Grains poured onto a full slope set off a slide, and the slide makes the slope less steep.[^2] The card applies the same limit to a slope made steeper by scraping at its foot. The page does not describe scraping, so for that step: unable to verify.
- Ants slide down the steep sand of an antlion's pit.[^3]
- Wet sand holds a steeper slope than dry sand.[^4]

## 📝 Changelog

- **v1.0** — Introduce *Mug mountain* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [Sand and Granular Materials, Dartmouth](https://cushman.host.dartmouth.edu/books/PracticalFM/Chap16.pdf): "The maximum slope just prior to an avalanche is a critical slope in the sense that it may not be exceeded." Fetched 2026-12-24.

[^2]: [Sand and Granular Materials, Dartmouth](https://cushman.host.dartmouth.edu/books/PracticalFM/Chap16.pdf): "Such an avalanche reduces the slope of the pile and in so doing restores some degree of equilibrium to the pile." Fetched 2026-12-24.

[^3]: [Sand and Granular Materials, Dartmouth](https://cushman.host.dartmouth.edu/books/PracticalFM/Chap16.pdf): "The unfortunate ants slide with a small sand avalanche into the center hole to be eaten by the waiting antlion". Fetched 2026-12-24.

[^4]: [Sand and Granular Materials, Dartmouth](https://cushman.host.dartmouth.edu/books/PracticalFM/Chap16.pdf): "Wetness causes cohesion between grains, allowing for much steeper angles of repose, all the way to vertical." Fetched 2026-12-24.
