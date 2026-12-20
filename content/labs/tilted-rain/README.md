# 🌧️ Tracking rain

Compare two mock radar frames with the same four towns, use the position of the blue rain band to predict the next town and uncover a third frame to check. The model fixes map scale, band shape and the 10-minute interval. It uses no live data. Read the letter at the centre of the band on each frame. The band goes through A, B and C in order, with D off its route.

## 🔎 Evidence and preparation

- The Czech Hydrometeorological Institute uses radar animations to follow the motion of precipitation. Its maps derive from reflected radar signals, and changing rain bands complicate a simple extrapolation. [ČHMÚ radar guide](https://www.chmi.cz/-/jak-pou%C5%BE%C3%ADvat-meteorologick%C3%A9-radary-) · [ČHMÚ radar viewer](https://produkty.chmi.cz/radar/)
- The original maps simplify the band to a fixed shape translated in one direction. Start indoors at a table. A scrap of paper and a pencil suffice. Estimated consumables under CZK 10 using ordinary stationery.

## 📐 Geometry

Run `make model tilted-rain` to check the frame and cover fit and that the rain band encloses only one town per frame. Three 10 × 7 cm frames put the band centres at −3, 0 and 3 cm and cover towns A, B and C respectively. The concealing sheet overlaps the covered map by 0.20 cm on each side. The result is a check of the authored model, with the printed reading task and child trial pending.

## 🔬 Checked science

- Wind carries rain clouds along, so a rain band moves.[^1] The source says clouds can also stay in place while the wind passes through them.
- A radar map estimates where rain clouds are and is meant to be played as an animation to judge their motion.[^2]
- Rain can weaken as its clouds dissipate.[^3] The speed and direction of a storm carrying rain can also change.[^4]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Tracking rain* and revise the trial instructions.
- Source changes in storm motion and weakening rain.
- **v1.1** — Add checked-science sources on rain-band motion and reword the reason on moving clouds.
- **v1.0** — Introduce *Tracking rain* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Clouds, NOAA JetStream. <https://www.noaa.gov/jetstream/clouds>. "Clouds can be carried along by winds of up to 150 mph (240 km/h) or can remain stationary while the wind passes through them." Fetched 2026-12-15.

[^2]: Jak používat meteorologické radary?, Czech Hydrometeorological Institute (ČHMÚ). <https://www.chmi.cz/-/jak-pou%C5%BE%C3%ADvat-meteorologick%C3%A9-radary->. "Pro vyhodnocení pohybu srážkové oblačnosti je vhodné radarová data animovat." Fetched 2026-12-15.

[^3]: How clouds form, NOAA JetStream. <https://www.noaa.gov/jetstream/clouds/how-clouds-form>. "This is why clouds appear and disappear as well as constantly change shape." Fetched 2026-12-15.

[^4]: Event Ready Guide, Understanding Storm Speed and Motion, National Weather Service. <https://www.weather.gov/media/crh/eventready/Event_Ready_Guide.pdf#page=11>. "Storm speed and direction can change over a short period of time and can be difficult to predict." Fetched 2026-12-16.
