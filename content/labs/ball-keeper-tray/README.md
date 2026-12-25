# 🎾 The ball keeper

## 🔍 Trial design

The child steers a tennis ball from a narrow rim of a tray to a paper circle in the middle, first with open eyes and then twice with closed eyes. Only the eyes change. The place of the ball at the count of ten is the result, drawn as a ring for home or a line for outside. The child sees it at once and needs no measuring.

The ball starts at the rim, not in the middle. A child who holds the tray still with closed eyes therefore does not get a false success. The tea towel slows the ball, so a young child with open eyes has time to correct. On a bare tray the ball rolls more freely, which makes the challenge for the oldest group. The home covers about 14% of the floor that the ball can reach, so a chance stop on it is possible but should be rare. This is why the closed eyes get two tries.

A tennis ball is far too large for a child's mouth. The child kneels on a carpet, holds the tray low and never walks with closed eyes. The adult lines the tray and cuts and tapes the circle in advance. A shallow box lid of a similar size replaces the tray. Everything comes from home. Estimated consumables CZK 0–5. The preparation takes about 5 minutes, drawing and guessing about 3, the three runs about 3 and one challenge about 4.

A physical trial with a four-year-old must confirm that ten counts are enough with open eyes and that the tea towel stays flat.

## 📐 Geometry

Run `make model ball-keeper-tray` from the repository root. The model checks an inside of 40 × 30 cm, a rim of 3 cm, a home of 12 cm and a ball of 6.5 cm. The ball starts 16.65 cm from the middle. The model stops if the home is too close to the start, if it covers more than 20% of the reachable floor or if the rim is too low for the ball.

## 🔬 Checked science

- Comparing what should happen with what does happen lets the body correct a movement while it goes on.[^1] On the card the eyes supply this message and the hands correct the tilt.
- Balancing on one foot is feedback control too:[^4] the body senses the tilt and shifts weight against it.[^2] Simplified: other senses help there too, not only the eyes.
- Without such monitoring the instructions follow a recipe and nothing corrects them.[^3] Simplified: with closed eyes the child still hears and feels a little of the ball, so a lucky or skilful run is possible.
- Unable to verify: no allowed source was found that describes this tray game itself.

## 📝 Changelog

- **v1.1** — Redraw the walkthrough.
- **v1.0** — Introduce *The ball keeper* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [UTHealth Houston, Neuroscience Online, Section 3, Chapter 1](https://nba.uth.tmc.edu/neuroscience/m/s3/chapter01.html): "By comparing desired activity with actual activity, sensory feedback allows for corrections in movements as they take place". Fetched 2026-12-24.

[^4]: [MIT, Introduction to Control, Prelab 1](https://introcontrol.mit.edu/spring23/prelabs/prelab01/intro): "You use feedback control when you try to balance on one foot." Fetched 2026-12-24.

[^2]: [MIT, Introduction to Control, Prelab 1](https://introcontrol.mit.edu/spring23/prelabs/prelab01/intro): "You continually monitor your "state" (probably how much you are tilting), and weight-shift in the opposite direction to rebalance." Fetched 2026-12-24.

[^3]: [MIT, Introduction to Control, Prelab 1](https://introcontrol.mit.edu/spring23/prelabs/prelab01/intro): "In feed-forward control, there is no state monitoring. The controller sends instructions to the actuator by following a recipe." Fetched 2026-12-24.
