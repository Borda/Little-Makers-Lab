# 🧦 Wet sock warmth

Ages 7–12, about 35 minutes including a 20-minute wait. An adult runs and tests the warm water, and the child does the rest. Does a bottle of warm water stay warmer in a dry sock or in a wet one? The child fills two identical bottles, dresses them, stands them apart and compares them by hand and, if a thermometer is at hand, in degrees. Ages 4–6 are left out because pouring into a narrow neck, wringing and pulling a wet sock over a full bottle need too much help. The `easier` line gives them a finger to blow on.

Closest labs and how this one differs:

- [Evaporative cooling](../evaporative-cooling/README.md) wraps a damp cloth round a thermometer sensor in room air and fans it. Here a warm body loses heat through a sock, and the variable is whether the sock is dry or wet, as in clothing.
- [Homemade thermos](../homemade-thermos/README.md) wraps a dry scarf round a bottle of cold water and watches it warm up. Here both bottles start warm and the question is what a wet layer does to heat leaving.
- [Melting ice](../melting-ice/README.md) compares surfaces that conduct heat differently. Here the layer is the same sock in two states.

## 🧪 Family trial

Use a table indoors in a draught-free room, away from a radiator, a window and direct sun. Provide two matching 500 ml plastic drink bottles with lids, two matching adult socks about 26 cm long, a bowl, a jug, a funnel, a towel, a ruler, a clock, a pencil, warm tap water and optionally a kitchen thermometer. The bottles take 1 l and the bowl needs enough to cover the sock.

1. An adult fills the jug and the bowl with warm tap water and tests it on the wrist. The child pours from the jug through the funnel into both bottles, just below the narrowing, and closes them.
2. The child dips one sock in the bowl and wrings it out until it no longer drips. The other sock stays dry.
3. The child pulls one sock over the lid of each bottle, down to the table, and stands them with 20 cm between the sides of the socks. The guess is a cross in the table under the sock whose bottle will stay warmer.
4. After 20 minutes the child takes both bottles out of the socks, dries them, holds one in each palm and swaps them. A cross marks the warmer one, two crosses mark equal ones. With a thermometer, the child opens both bottles at once and reads the water in the same way within a minute.
5. To repeat, pour out the water and start again with fresh warm water. Wet the same sock again.

Kept conditions: the same bottles, the same 500 ml fill, the same pair of socks, the same place and the same time. Only wet or dry changes. The wet sock starts about as warm as the bottle because the water in the bowl comes from the same tap at the same time. Dry the bottles before the hand test, because water on the outside would chill the hand by itself. The thermometer measures the water inside and avoids this.

**Why it differs.** A dry sock holds air between its fibres, and air conducts heat poorly. In a wet sock water takes the place of the air and conducts heat better. Water in the sock also evaporates and takes heat as it goes. The two causes act together and the lab does not separate them. How large the difference is for this setup needs a physical trial.

**Changing one more thing.** The oldest group closes both dressed bottles in 3 l zip bags. The bag keeps the air around the sock humid, which holds back evaporation, so the new gap can be compared with the first one. The size of the change needs a trial.

**Safety.** An adult runs the water, uses warm tap water that is not hot and tests it on the wrist. The card does not state a temperature because it was not measured. Wipe up spills at once. The child stops if a hand feels cold. Keep the bottles closed and the water away from sockets. Put the zip bags away from small children after the test.

**Estimated budget.** About CZK 0: reused bottles and socks, with tap water. A kitchen thermometer is optional and borrowed. This is a planning estimate with no purchases or price survey.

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

The bottle is modelled as a body of revolution with a 6.5 cm body, a 2.5 cm shoulder and a 1.5 cm neck. Each sock follows the bottle outline at 0.25 cm and closes loosely over the cap. A coloured toe covers the top. The wet sock differs only in its finish.

The checks establish static fit. Heat flow, evaporation, dripping, the wrinkling of fabric, the temperature difference and completion by a child need a physical trial. No motion or heat simulation and no family results are recorded.

## 🔬 Checked science

- Wool and down insulate because they hold many small pockets of air, and air conducts heat poorly.[^1] This is why a dry sock slows the heat leaving the bottle.
- Water conducts heat better than air.[^5] When water replaces the air between fibres, the layer conducts heat about as well as water does.[^2] The source treats wet down, not a sock, so the size of the gap in this lab is for the trial to show.
- Water that evaporates from a warm surface takes heat from it, and humid air holds evaporation back.[^3] The source describes sweat on skin. The lab uses the same cause for a wet sock on a warm bottle.
- Wet clothes in the cold are one of the causes of getting dangerously cold.[^4] The source does not explain the mechanism, so the mechanism on the card rests on the sources above.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *A mat under ice*. Set the suggested age to 7–12 instead of 6–12. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Show adult water handling and compare cooling with the bottle positions reversed.
- **v1.1** — Match the two starting levels and allow a touch comparison without a thermometer.
- **v1.0** — Introduce *Wet sock warmth* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 14.5 Conduction, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/14-5-conduction>. "good insulators include fiberglass, wool, and goose-down feathers. Like Styrofoam, these all incorporate many small pockets of air, taking advantage of air’s poor thermal conductivity" Fetched 2026-12-24.

[^5]: 14.5 Conduction, College Physics 2e, OpenStax, Table 14.3, thermal conductivity in J/s⋅m⋅ºC. <https://openstax.org/books/college-physics-2e/pages/14-5-conduction>. "Water 0.6" and "Air 0.023" Fetched 2026-12-24.

[^2]: 11.7: Cotton Kills, Body Physics, Physics LibreTexts. <https://phys.libretexts.org/Bookshelves/Conceptual_Physics/Body_Physics_-_Motion_to_Metabolism_(Davis)/11:_Body_Heat_and_The_Fight_for_Life/11.07:_Cotton_Kills>. "the water would fill in the air spaces between the down fibers so the thermal conductivity would essentially be the same as for water" Fetched 2026-12-24.

[^3]: 14.3 Phase Change and Latent Heat, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/14-3-phase-change-and-latent-heat>. "This heat comes from the skin, and thus provides an effective cooling mechanism in hot weather. High humidity inhibits evaporation" Fetched 2026-12-24.

[^4]: Hypothermia, NHS. <https://www.nhs.uk/conditions/hypothermia/>. "have wet clothes and get cold" Fetched 2026-12-24.
