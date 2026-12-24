# 🌧️ Tracking rain

Three practice rain maps show the same six towns at 14:00, 14:10 and 14:20. The child guesses both later maps from the first map alone. After seeing the second map, the child slides a paper cloud from the first map to the second and one equal step further to predict the third again. Comparing the two guesses for 14:20 shows why a forecast needs motion as well as position. The maps are invented and use no live data.

## 🔎 Preparation

- An adult cuts out the three maps beforehand, so the child does not see the later ones. The two later maps lie face down with the time written on the back. The child cuts out the cloud and does everything else.
- The maps simplify rain to one oval cloud that keeps its size and moves by the same step each time.
- Work at a table. The only consumable is the printed template, estimated under CZK 10.

## 📐 Geometry

Run `make model tilted-rain` to check the maps. Each map is 10 × 7 cm and the cloud is 2.4 × 2.2 cm. Its middle moves 3 cm right and 0.9 cm down at each step, from (−3, 1.2) to (0, 0.3) and (3, −0.6) cm. The clouds cover only town C, then F, then A. Half a step after 14:10 the cloud covers only town D, which the challenge for ages 10–12 uses. From the left edge of the map the crosses lie at 20, 50 and 80 mm, so both steps measure 30 mm. The printed task and a trial with a child are pending.

## 🔬 Checked science

- Wind carries rain clouds along, so the rain moves.[^1] The source says clouds can also stay in place while the wind passes through them.
- Playing radar maps in a row is the recommended way to judge how rain clouds move.[^2]
- The speed and direction of a storm can change, so a prediction can fail.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Slanting rain tracks*. Set the time to 20 minutes instead of 15. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Tracking rain* and revise the trial instructions.
- Source changes in storm motion and weakening rain.
- **v1.1** — Add checked-science sources on rain-band motion and reword the reason on moving clouds.
- **v1.0** — Introduce *Tracking rain* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Clouds, NOAA JetStream. <https://www.noaa.gov/jetstream/clouds>. "Clouds can be carried along by winds of up to 150 mph (240 km/h) or can remain stationary while the wind passes through them." Fetched 2026-12-15.

[^2]: Jak používat meteorologické radary?, Czech Hydrometeorological Institute (ČHMÚ). <https://www.chmi.cz/-/jak-pou%C5%BE%C3%ADvat-meteorologick%C3%A9-radary->. "Pro vyhodnocení pohybu srážkové oblačnosti je vhodné radarová data animovat." Fetched 2026-12-15.

[^3]: Event Ready Guide, Understanding Storm Speed and Motion, National Weather Service. <https://www.weather.gov/media/crh/eventready/Event_Ready_Guide.pdf#page=11>. "Storm speed and direction can change over a short period of time and can be difficult to predict." Fetched 2026-12-16.
