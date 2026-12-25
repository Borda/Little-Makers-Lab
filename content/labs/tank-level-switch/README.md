# 💧 Tank level switch

Move a paper water level through the same ten readings under two switching rules. Turn the pump lever only when the rule changes the pump state. One strip has a single mark at 5. The other has two marks at 3 and 7. This activity compares the timing of switches, while [Float controller](../float-regulator/README.md) shows a moving float diverting actual water.

## 🧪 Fair test

Keep the tank, water, lever, initial off state and the order of the readings fixed. Count off-to-on changes only. The child reads the field beside the top edge of the water. Field I means on, field 0 means off and the empty field between two marks means that the lever stays as it is. The printed readings are all even and the marks lie at odd ticks, so the water edge never meets a mark. Run from 8 to 8, counting at each reading in order. With the printed sequence, the strip with one mark starts the pump three times and the strip with two marks starts it once. At level 6 after the dip to 2, the first rule is off and the second is on. The child supplies the level changes independently of the pump lever. The model omits flow, timing and feedback from the pump to the tank.

Two rows in succession double both counts, because each row ends at 8 with the lever on 0. Changing one number to 2 or 8 gives different results for different positions. For example, 8 in place of the only 2 leaves the strip with two marks without any start.

To demonstrate it again, hand a friend the two strips and invite a guess. Turn the lever to 0 and replay from the first 8 each time.

## 📐 Geometry

The tank is a folded card sleeve 14.85 × 15 cm with an opening 6 cm wide and a floor 4 cm above the lower edge. The water is one blue card, 10 × 16 cm, inside the sleeve. Its top edge is the level and its lower end is the handle. A 4.5 cm spacer glued opposite the fold guides the water with 0.35 cm of side play, keeps it at least 1 cm behind both walls and gives the split pin a third layer of card. The water stands out below by 4 cm at reading 8 and by 10 cm at reading 2.

Each mark strip hangs from the top edge by a 2 cm hook and its lower end is tucked 1 cm under a strap. The hook brings the strip back to the same height after every swap. The child draws the marks along the edge of the water set to 5, and to 3 and 7, so the marks agree with the scale even when a cut is a little off. The lever points up to 0 and down to I, as the fields on the strips do. It clears the strip by 0.5 cm. Run `make model tank-level-switch` to repeat these checks. The model stacks the layers flat. It leaves out the tape, the legs of the pin and the small bend of the strip under its strap.

## 🧰 Materials and test site

Use two sheets of card at a dry, flat table. Reused card is suitable, and a pale sheet coloured blue replaces the blue one. All pale parts come from one A4 sheet. The child cuts straight lines in thin card with round-tipped scissors. The adult makes one hole with a pencil over modelling clay. The split pin and the clay stay away from small children, who could choke. The model needs no water, electricity or powered pump. The estimated cost is CZK 10–40. Allow about 25 to 45 minutes for the build and 10 to 15 minutes for both rows and tidying up. Physical reconstruction and child trials are pending. They need to show whether the glued sleeve lets the water slide freely and whether the lever stays where the child leaves it.

## 🔬 Checked science

- A thermostat can switch heating on at one temperature and off at a higher one.[^2] It is a state machine with the modes on and off.[^1]
- The counts and the state kept between the marks follow from the rules printed on the paper strips. They are properties of this model.

## 📝 Changelog

- **v4.0** — Turn the flat card into a folded tank with a cut opening. Slide a tall blue card inside it as the water. Hang both mark strips on the top edge and draw their marks at the edge of the water. Replace the loose token by a pump lever on a split pin. Update the picture guide to 8 steps, the troubleshooting, supplies, model and time. Set the time to 40–80 minutes.
- **v3.0** — Add a simpler start and a link to *Paper tilt counter*. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Tank level switch* and revise the trial instructions.
- **v1.0** — Introduce *Tank level switch* as a Czech and English activity card with illustrations, a checked 3D model.

[^2]: Foundations of Embedded Systems, University of Iowa, Executions of Thermostat, p. 4. <https://homepage.cs.uiowa.edu/~tinelli/classes/4980/Spring20/notes/chap9a.pdf#page=4>. "Mode-switch to on enabled when T ≤ 62" and "Mode-switch to off enabled when T ≥ 68" Fetched 2026-12-24.

[^1]: Foundations of Embedded Systems, University of Iowa, Self-Regulating Switching Thermostat, p. 3. <https://homepage.cs.uiowa.edu/~tinelli/classes/4980/Spring20/notes/chap9a.pdf#page=3>. "State machine with two modes: on and off" Fetched 2026-12-24.
