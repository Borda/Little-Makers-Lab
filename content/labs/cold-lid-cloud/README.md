# ☁️ Cloud on a cold lid

Ages 4–12 with an adult, about 25 minutes. How big are the drops under a glass lid over lukewarm water when the lid is at room temperature, and when a bag of ice cools it? The child lifts the lid, looks underneath and matches the drops to three pictures: a fine mist, separate drops, or drops that join, hang and fall back. The [garden dew](../garden-dew/README.md) lab also turns water vapour into drops on a cold surface, but there the child maps where dew forms outdoors overnight. Here the child controls the cold surface at the table and watches tiny drops join into drops big enough to fall, which is how a cloud starts to rain.

## 🧪 Family trial

Work at a kitchen table. Provide a clear bowl about 20 cm across inside, a glass pot lid about 24 cm across that overhangs the bowl, six ice cubes in a closed freezer bag, a tray, a paper towel and a kitchen timer or phone.

1. The child puts the ice in the bag and closes it, then stands the bowl on the tray. An adult pours lukewarm tap water 3 cm deep. Use tap water only, never water from a kettle.
2. The child covers the bowl with the dry lid. After 3 minutes the child lifts the lid by the knob, looks at its underside and writes the number of the matching picture: 1 a fine mist, 2 separate drops, 3 drops that join, hang or fall.
3. The child dries the lid, puts it back and lays the bag of ice on it around the knob. After 3 minutes the child takes off the bag, lifts the lid, looks underneath and writes the number.
4. The child dries the lid and lays it beside the bowl, not on it. After 10 minutes, so that the lid warms up again, the child repeats step 2 without ice: the lid on for 3 minutes, then lift and look.

Kept the same: the bowl, the water, its depth, the lid, the 3 minute wait and how the child looks. Changed: only whether the bag of ice cools the lid. The third row repeats the first setting. The water cools a little between trials, so if the iced lid still shows bigger drops than both rows without ice, the difference comes from the lid, not from warmer water. Reset by drying the lid. If the water has become cold, the adult pours fresh lukewarm water and the child starts again from step 2.

Look at the underside only after taking off the bag. Melt water and drops that form on the outside of the cold bag stay on top of the lid and run off its edge onto the tray. They are not the drops being compared.

The room-temperature lid is cooler than the lukewarm water, so drops are likely to form on it too. The card asks how big the drops are, not whether they appear. The actual numbers each setting reaches need a physical trial.

**Why the drops form.** Water evaporates from the lukewarm surface as invisible water vapour. Where the moist air touches a surface colder than its dew point, some of the vapour condenses into tiny drops. A colder lid condenses more vapour, so the drops grow faster, touch and merge into larger drops that are heavy enough to fall. The card says "neviditelná vodní pára" (invisible water vapour) on purpose: the mist the child sees is already liquid drops, not vapour.

**Where the model differs from a cloud.** A real cloud has no lid. Its droplets form when rising air cools, and each droplet starts on a tiny particle such as dust or salt, a cloud condensation nucleus. Rain falls when many small droplets merge into drops too heavy for the rising air to hold. The lid shows the cooling and the merging, not the rising air or the particles. Wallace and Hobbs describe droplet formation on condensation nuclei and growth by collision and coalescence in *Atmospheric Science: An Introductory Survey* (2nd edition, Academic Press, 2006). The bowl of warm water under a cold, ice-topped cover is a widely used "cloud in a jar" classroom demonstration. This lab keeps its materials but adds a fair comparison of two lid temperatures and a picture scale for the youngest readers.

**Safety.** Following the [family safety guidance](../../guide/langs/en.md), we strongly recommend adult help with water even at a table. The adult stays at the table and pours only lukewarm tap water, never water from a kettle, so nothing can scald. Wipe up spills straight away so nobody slips. Stop if the bowl cracks, the lid slips or water runs onto the floor. A plastic bowl avoids broken glass. Keep the ice in the closed bag.

**Estimated budget.** About CZK 0–10 for the freezer bag and ice. The bowl, lid, tray, towel and timer are borrowed from the kitchen. This is a planning estimate with no purchases or price survey; it falls below the usual CZK 50–200 because everything is reused.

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

- Water vapour turns into liquid drops when a surface falls below the dew point.[^1] The card says a colder lid turns more vapour into drops: the source gives only the dew-point condition, so "more" and "bigger" are a simplified model that the family trial has to show.
- Cloud droplets form on tiny particles such as dust.[^2] A real cloud has no lid and cools by rising air: the lid shows only the cooling and the merging.
- Droplets in a cloud collide and join into raindrops.[^3] The card says the drops "join into bigger ones", which is this process on a small scale.
- A cold drink with ice mists its container the same way.[^4] The source is a can of ice rather than a glass of lemonade, with the same cause.

## 📝 Changelog

- **v2.0** — Show adult help and compare droplet patterns before and after the ice trial.
- **v1.0** — Introduce *Cloud on a cold lid* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Dew and Frost Development, NOAA National Weather Service (weather.gov). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "Similarly, dew forms when the air or surface temperature falls below the dew point temperature." Fetched 2026-12-15.

[^2]: How Do Clouds Form?, NASA Science for Kids. <https://science.nasa.gov/kids/earth/how-do-clouds-form/>. "These water droplets form on tiny particles, like dust, that are floating in the air." Fetched 2026-12-15.

[^3]: Learning Lesson: Atmospheric Collisions, National Oceanic and Atmospheric Administration. <https://www.noaa.gov/jetstream/global/learning-lesson-atmospheric-collisions>. "Collision and coalescence are the processes by which cloud droplets grow large enough to fall as rain." Fetched 2026-12-20.

[^4]: WOW at Home Lesson Plan: How to Make Frost, Ohio State University Wonders of Our World. <https://wow.osu.edu/sites/default/files/2021-03/wow_at_home_condensation_and_frost.pdf>. "Thus, when the water vapor around the can condenses and turns liquid, you can see the water drops." Fetched 2026-12-15.
