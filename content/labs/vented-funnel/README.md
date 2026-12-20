# 🌬️ Funnel with an air vent

Will there be water left in the funnel ten seconds after a quick pour? Covering the straw lets a child change the air route without moving the funnel. [Connected vessels](../connected-vessels/README.md) compares water levels at rest. Here the child looks for a change in flow as water takes the place of air.

## 🧪 Family trial

1. Work on a flat surface beside an indoor sink. Use a clean, empty plastic drink bottle with a 3 cm neck opening and a funnel with a narrow outlet and room for at least 50 ml. An adult cuts a straight 5 cm piece of drinking straw. Keep the straw away from mouths.
2. Place the spout and straw side by side. Press a ball of modelling clay around them and onto the dry bottle rim. Leave 1 cm of straw above the clay and space for a finger under the funnel. Check both tubes for stray clay.
3. Predict yes or no for each row. Cover the straw with a fingertip, then leave it open, then cover it again. Each time, the adult steadies the bottle without squeezing and pours 50 ml into the funnel in one quick movement. Start timing when the pour ends. After 10 seconds, record whether a pool remains in the bowl. Ignore individual drops.
4. Uncover the straw and let the funnel drain into the bottle. Leave the seal in place for the next pour. Keep the same depth and pour speed. Stop and wipe up spills immediately. Empty everything after use and wash hands.

If the two covered trials disagree, check the seal at the rim and around both tubes. Bubbles coming up the spout also give air a way out. Record what happened. For the extension, predict again and repeat the sequence with 25 ml each time.

## 📐 Model

The [Blender model](scripts/vented_funnel.py) uses [centimetres](dimensions.yaml). The mesh check measured a 3 cm neck opening, a 0.6 cm funnel bore and a 0.48 cm vent bore. The tubes have a 0.65 cm gap between their outer walls and at least 0.35 cm to the inside of the neck. The straw extends 1 cm above the clay. The model checks both paths along their axes. A temporary disc 1.3 cm across and 1 cm high blocks only the straw in the covered position. The saved scene shows the open position.

Only geometry is verified. Airtightness after refitting, the effect of water escaping in drops, the ten-second observation window, comfort for ages 7–12 and the 25-minute estimate need a family trial. No flow simulation or physical test has been recorded.

## 📚 Sources and supplies

- The [Federal Aviation Administration’s air experiment](https://www.faa.gov/media/28556#page=20) describes a clay seal around a funnel and demonstrates displacement when the vent opens. The straw provides a repeatable opening through the clay. The three pours, volumes and timing are our design choices.
- [Louisiana State University’s teaching lab safety rules](https://apa.lsu.edu/ehs/safety/research/general_teaching_labs_safety_rules.php) call for reporting spills immediately and prohibit mouth pipetting. In this activity the straw is an air vent. Keep it away from mouths and wipe up spilled water at once. Follow the [family water guidance](../../guide/langs/en.md) with an adult at the sink.
- Estimated extra cost is CZK 0 with leftover clay, a spare straw and a reused bottle. Borrow the funnel, measuring cup, ruler and scissors if needed. No purchase or retail price is assumed.

## 🔬 Checked science

- Air in the bottle takes up space and stops the water flowing in from the sealed funnel.[^1] The source uses a jug and a funnel with a clay seal; the card uses a bottle, clay and a straw.
- When a hole opens in the seal, air leaves the bottle as the water flows in to replace it.[^2]
- Pouring from a bottle glugs because the air pressure outside pushes air in through the neck as the liquid leaves.[^3] The source describes drinking from an inverted bottle; the card applies the same cause to a pouring bottle.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Funnel with an air vent* and revise the construction steps.
- **v1.1** — Cite LSU’s rules on spills and pipetting.
- **v1.1** — Replace the timer with an adult counting to 10 and add checked-science sources.
- **v1.0** — Introduce *Funnel with an air vent* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Fluidity, Aeronautics: An Educator's Guide, Federal Aviation Administration. <https://www.faa.gov/media/28556#page=20>. "The air inside the jug took up space and prevented the water from flowing from the funnel into it." Fetched 2026-12-15.

[^2]: Fluidity, Aeronautics: An Educator's Guide, Federal Aviation Administration. <https://www.faa.gov/media/28556#page=20>. "air rushed out of the bottle as water flowed in to replace it." Fetched 2026-12-15.

[^3]: The physics of gurgling, Hong Kong Observatory. <https://www.hko.gov.hk/en/education/earth-science/physics-in-daily-life/00391-the-physics-of-gurgling.html>. "Because of the air pressure outside, air forces its way through the neck of the bottle and bubbles up." Fetched 2026-12-15.
