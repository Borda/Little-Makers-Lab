# 💧 Tank level switch

Move a paper water level through the same ten readings under two switching rules. Flip a token only when the rule changes the pump state. A uses one mark at 5. B uses two marks at 3 and 7. This activity compares the timing of switches, while [Float controller](../float-regulator/README.md) shows a moving float diverting actual water.

## 🧪 Fair test

Keep the tank, slider, token, initial off state and the order of the readings fixed. Count off-to-on changes only. A uses on below 5 and off at 5 or above. B uses on below 3 and off at 7 or above. B keeps its current state at 3 through 6. Run from 8 to 8, counting at each reading in order. With the printed sequence, A starts three times and B starts once. At level 6 after the dip to 2, A is off and B is on. The child supplies the level changes independently of the pump token. The model omits flow, timing and feedback from the pump to the tank.

To demonstrate it again, hand a friend the two threshold strips and invite a guess. Reset the token to off and replay from the first 8 each time. The token can lie face-up next to the board, leaving the tank and both threshold positions clear.

## 📐 Geometry

The tank is 8 × 9 cm on a 14 × 14 cm board. The 7 × 1 cm slider sits directly on the board, with 0.50 cm of lateral clearance from each wall. The Blender model checks that the board supports all ten slider positions. Both 2 × 9 cm threshold strips align to the bottom and right wall in turn, with marks meeting the 1 cm scale ticks at 5 for A and 3 and 7 for B. Run `make model tank-level-switch` to repeat these checks.

## 🧰 Materials and test site

Use two sheets of card at a dry, flat table. An adult can help with measuring and scissors. The model uses paper, so it needs no water, electricity or powered pump. Reused card is suitable, with an estimated cost of CZK 0–10. Print, physical reconstruction and child trials are pending.

## 🔬 Checked science

- Two switching thresholds preserve the previous state between the thresholds. With the printed sequence and rules, this removes two starts caused by the level oscillating between 4 and 6. The thresholds and counts are properties of the paper model.[^1]
- A home thermostat can use different thresholds to act as the temperature falls and rises. Its state between the thresholds then depends on the earlier temperature.[^2]

## 📝 Changelog

- **v1.0** — Introduce *Tank level switch* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: Bistability in ODE and Boolean network models, Matthew Macauley, Clemson University, p. 4. <https://www.math.clemson.edu/~macaule/classes/f17_math4500/slides/math4500_part2_bistability_h.pdf#page=4>. "on its current state and past state" Fetched 2026-12-20.

[^2]: Bistability in ODE and Boolean network models, Matthew Macauley, Clemson University, p. 4, Thermostat example. <https://www.math.clemson.edu/~macaule/classes/f17_math4500/slides/math4500_part2_bistability_h.pdf#page=4>. "If the temperature is T < 66 (e.g., in winter), the heat is on." Fetched 2026-12-20.
