# 🧦 Wet sock warmth

Ages 6–12 with an adult, about 35 minutes including a 20-minute wait. Does a bottle of warm water dressed in a wet sock end up colder than the same bottle in a dry sock? The child dresses two identical bottles of the same warm water, stands them apart and compares them by hand and, if a thermometer is at hand, in degrees. The card sits in the outdoor skills chapter and asks what makes wet clothes cold. It replaces the pad comparison of `ground-mat`, which becomes the third challenge.

Closest labs and how this one differs:

- [Evaporative cooling](../evaporative-cooling/README.md) wraps a damp cloth round a thermometer sensor in room air and fans it. Here a warm body loses heat through a sock, and the variable is whether the sock is dry or wet, as in clothing.
- [Homemade thermos](../homemade-thermos/README.md) wraps a dry scarf round a bottle of cold water and watches it warm up. Here both bottles start warm and the question is what a wet layer does to heat leaving.
- [Melting ice](../melting-ice/README.md) compares surfaces that conduct heat differently. Here the layer is the same sock in two states.

## 🧪 Family trial

Use a table indoors in a draught-free room, away from a radiator, a window and direct sun. Provide two matching 0.5 l plastic drink bottles with lids, two matching socks, a bowl, a jug, 1 l of warm tap water, a clock and optionally a kitchen thermometer.

1. An adult pours the same amount of warm tap water into both bottles, tests it on the wrist, and closes them. The same jug fills both.
2. The adult dips one sock in the bowl of water from the same tap and wrings it out so it does not drip. The other sock stays dry.
3. The child pulls one sock over each bottle, covering the lid, and stands them on the table 20 cm apart. The wet sock goes on the right.
4. After 20 minutes the child takes both bottles out of the socks, dries them and holds one in each hand. Which feels colder? With a thermometer, the adult opens each bottle in turn and reads the water in the same way within a minute.
5. To repeat, pour out the water, hang the socks to dry and start again with fresh warm water. Keep the bottles, the water amount, the sock fabric and size, the table position and the 20 minutes the same.

Kept conditions: the same bottles, the same 500 ml fill from the same tap, the same pair of socks (one wetted with the same warm water), the same place and the same time. Only wet or dry changes. The wet sock starts at the same temperature as the bottle because it is wetted with water from the same tap. Dry the bottles before the hand test, because water on the outside would chill the hand by itself. The thermometer measures the water inside and avoids this.

**Why it differs.** A dry sock holds air between its fibres, and air conducts heat poorly. In a wet sock the gaps hold water, which conducts heat much better than air. Water in the sock also evaporates and takes heat as it goes. This is the physics of heat conduction and evaporation as described in introductory textbooks, for example Halliday, Resnick and Walker, *Fundamentals of Physics*, in its chapters on heat. How large the difference is for this setup needs a physical trial. The card states the cause and leaves the result to the child.

**Safety.** Water: an adult pours it, uses warm tap water that is not hot and tests it on the wrist. The card does not state a temperature because it was not measured. Wipe up spills at once. The child stops if a hand feels cold. Keep the bottles closed and the water away from sockets. No small parts are used.

**Estimated budget.** About CZK 0: reused bottles and socks, with tap water. A kitchen thermometer is optional and borrowed. This is a planning estimate with no purchases or price survey.

**Changing one more thing.** The third challenge stands both bottles on cardboard. Moving the pair into a breeze from a fan or an open window changes the wet sock far more, and is a good extension once the first result is known.

## 📐 Geometry

The [model](scripts/wet_sock_warmth.py) reads [centimetres](dimensions.yaml). Running `make model wet-sock-warmth` measured:

| Check                             | Result                                    |
| --------------------------------- | ----------------------------------------- |
| Water in each bottle              | 500 ml fills 15.84 cm of the 16.5 cm body |
| Air below the shoulder            | 0.66 cm                                   |
| Bottle height with cap            | 20.8 cm                                   |
| Stretch of the 9 cm wide sock     | 1.22 times its relaxed width              |
| Sock cover                        | reaches 21.6 cm, with a 26 cm sock        |
| Gap between the dressed bottles   | 20 cm                                     |
| Width of the pair                 | 27.1 cm                                   |
| Thermometer in front of the socks | 4.0 cm clear                              |

The bottle is modelled as a body of revolution with a 6.5 cm body, a 2.5 cm shoulder and a 1.5 cm neck. Each sock follows the bottle outline at 0.25 cm and closes loosely over the cap. The wet sock differs only in its finish.

The checks establish static fit. Heat flow, evaporation, dripping, the wrinkling of fabric, the temperature difference and completion by a child need a physical trial. No motion or heat simulation and no family results are recorded.

## 🔬 Checked science

- Air conducts heat poorly, and wool, down and other insulators work by holding many small pockets of air.[^1] This is why a dry sock insulates the bottle.
- When water replaces the air between fibres, the layer conducts heat about as well as water does.[^2] The source treats wet down, not a sock, and gives a heat-loss rate nearly 190 times faster for its own example, so the size of the gap in this lab is for the trial to show.
- Water that evaporates takes heat with it.[^3] The source says this about humid air and large-scale heat balance, so the card's simple chain mentions only conduction and the README names evaporation as a second, unmeasured effect.
- Wet clothes in the cold are a real cause of getting dangerously cold, which is why the card says wet socks feel cold.[^4] The source names wet clothes as one risk factor and does not explain the mechanism, so the mechanism rests on the two sources above.

## 📝 Changelog

- **v2.0** — Show adult water handling and compare cooling with the bottle positions reversed.
- **v1.1** — Match the two starting levels and allow a touch comparison without a thermometer.
- **v1.0** — Introduce *Wet sock warmth* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 14.5 Conduction, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/14-5-conduction>. "taking advantage of air’s poor thermal conductivity" Fetched 2026-12-15.

[^2]: 11.7: Cotton Kills, Body Physics, Physics LibreTexts. <https://phys.libretexts.org/Bookshelves/Conceptual_Physics/Body_Physics_-_Motion_to_Metabolism_(Davis)/11:_Body_Heat_and_The_Fight_for_Life/11.07:_Cotton_Kills>. "the water would fill in the air spaces between the down fibers so the thermal conductivity would essentially be the same as for water" Fetched 2026-12-15.

[^3]: 14.3 Phase Change and Latent Heat, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/14-3-phase-change-and-latent-heat>. "most heat transfer goes into evaporating water into the air" Fetched 2026-12-15.

[^4]: Hypothermia, NHS. <https://www.nhs.uk/conditions/hypothermia/>. "have wet clothes and get cold" Fetched 2026-12-15.
