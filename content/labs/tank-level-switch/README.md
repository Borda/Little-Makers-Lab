# 💧 Tank level switch

Move a paper water level through the same ten readings under two switching rules. Turn a token only when the rule changes the pump state. One strip has a single mark at 5. The other has two marks at 3 and 7. This activity compares the timing of switches, while [Float controller](../float-regulator/README.md) shows a moving float diverting actual water.

## 🧪 Fair test

Keep the tank, water strip, token, initial off state and the order of the readings fixed. Count off-to-on changes only. The child reads the field beside the top edge of the water. Field I means on, field 0 means off and the empty field between two marks means that the token stays as it is. The printed readings are all even and the marks lie at odd ticks, so the water edge never meets a mark. Run from 8 to 8, counting at each reading in order. With the printed sequence, the strip with one mark starts the pump three times and the strip with two marks starts it once. At level 6 after the dip to 2, the first rule is off and the second is on. The child supplies the level changes independently of the pump token. The model omits flow, timing and feedback from the pump to the tank.

Two rows in succession double both counts, because each row ends at 8 with the token on 0. Changing one number to 2 or 8 gives different results for different positions. For example, 8 in place of the only 2 leaves the strip with two marks without any start.

To demonstrate it again, hand a friend the two strips and invite a guess. Turn the token to 0 and replay from the first 8 each time. The token lies beside the board, leaving the tank and the strip clear.

## 📐 Geometry

The tank is 8 × 9 cm on a 14 × 11 cm board, 3 cm from its left edge and 1 cm above its lower edge. Only even levels are numbered, so a child can write large digits. The 7 × 1 cm water strip sits directly on the board, with 0.50 cm of lateral clearance from each wall. The Blender model checks that the board supports all ten positions. Both 2 × 9 cm strips align to the tank floor and the wall without numbers in turn, with marks meeting the 1 cm ticks at 5, and at 3 and 7. Run `make model tank-level-switch` to repeat these checks.

## 🧰 Materials and test site

Use two sheets of card at a dry, flat table. Reused card is suitable, and a pale sheet coloured blue replaces the blue one. The child cuts straight lines in thin card with round-tipped scissors. The model needs no water, electricity or powered pump. The estimated cost is CZK 0–10. Allow about 20 minutes for the build and 10 minutes for both rows. Physical reconstruction and child trials are pending.

## 🔬 Checked science

- A thermostat can switch heating on at one temperature and off at a higher one.[^2] It is a state machine with the modes on and off.[^1]
- The counts and the state kept between the marks follow from the rules printed on the paper strips. They are properties of this model.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Paper tilt counter*. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Tank level switch* and revise the trial instructions.
- **v1.0** — Introduce *Tank level switch* as a Czech and English activity card with illustrations, a checked 3D model.

[^2]: Foundations of Embedded Systems, University of Iowa, Executions of Thermostat, p. 4. <https://homepage.cs.uiowa.edu/~tinelli/classes/4980/Spring20/notes/chap9a.pdf#page=4>. "Mode-switch to on enabled when T ≤ 62" and "Mode-switch to off enabled when T ≥ 68" Fetched 2026-12-24.

[^1]: Foundations of Embedded Systems, University of Iowa, Self-Regulating Switching Thermostat, p. 3. <https://homepage.cs.uiowa.edu/~tinelli/classes/4980/Spring20/notes/chap9a.pdf#page=3>. "State machine with two modes: on and off" Fetched 2026-12-24.
