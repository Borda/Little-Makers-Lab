# 🌬️ Funnel with an air vent

Will there be water left in the funnel ten seconds after a quick pour? Covering the straw lets a child change the air route without moving the funnel. [Connected vessels](../connected-vessels/README.md) compares water levels at rest. Here the child looks for a change in flow as water takes the place of air.

## 🧪 Family trial

1. Work on a flat surface beside an indoor sink. Use a clean, empty plastic drink bottle with a 3 cm neck opening and a funnel with a narrow outlet and room for at least 50 ml. An adult cuts a straight 5 cm piece of drinking straw. Keep the straw away from mouths.
2. Place the spout and straw side by side. Press a ball of modelling clay around them and onto the dry bottle rim. Leave 1 cm of straw above the clay and space for a finger under the funnel. Check both tubes for stray clay.
3. Predict yes or no for each row. Cover the straw with a fingertip, then leave it open, then cover it again. Each time, the adult steadies the bottle without squeezing and pours 50 ml into the funnel in one quick movement. Start timing when the pour ends. After 10 seconds, record whether a pool remains in the bowl. Ignore individual drops.
4. Uncover the straw and let the funnel drain. Lift the clay and both tubes together, empty the bottle, dry the rim and press the same seal back into place. Keep the same depth and pour speed. Stop and wipe up spills immediately. Empty everything after use and wash hands.

If the two covered trials disagree, check the seal at the rim and around both tubes. Bubbles coming up the spout also give air a way out. Record what happened. For the extension, predict again and repeat the sequence with 25 ml each time.

## 📐 Model

The [Blender model](scripts/vented_funnel.py) uses [centimetres](dimensions.yaml). The mesh check measured a 3 cm neck opening, a 0.6 cm funnel bore and a 0.48 cm vent bore. The tubes have a 0.65 cm gap between their outer walls and at least 0.35 cm to the inside of the neck. The straw extends 1 cm above the clay. The model checks both paths along their axes. A temporary disc 1.3 cm across and 1 cm high blocks only the straw in the covered position. The saved scene shows the open position.

Only geometry is verified. Airtightness after refitting, the effect of water escaping in drops, the ten-second observation window, comfort for ages 7–12 and the 25-minute estimate need a family trial. No flow simulation or physical test has been recorded.

## 📚 Sources and supplies

- [Idaho State University’s states of matter experiments](https://www.isu.edu/physics/outreach/physics-outreach/states-of-matter-experiments/) describe a clay seal and a narrow funnel. The straw provides a repeatable opening through the clay. The [Federal Aviation Administration’s air experiment](https://www.faa.gov/media/28556#page=20) demonstrates displacement when the vent opens. The three pours, volumes and timing are our design choices.
- The [American Chemical Society’s elementary science safety guide](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/safetypractices/safety-in-the-elementary-school-science-classroom.pdf) covers immediate spill cleanup and keeping materials away from mouths on pages 14–15. Follow the [family water guidance](../../guide/langs/en.md) with an adult at the sink.
- Estimated extra cost is CZK 0 with leftover clay, a spare straw and a reused bottle. Borrow the funnel, measuring cup, clock, ruler and scissors if needed. No purchase or retail price is assumed.

## 📝 Changelog

- **v1.0** — Introduce *Funnel with an air vent* with Czech and English instructions, printable illustrations and a 3D assembly model.
