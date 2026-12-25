# 💧 Raindrop race

## 🔍 Trial design

A dark baking tray leans on a wall, on a folded towel. A bear stands in front of one half and a toy car in front of the other. The child takes turns: one spray above the bear, always in the same spot, then one spray above the car, each time in a new spot. The race ends when the first drop runs down. The child marks the guess and two races with a dot under the toy, so no reading or counting is needed.

Both halves get the same number of sprays, give or take one. The only change is whether the water lands in one place or spreads out. A mist patch about 12 cm across fits several times into one half of the tray, so the drops above the bear should grow and join much sooner. Taking turns also makes the test independent of the bottle: a fine mist needs more turns, a coarse one fewer. The bear always goes first, which gives it at most one spray ahead. If the race ends in the first two turns, the mist is too coarse and the adult sets a finer one.

A tray replaces the window of the first idea. Its dark face shows the drops, it is not glass, it stays at the height of a small child and the towel under it catches the water. The edge of the towel also shows the child where to hold the bottle, so nobody has to measure. Any smooth serving tray that stands on its long edge works too.

For ages 10–12 the bottle moves from 20 to 40 cm. The same spray then covers a wider patch, so the child can expect a different count. A physical trial must confirm the counts, how well a child of four aims, and that drops cling to the coating of the tray.

Everything comes from home. Estimated consumables CZK 0; a new spray bottle costs about CZK 30–50. The adult needs about 3 minutes to fill the bottle, lean the tray and set the mist. Two races take about 6 minutes and one challenge about 5.

## ⚠️ Risks

- Use only a bottle that never held a cleaning product or another chemical.
- Spray only at the tray, never at a face, a socket or an appliance. Choose a wall without sockets.
- Water on the floor is slippery. Wipe it at once and stop until the floor is dry.
- The toys are washable and too large to swallow. An adult stays beside the child.

## 📐 Geometry

Run `make model window-drop-race` from the repository root. The model checks a 40 × 30 cm tray that leans 15° from upright, touches the towel along its lower edge and the wall along its upper edge, and a towel that reaches 20 cm in front of it and past both its sides. It also checks that a mist patch 12 cm across fits on each half without touching the other, that the bear's patch stays above the toy, that four separate patches would cover less than one half, and that each toy is larger than a child's mouth. The patch width is an assumption about an ordinary spray bottle.

## 🔬 Checked science

- Drops on a surface grow while surface tension holds them.[^1] Once they are so big that gravity overcomes this hold, they fall.[^2] The page describes water that condenses on a surface. The card applies it to sprayed drops and says "weight" for gravity.
- Droplets in a cloud grow, some of them by colliding with others.[^3] When they become too heavy to stay in the cloud, it rains.[^4]
- Where the model stops: cloud drops meet in the air and cling to nothing. The tray shows the joining and the growing weight, not what keeps a cloud up.

## 📝 Changelog

- **v1.1** — Clarify steps 3 and 4. Correct the English wording of the question. Redraw the walkthrough.
- **v1.0** — Introduce *Raindrop race* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [MIT News, Making droplets drop faster](https://news.mit.edu/2012/droplets-nanopatterns-0223): "Typically, on a condensing surface, droplets gradually grow larger while adhering to the material through surface tension." Fetched 2026-12-24.

[^2]: [MIT News, Making droplets drop faster](https://news.mit.edu/2012/droplets-nanopatterns-0223): "Once they get so big that gravity overcomes the surface tension holding them in place, they rain down into a container below." Fetched 2026-12-24.

[^3]: [Met Office, Rain](https://weather.metoffice.gov.uk/learn-about/weather/types-of-weather/rain): "Some droplets collide with others in order to become larger whilst others will grow as water condenses out the air into the droplet." Fetched 2026-12-24.

[^4]: [Met Office, Rain](https://weather.metoffice.gov.uk/learn-about/weather/types-of-weather/rain): "When these drops become too heavy to stay in the cloud, we get rain." Fetched 2026-12-24.
