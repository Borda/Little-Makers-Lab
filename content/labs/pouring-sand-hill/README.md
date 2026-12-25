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

- A sand pile has a steepest slope that it may not exceed.[^1] The model uses 33 degrees, inside the range that another textbook page gives for dry grains that are not very angular.[^5] This is a design choice.
- Grains poured onto a full slope set off a slide, and the slide makes the slope less steep.[^2] The card applies the same limit to a slope made steeper by scraping at its foot. The same page names undercutting the base of a slope, for example by a stream, as a possible cause of failure.[^6] It does not describe scraping with a finger, so for that step: unable to verify.
- Ants slide down the steep sand of an antlion's pit.[^3]
- Wet sand holds a steeper slope than dry sand.[^4]

## 📝 Changelog

- **v1.1** — Correct the English wording of the table and the adult help. Redraw the walkthrough.
- **v1.0** — Replace sources that the link check cannot open and check the supporting notes.
- **v1.0** — Introduce *Mug mountain* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [LibreTexts, An Introduction to Geology, Slope Strength](https://geo.libretexts.org/Courses/California_State_University_Los_Angeles/Book%3A_An_Introduction_to_Geology_%28Johnson_Affolter_Inkenbrandt_and_Mosher%29/11.0%3A_Mass_Wasting/11.01%3A_Slope_Strength): "The steepest angle at which rock and soil material is stable and will not move downslope is called the angle of repose." Fetched 2026-12-24.

[^5]: [LibreTexts, Southard, The Controls on Downslope Movement](https://geo.libretexts.org/Bookshelves/Geography_%28Physical%29/The_Environment_of_the_Earth%27s_Surface_%28Southard%29/10:_Mass_Wasting/10.02:_The_Controls_on_Downslope_Movement): "For dry granular materials that are not extremely angular or jagged, the angle of repose lies in the range 30–35°." Fetched 2026-12-24.

[^2]: [LibreTexts, Southard, The Controls on Downslope Movement](https://geo.libretexts.org/Bookshelves/Geography_%28Physical%29/The_Environment_of_the_Earth%27s_Surface_%28Southard%29/10:_Mass_Wasting/10.02:_The_Controls_on_Downslope_Movement): "a surface layer of sand suddenly slides down the slope, thereby decreasing the slope angle." Fetched 2026-12-24.

[^6]: [LibreTexts, Southard, The Controls on Downslope Movement](https://geo.libretexts.org/Bookshelves/Geography_%28Physical%29/The_Environment_of_the_Earth%27s_Surface_%28Southard%29/10:_Mass_Wasting/10.02:_The_Controls_on_Downslope_Movement): "The base of the slope might be undercut, by stream erosion, for example." Fetched 2026-12-24.

[^3]: [University of Colorado Boulder, An ingenious predator digs pit traps](https://www.colorado.edu/asmagazine/2017/06/02/ingenious-predator-digs-pit-traps): "the steep, loose sand gives way so the ant slides to the bottom" Fetched 2026-12-24.

[^4]: [LibreTexts, An Introduction to Geology, Slope Strength](https://geo.libretexts.org/Courses/California_State_University_Los_Angeles/Book%3A_An_Introduction_to_Geology_%28Johnson_Affolter_Inkenbrandt_and_Mosher%29/11.0%3A_Mass_Wasting/11.01%3A_Slope_Strength): "If water is added to the sand, the angle of repose will increase" Fetched 2026-12-24.
