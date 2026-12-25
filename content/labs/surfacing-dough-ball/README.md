# 🫧 Surfacing dough ball

Two equal balls of dough sink in lukewarm water. One is made with yeast. The child guesses with an arrow where each ball will be after 20 minutes, then draws where each one is after 10 and 20 minutes.

## 🔍 Trial design

The lab is for ages 7–12, because the child makes both doughs. The child wakes a teaspoon of dried yeast, about 3 g, in 2 tablespoons of lukewarm water with half a teaspoon of sugar for 10 minutes. The second bowl holds the same water and sugar without yeast. Each bowl then takes 5 tablespoons of plain flour, about 50 g. This makes about 80 g of dough, enough for a ball 5 cm wide. That is much more yeast than bread needs, so that the wait stays short. Meanwhile the child sticks the star on a cup, pours the water and draws the guesses. The adult only checks the temperature and stays close.

The balls must be rolled tightly and sunk at once, because dough that has already risen can float from the start. The dough without yeast is kneaded first, so that no yeast reaches it. A coat of flour keeps the balls from sticking to the cup. The test always lasts 20 minutes, so both balls get the same time. The card allows 40 minutes: 10 for the yeast, 5 for the dough, 20 for the test and 5 for the results and washing hands.

Unable to verify: no allowed source gives the time a ball needs to surface. A physical trial must measure it, and must confirm that both balls sink at first, that the plain ball stays down and that the water stays clear enough to see through, because the coat of flour may cloud it.

The balls for the two older challenges are fresh. The child prepares them in the same way, both with yeast. In cold water or with half the yeast a ball may stay down for the whole 30 minutes. The child then writes that the difference is larger than the time measured.

## 🧰 Supplies and safety

Estimated consumables CZK 10–30. Cups, bowls, spoons and tray return to the kitchen. The list covers the main test and both older challenges, which are two fresh balls each. The main test alone needs 100 g of flour, a teaspoon of yeast and a teaspoon of sugar.

- The FDA advises against raw dough as a craft material for children.[^1] Here the child kneads it as when baking bread, once and for one test, never as play clay. Hands are washed before and after kneading and at the end, nobody tastes the dough and the table is wiped. The adult stays close.
- Do not make the ball smaller than 5 cm. The U.S. rule for toy balls for children under three uses a hole of 44.4 mm.[^7] The size alone is no protection, because dough is soft and tears. The suggested age and the adult beside the child are the safeguard. Keep younger siblings away from the balls.
- The water is at most 38 °C. An adult tests it and stays beside it. Wipe up spills at once.
- Do not use the lab with a wheat allergy. Keep the dough away from pets and put it in the bin, not down the drain.

## 📐 Geometry

Run `make model surfacing-dough-ball` from the repository root. The model checks a ball 5 cm wide in a straight cup with an inside width of 8 cm. Water 8 cm deep rises to 9.3 cm when the ball goes in, which leaves 4.3 cm above it. The ball may swell to 1.3 times its volume and still has at least 1 cm of free width and 1 cm below the rim. A tapered cup is narrower at the bottom, so check that the ball lies freely on its floor.

## 🔬 Checked science

- Yeast is alive.[^2]
- Yeast wakes in warm water, feeds on sugars in the flour and releases the gas that makes bread rise.[^3] [^4]
- The dough holds this gas in bubbles.[^5]
- An object floats when its average density is less than that of the fluid around it.[^6] The card says that the dough is lighter than an equally big piece of water.

## 📝 Changelog

- **v1.1** — Redraw the walkthrough.
- **v1.0** — Introduce *Surfacing dough ball* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [U.S. Food and Drug Administration, flour is a raw food](https://www.fda.gov/consumers/consumer-updates/flour-raw-food-and-other-safety-facts): "Also, don’t let children use raw dough for crafts or “play clay.”" Fetched 2026-12-24.

[^7]: [16 CFR 1500.18, Cornell Law School](https://www.law.cornell.edu/cfr/text/16/1500.18): "passes, in any orientation, entirely through a circular hole with a diameter of 1.75 inches (44.4 mm.)". Fetched 2026-12-24.

[^2]: [Exploratorium, bread science](https://annex.exploratorium.edu/cooking/bread/bread_science.html): "Yeast, on the other hand, is a live, single-celled fungus." Fetched 2026-12-24.

[^3]: [Exploratorium, bread science](https://annex.exploratorium.edu/cooking/bread/bread_science.html): "This organism lies dormant until it comes into contact with warm water." Fetched 2026-12-24.

[^4]: [Exploratorium, bread science](https://annex.exploratorium.edu/cooking/bread/bread_science.html): "yeast begins feeding on the sugars in flour, and releases the carbon dioxide that makes bread rise". Fetched 2026-12-24.

[^5]: [Exploratorium, bread science](https://annex.exploratorium.edu/cooking/bread/bread_science.html): "This gum-like substance fills with thousands of gas bubbles as the yeast goes to work during rising." Fetched 2026-12-24.

[^6]: [OpenStax, College Physics 2e, section 11.7](https://openstax.org/books/college-physics-2e/pages/11-7-archimedes-principle): "If its average density is less than that of the surrounding fluid, it will float." Fetched 2026-12-24.
