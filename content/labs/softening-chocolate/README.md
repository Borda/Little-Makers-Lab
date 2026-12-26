# 🍫 Softening chocolate

Which water bath lets a chocolate curl leave a smear? The [ice experiment](../melting-ice/README.md) changes the material carrying heat. Here the metal stays the same and the starting water temperature changes. The chocolate stays dry throughout.

## 🧪 Family trial

On a level indoor table, use a small flat-bottomed metal bowl heavy enough to stay on the bottom of a larger bowl. The child scrapes three similar thin curls from an unfilled milk chocolate bar onto a plate with the edge of a teaspoon. Keep them at room temperature. An adult prepares the water in advance, lets the room-temperature water stand and pours the lukewarm bath.

1. Put one curl in the small bowl. Stand it in the large bowl. Pour cool water around it to a depth of 1 cm measured from the inside floor of the large bowl. Start timing when the depth is reached.
2. After two minutes, make one light stroke with the back of the spoon. Count a continuous brown streak as a smear. A curl sliding intact or breaking into dry crumbs counts as no smear. Use the same hand and pressure each time.
3. Empty the large bowl. Wipe the bowls and spoon dry and leave them for three minutes to return towards room temperature.
4. Repeat with a fresh curl in room-temperature water, then in lukewarm water. Find the coolest tested bath that produced a smear. Keep all three results even if they agree. If no bath gives a smear, repeat all three with thinner curls and never with hotter water. For the older challenge change only the wait to one minute.

The scraping, three baths, waits and drying add up to about 25 minutes.

The smear test samples three conditions. It cannot establish the temperature inside the chocolate or pinpoint its melting point. Variations in thickness, pressure and cooling of the bath can affect the outcome. The 25-minute duration and ages 7–12 are estimates. Allow approximately CZK 5–20 for the chocolate and water used, assuming household or borrowed equipment. No purchase was priced.

## 🛟 Precautions

An adult checks the wrapper before handling the chocolate and skips the experiment if ingredients or traces could pose an allergy risk. No tasting. See the [Food Standards Agency advice on allergens](https://www.gov.uk/government/publications/food-allergy-and-intolerance-advice-for-consumers/food-allergy-and-intolerance-advice-for-consumers).

An adult prepares the water away from the child. Use at most lukewarm tap water and check it first, adapting the [NHS guidance on avoiding scalds](https://myhv.lgt.nhs.uk/page/accident-prevention/). Never heat the bath to obtain a smear. If the inner bowl floats or tips, stop and choose a more stable bowl. Stop and [dry any spills immediately](https://www.hse.gov.uk/cleaning/topics/slips.htm).

## 📐 Model

The [model](scripts/softening_chocolate.py) checks the [same dimensions](dimensions.yaml) for all temperatures and waiting times. The finished meshes place the metal bowl against the outer bowl floor and the curl against the metal floor. The annular water layer meets both walls, measures 1 cm deep and leaves 1.4 cm of dry rim above the surface. The curl clears the side by 2.45 cm. The strip beside the bowls shows the source of the curl.

The static model establishes fit only. Buoyancy, heat transfer, the smear test, printed output and use by a child remain unverified.

## 💡 Why the texture changes

[Purdue Extension’s guide to tempering](https://extension.purdue.edu/extmedia/FS/FS-153-W.pdf) describes the different melting temperatures of cocoa butter crystals. Table 1 relates the crystal forms to texture, and the introduction explains why tempered chocolate melts near mouth temperature. The fixed wait and single spoon stroke are design choices for observing softening at home.

## 🔬 Checked science

- Chocolate softens because its fat, cocoa butter, melts, and chocolate melts at about the temperature of the mouth.[^1][^2] The source lists crystal forms that melt anywhere from 16 to 36 °C, so a curl can soften below mouth temperature and the test does not give an exact melting point.
- Cocoa butter forms several kinds of crystals that melt at different temperatures.[^3]
- Metals are good heat conductors, so heat from the water bath passes through the metal bowl to the curl.[^4]
- Hot tap water can scald a child in seconds, so the bath stays at most lukewarm and an adult checks it.[^5]

## 📝 Changelog

- **v3.1** — Draw level water in the tilted jug.
- **v3.0** — Add a simpler start and a link to *Honey race*. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Softening chocolate* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Softening chocolate* and update the supporting notes.
- **v1.1** — Add checked-science sources for melting, cocoa butter, conduction and scald safety.
- **v1.0** — Introduce *Softening chocolate* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Cocoa Processing: Tempering (FS-153-W), Purdue Extension. <https://extension.purdue.edu/extmedia/FS/FS-153-W.pdf>. "It yields a glossy product with a melting temperature close to the temperature of the mouth". Fetched 2026-12-15.

[^2]: Cocoa Processing: Tempering (FS-153-W), Purdue Extension, Table 1. <https://extension.purdue.edu/extmedia/FS/FS-153-W.pdf>. "Melt easily, soft, crumbly." Fetched 2026-12-15.

[^3]: Cocoa Processing: Tempering (FS-153-W), Purdue Extension. <https://extension.purdue.edu/extmedia/FS/FS-153-W.pdf>. "Cocoa butter is the fat component of chocolate that forms crystals with different structures". Fetched 2026-12-15.

[^4]: College Physics 2e, section 14.5 Conduction, OpenStax. <https://openstax.org/books/college-physics-2e/pages/14-5-conduction>. "good conductors of electricity (metals like copper, aluminum, gold, and silver) are also good heat conductors". Fetched 2026-12-15.

[^5]: Water temperature and scalds, Public Health Agency of Canada. <https://www.canada.ca/en/public-health/services/water-temperature-burns-scalds.html>. "hot tap water can burn a young child in seconds". Fetched 2026-12-15 (WebFetch only).
