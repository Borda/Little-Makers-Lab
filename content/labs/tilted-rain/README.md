# 🌧️ Tracking rain

Compare two mock radar frames with the same four towns, use the position of the blue rain band to predict the next town and uncover a third frame to check. The model fixes map scale, band shape and the 10-minute interval. It uses no live data. Read the letter at the centre of the band on each frame. The band goes through A, B and C in order, with D off its route.

## 🔎 Evidence and preparation

- The Czech Hydrometeorological Institute uses radar animations to follow the motion of precipitation. Its maps derive from reflected radar signals, and changing rain bands complicate a simple extrapolation. [ČHMÚ radar guide](https://www.chmi.cz/-/jak-pou%C5%BE%C3%ADvat-meteorologick%C3%A9-radary-) · [ČHMÚ radar viewer](https://produkty.chmi.cz/radar/)
- The original maps simplify the band to a fixed shape translated in one direction. Start indoors at a table. A scrap of paper and a pencil suffice. Estimated consumables under CZK 10 using ordinary stationery.

## 📐 Geometry

Run `make model tilted-rain` to check the frame and cover fit and that the rain band encloses only one town per frame. Three 10 × 7 cm frames put the band centres at −3, 0 and 3 cm and cover towns A, B and C respectively. The concealing sheet overlaps the covered map by 0.20 cm on each side. The result is a check of the authored model, with the printed reading task and child trial pending.

## 📝 Changelog

- **v1.0** — Introduce *Tracking rain* with Czech and English instructions, printable illustrations and a 3D assembly model.
