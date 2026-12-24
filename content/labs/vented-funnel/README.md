# 🌬️ Funnel with an air vent

What does water in the funnel do when a finger covers the straw? Covering the straw lets a child change the air route without moving the funnel. [Connected vessels](../connected-vessels/README.md) compares water levels at rest. Here the child looks for a change in flow as water takes the place of air. The trail goes on to the [one-way flap](../one-way-flap/README.md), which lets air through from one side only.

## 🧪 Family trial

1. Work on a flat surface beside an indoor sink. Use a clean, empty plastic drink bottle with a neck opening of about 3 cm, such as a wide-necked milk bottle, because the two tubes and the gap between them span 2.15 cm, and a funnel with a narrow outlet and room for at least 50 ml. The child cuts a straight 5 cm piece of drinking straw. Keep the straw away from mouths.
2. Stick a pea of modelling clay to the funnel stem, 15 mm from its lower end, and press the straw against it. Wind a roll of clay round both tubes. Leave 1 cm of straw above the clay. Making the collar first means that nothing can drop into the bottle.
3. Slide both tubes into the dry neck and press the clay onto the rim all the way round. Check both tubes for stray clay.
4. Predict yes or no for each row. Cover the straw with a fingertip, then leave it open, then cover it again. Each time, an adult holds the bottle low without squeezing it. The child sets the straw with one hand and pours 50 ml into the funnel in one go with the other. Count to 10 from the end of the pour. Record whether a pool remains in the bowl. A few drops count as no.
5. Uncover the straw and let the funnel drain into the bottle. Leave the seal in place for the next pour. Stop and wipe up spills immediately. Empty everything after use and wash hands.

If the two covered trials disagree, check the seal at the rim and around both tubes. Bubbles coming up the spout also give air a way out. Record what happened. For the challenges, open the straw for a blink at a time and count the blinks, or cover the straw and pour only 25 ml. Empty the bottle before the water reaches the straw.

A younger helper guards the straw and counts aloud. The full activity is for ages 7–12. The adult holds the bottle and does nothing else unless water spills.

## 📐 Model

The [Blender model](scripts/vented_funnel.py) uses [centimetres](dimensions.yaml). The mesh check measured a 3 cm neck opening, a 0.6 cm funnel bore and a 0.48 cm vent bore. The tubes have a 0.65 cm gap between their outer walls and at least 0.35 cm to the inside of the neck. The straw extends 1 cm above the clay. The model checks both paths along their axes. A temporary disc 1.3 cm across and 1 cm high blocks only the straw in the covered position. The saved scene shows the open position.

Only geometry is verified. Airtightness after refitting, the effect of water escaping in drops, the ten-second observation window, pouring with one hand at age 7 and the 25-minute estimate need a family trial. No flow simulation or physical test has been recorded.

## 📚 Sources and supplies

- The [Federal Aviation Administration’s air experiment](https://www.faa.gov/media/28556#page=20) describes a clay seal around a funnel and demonstrates displacement when the vent opens. The straw provides a repeatable opening through the clay. The three pours, volumes and timing are our design choices.
- [Louisiana State University’s teaching lab safety rules](https://apa.lsu.edu/ehs/safety/research/general_teaching_labs_safety_rules.php) call for reporting spills immediately and prohibit mouth pipetting. In this activity the straw is an air vent. Keep it away from mouths and wipe up spilled water at once. Follow the [family water guidance](../../guide/langs/en.md) with an adult at the sink.
- Estimated extra cost is CZK 0 with leftover clay, a spare straw and a reused bottle. Borrow the funnel, measuring cup, ruler and scissors if needed. No purchase or retail price is assumed.

## 🔬 Checked science

- Air in the bottle takes up space and stops the water flowing in from the sealed funnel.[^1] The source uses a jug and a funnel with a clay seal; the card uses a bottle, clay and a straw.
- When a hole opens in the seal, air leaves the bottle as the water flows in to replace it.[^2]
- The card asks why a full bottle glugs when tipped over the sink. Pouring from a bottle glugs because the air pressure outside pushes air in through the neck as the liquid leaves.[^3] The source describes drinking from an inverted bottle; the card applies the same cause to a pouring bottle.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *One-way flap*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Funnel with an air vent* and revise the construction steps.
- **v1.1** — Cite LSU’s rules on spills and pipetting.
- **v1.1** — Replace the timer with an adult counting to 10 and add checked-science sources.
- **v1.0** — Introduce *Funnel with an air vent* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Fluidity, Aeronautics: An Educator's Guide, Federal Aviation Administration. <https://www.faa.gov/media/28556#page=20>. "The air inside the jug took up space and prevented the water from flowing from the funnel into it." Fetched 2026-12-15.

[^2]: Fluidity, Aeronautics: An Educator's Guide, Federal Aviation Administration. <https://www.faa.gov/media/28556#page=20>. "air rushed out of the bottle as water flowed in to replace it." Fetched 2026-12-15.

[^3]: The physics of gurgling, Hong Kong Observatory. <https://www.hko.gov.hk/en/education/earth-science/physics-in-daily-life/00391-the-physics-of-gurgling.html>. "Because of the air pressure outside, air forces its way through the neck of the bottle and bubbles up." Fetched 2026-12-15.
