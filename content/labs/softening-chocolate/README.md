# 🍫 Softening chocolate

Which water bath lets a chocolate curl leave a smear? The [ice experiment](../melting-ice/README.md) changes the material carrying heat. Here the metal stays the same and the starting water temperature changes. The chocolate stays dry throughout.

## 🧪 Family trial

On a level indoor table, use a small flat-bottomed metal bowl heavy enough to stay on the bottom of a larger bowl. An adult scrapes three similar thin curls from the same unfilled milk chocolate bar with a teaspoon. Keep them at room temperature. Use a fresh curl for each bath and start with clean, dry bowls and spoon at room temperature.

1. Put one curl in the small bowl. Stand it in the large bowl. An adult pours cool water around it to a depth of 1 cm measured from the inside floor of the large bowl. Start timing as the water reaches the small bowl.
2. If available, borrow a water thermometer suitable for shallow immersion. An adult takes the starting reading between the bowls, clear of the walls and base. If the sensor needs deeper water, leave the temperature column blank and use the named baths.
3. After two minutes, make one light stroke with the back of the spoon. Count a continuous brown streak as a smear. A curl sliding intact or breaking into dry crumbs counts as no smear. Use the same hand and pressure each time.
4. Repeat with room-temperature water, then lukewarm water. Find the coolest tested bath that produced a smear. Keep all three results even if they agree. For the challenge change only the wait to one minute.

The smear test samples three conditions. The water reading cannot establish the temperature inside the chocolate or pinpoint its melting point. Variations in thickness, pressure and cooling of the bath can affect the outcome. The 25-minute duration and ages 7–12 are estimates. Allow approximately CZK 5–20 for the chocolate and water used, assuming household or borrowed equipment. No purchase was priced.

## 🛟 Precautions

An adult checks the wrapper before handling the chocolate and skips the experiment if ingredients or traces could pose an allergy risk. No tasting. See the [Food Standards Agency advice on allergens](https://www.gov.uk/government/publications/food-allergy-and-intolerance-advice-for-consumers/food-allergy-and-intolerance-advice-for-consumers).

An adult prepares the water away from the child. Use at most lukewarm tap water and check it first, adapting the [NHS guidance on avoiding scalds](https://myhv.lgt.nhs.uk/page/accident-prevention/). Never heat the bath to obtain a smear. If the inner bowl floats or tips, stop and choose a more stable bowl. Stop and [dry any spills immediately](https://www.hse.gov.uk/cleaning/topics/slips.htm).

## 📐 Model

The [model](scripts/softening_chocolate.py) checks the [same dimensions](dimensions.yaml) for all temperatures and waiting times. The finished meshes place the metal bowl against the outer bowl floor and the curl against the metal floor. The annular water layer meets both walls, measures 1 cm deep and leaves 1.4 cm of dry rim above the surface. The curl clears the side by 2.45 cm. The strip beside the bowls shows the source of the curl.

The static model establishes fit only. Buoyancy, heat transfer, the smear test, printed output and use by a child remain unverified.

## 💡 Why the texture changes

[Purdue Extension’s guide to tempering](https://extension.purdue.edu/extmedia/FS/FS-153-W.pdf) describes the different melting temperatures of cocoa butter crystals. The [Open University explanation of chocolate fats](https://www.open.edu/openlearn/mod/oucontent/view.php?id=98501&section=_unit2.3.3) connects melting near body temperature with the texture of chocolate. The fixed wait and single spoon stroke are design choices for observing softening at home.

## 📝 Changelog

- **v1.0** — Introduce *Softening chocolate* with Czech and English instructions, printable illustrations and a 3D assembly model.
