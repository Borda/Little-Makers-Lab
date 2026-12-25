# ☁️ Cloud on a cold lid

Ages 7–12, about 25 minutes. An adult pours the water and stays at the table; the child does the rest. How big are the drops under a glass lid over lukewarm water when the lid is at room temperature, and when a bag of ice cools it? The child lifts the lid, looks underneath and matches the drops to three pictures seen from below: a fine mist, separate drops, or large drops that have joined. The [garden dew](../garden-dew/README.md) lab also turns water vapour into drops on a cold surface, but there the child maps where dew forms outdoors overnight. Here the child controls the cold surface at the table.

The range starts at 7 because the child has to lift a glass lid by its knob, hold it level and dry it. A younger child can lay the ice on the lid and point to the matching picture.

## 🧪 Family trial

Work at a kitchen table. Provide a clear bowl about 20 cm across inside, a dry glass pot lid about 24 cm across that overhangs the bowl, six ice cubes in a closed freezer bag, a tray, a jug for the water, a ruler, three paper towels, a pencil and a kitchen timer or phone.

1. The child seals the ice in the bag and stands the bowl on the tray. An adult pours lukewarm tap water 3 cm deep. Use tap water only, never water from a kettle. The child writes a guess, 1 to 3, in every row of the table.
2. The child covers the bowl with the dry lid. After 3 minutes the child lifts the lid by the knob, holds it level above the bowl, looks from below and writes the number of the matching picture: 1 a fine mist, 2 separate drops, 3 large joined drops.
3. The child dries the lid, puts it back and lays the bag of ice on it around the knob. After 3 minutes the child puts the bag on the tray, lifts the lid, looks from below and writes the number.
4. The child dries the lid and lays it on a dry paper towel beside the bowl, not on it. After 10 minutes, so that the lid warms up again, the child repeats step 2 without ice.

Hold the lid level while looking. On a tilted lid the drops run together and look like picture 3.

Kept the same: the bowl, the water, its depth, the lid, the 3 minute wait and how the child looks. Changed: only whether the bag of ice cools the lid. The third row repeats the first setting. The water cools a little between trials, so if the iced lid still shows bigger drops than both rows without ice, the difference comes from the lid, not from warmer water. Reset by drying the lid. If the water has become cold, the adult pours fresh lukewarm water and the child starts again from step 2. The challenge for ages 10–12 changes only the waiting time, from 3 to 6 minutes without ice.

Look at the underside only after taking off the bag. Melt water and drops that form on the outside of the cold bag stay on top of the lid and run off its edge onto the tray. They are not the drops being compared.

The room-temperature lid is cooler than the lukewarm water, so drops are likely to form on it too. The card asks how big the drops are, not whether they appear. The actual numbers each setting reaches need a physical trial.

**Why the drops form.** Water evaporates from the lukewarm surface as invisible water vapour. Some of the vapour condenses on the lid, while some water evaporates from the lid again. Less water evaporates from a colder lid, so its drops gain more water, touch and merge. The mist the child sees is already liquid drops, not vapour.

**Where the model differs from a cloud.** A real cloud has no lid. Its droplets form in cooling air on tiny particles such as dust. The lid shows the cooling and the merging, not the rising air or the particles.

**Safety.** Following the [family safety guidance](../../guide/langs/en.md), we strongly recommend adult help with water even at a table. The adult stays at the table and pours only lukewarm tap water, never water from a kettle, so nothing can scald. Wipe up spills straight away so nobody slips. The adult helps to hold a heavy lid. Stop if the bowl or the lid cracks, or water runs onto the floor. A plastic bowl avoids broken glass. Keep the ice in the closed bag.

**Estimated budget.** About CZK 0–10 for the freezer bag and ice. The bowl, lid, tray, jug, towel and timer are borrowed from the kitchen. This is a planning estimate with no purchases or price survey; it falls below the usual CZK 50–200 because everything is reused.

## 📐 Geometry

The [model](scripts/cold_lid_cloud.py) reads [centimetres](dimensions.yaml). Running `make model cold-lid-cloud` measured:

| Check                                     | Value      |
| ----------------------------------------- | ---------- |
| Bowl inside across the rim (cm)           | 20         |
| Bowl height (cm)                          | 9          |
| Water depth (cm)                          | 3          |
| Water volume (ml)                         | 377        |
| Water surface across (cm)                 | 14.2       |
| Lid across (cm)                           | 24         |
| Lid overhang beyond the rim (cm)          | 1.6        |
| Air above the water at the rim (cm)       | 5.5        |
| Air above the water at the centre (cm)    | 7.3        |
| Knob top above the tray, without ice (cm) | 13.3       |
| Ice cubes                                 | 6 × 2.5 cm |
| Ice clear of the knob (cm)                | 0.4        |
| Ice inside the bag edge (cm)              | 0.7        |
| Lid slope under the bag edge (degrees)    | 12.5       |
| Bag top above the tray, with ice (cm)     | 14.4       |

The bowl is modelled as a cone frustum and the lid underside as a spherical cap rising 2.5 cm, resting on the outer edge of the rim. The bag lies around the knob, well inside the rim, so the lid stays balanced. The checks establish static fit. Evaporation, condensation, drop size, the lid temperature with and without ice, the cooling of the water and completion by a child need a physical trial. No family results are recorded.

## 🔬 Checked science

- Water vapour turns into liquid drops when a surface falls below the dew point.[^1]
- Drops on a colder surface grow because less water evaporates from them.[^5] The source describes a cup with a cold lower half, not a lid with ice. How much bigger the drops become in 3 minutes needs a family trial.
- Cloud droplets form on tiny particles such as dust.[^2] A real cloud has no lid and cools by rising air: the lid shows only the cooling and the merging.
- Droplets in a cloud collide and join into raindrops.[^3] The drops on the lid join while they hang on glass, not by colliding in air.
- A cold drink with ice mists its container the same way.[^4] The source is a can of ice rather than a glass of lemonade, with the same cause.

## 📝 Changelog

- **v3.1** — Clarify the supplies. Correct the English wording of step 3.
- **v3.0** — Add a simpler start and a link to *Cloud in a bottle*. Set the suggested age to 7–12 instead of 4–12. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Show adult help and compare droplet patterns before and after the ice trial.
- **v1.0** — Introduce *Cloud on a cold lid* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Dew and Frost Development, NOAA National Weather Service (weather.gov). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "Similarly, dew forms when the air or surface temperature falls below the dew point temperature." Fetched 2026-12-15.

[^5]: Net Condensation: Myth and Reality, METEO 3, Penn State. <https://courses.ems.psu.edu/meteo3/node/2223>. "Near the cold bottom half of the cup, water vapor molecules move more slowly and the rate of evaporation is reduced." Fetched 2026-12-24.

[^2]: How Do Clouds Form?, NASA Science for Kids. <https://science.nasa.gov/kids/earth/how-do-clouds-form/>. "These water droplets form on tiny particles, like dust, that are floating in the air." Fetched 2026-12-15.

[^3]: Learning Lesson: Atmospheric Collisions, National Oceanic and Atmospheric Administration. <https://www.noaa.gov/jetstream/global/learning-lesson-atmospheric-collisions>. "Collision and coalescence are the processes by which cloud droplets grow large enough to fall as rain." Fetched 2026-12-20.

[^4]: WOW at Home Lesson Plan: How to Make Frost, Ohio State University Wonders of Our World. <https://wow.osu.edu/sites/default/files/2021-03/wow_at_home_condensation_and_frost.pdf>. "Thus, when the water vapor around the can condenses and turns liquid, you can see the water drops." Fetched 2026-12-15.
