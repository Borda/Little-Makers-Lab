# 🍋 Lemon battery

Ages 8–12 with an adult, about 40 minutes. How many lemons joined in a row does it take before a red LED glows? The child pushes nothing sharp: an adult inserts a galvanised nail and a bare copper wire into each lemon. The child joins the lemons with clip leads, copper of one to the nail of the next, then moves one lead to include 1, 2, 3 or 4 lemons and watches the LED in a dark room. [Two bulbs on one path](../series-bulbs/README.md) shows that a single path runs through every part of a series circuit. [Solar electricity](../solar-electricity/README.md) turns light into electricity. Here a chemical reaction makes the electricity, and the child sees that cells in series add their push.

## 🧪 Family trial

Use a kitchen table indoors in a room that can be dimmed or darkened; the LED glows, or faintly glows, only in a dim room. Provide 4 juicy lemons, 4 galvanised nails about 5 cm long, 4 pieces of bare copper wire about 8 cm long, 1 red 5 mm LED, 5 crocodile-clip leads about 50 cm long and a tray. A multimeter is optional and can be borrowed.

1. Lay the lemons on the tray in a row, 10 cm apart, lemon 1 on the left. Rolling each lemon under a palm first frees more juice.
2. An adult pushes a nail into the left side of each lemon and a copper wire into the right side, both 3 cm deep and 3 cm apart. The metals must not touch inside the lemon. Keep the depth and spacing the same in every lemon.
3. The child joins the wire of lemon 1 to the nail of lemon 2 with a lead, then 2 to 3 and 3 to 4. These three leads stay in place for the whole test.
4. Clip the short leg of the LED (the cathode) to the nail of lemon 1. Clip the long leg (the anode) to the wire of lemon 1. Darken the room and wait one minute for the eyes to adjust.
5. Move only the long-leg lead to the wire of lemon 2, then 3, then 4. At each count, look at the LED from the side at arm's length and record "none", "dim" or "clear".
6. If nothing glows even with 4 lemons, check that each lead runs from a wire to a nail, then turn the LED round. An LED passes current in one direction only.

The card table has three rows, so it records 2, 3 and 4 lemons; the 1-lemon check is the first reading in step 3 of the card. Repeat the run from 1 to 4 lemons before drawing conclusions.

**What to expect.** One zinc–copper lemon cell gives roughly 0.9 V with no load, so four in series give about 3.6 V. The internal resistance of each lemon is high and the current is a small fraction of a milliampere. A red LED needs about 1.8 V before it conducts. Expect no light with 1 or 2 lemons and at best a dim glow with 3 or 4, visible only in a dark room. The card does not promise a bright light. With a borrowed multimeter on the volts setting, the child can measure the open-circuit voltage at each count and see it rise by about the same step per lemon. These figures are estimates from the literature, not family measurements.

**Why it works.** Zinc on the galvanised nail dissolves in the citric acid and leaves electrons behind in the metal. They flow through the leads and the LED to the copper, where hydrogen ions in the juice take them up. Each lemon adds its own push, so lemons in series add their voltages just like cells in a torch or a remote control. The lemon is only the acid; potatoes or vinegar work too. Sources adapted: D. J. Swartling and C. Morgan, "Lemon Cells Revisited—The Lemon-Powered Calculator", *Journal of Chemical Education* 75 (1998); the Royal Society of Chemistry fruit-cell classroom practical. No URL is given because neither was fetched for this draft.

**Safety.**

- An adult pushes in every nail and wire. Point ends away from hands.
- Do not eat or drink the lemons or juice afterwards: zinc and copper dissolve into them. Throw them away.
- Keep nails, copper wire and clips out of mouths and away from young children. Wash hands after the test.
- Never connect mains power or batteries to the lemons or the LED.
- Look at the LED from the side at arm's length, not close up.

**Estimated budget.** About CZK 150: lemons about CZK 40, nails and copper wire about CZK 30, a red LED under CZK 10 and a pack of clip leads about CZK 70. The tray is household equipment. The multimeter is optional and borrowed. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/lemon_battery.py) reads [centimetres](dimensions.yaml). Running `make model lemon-battery` built four 8 × 6 cm lemons 10 cm apart on a tray. Each holds a nail and a wire 3 cm apart and 3 cm deep, the same in every lemon. The tips stay 2.56 cm above the bottom peel. The 2 cm of exposed nail and 5 cm of exposed wire leave room for the clips. The 2.78 cm gap between the metals means they cannot touch.

| Lemons in series | Leads in the circuit (count) | Long-leg lead to the last wire, straight (cm) |
| ---------------- | ---------------------------- | --------------------------------------------- |
| 1                | 2                            | 15.1                                          |
| 2                | 3                            | 22.7                                          |
| 3                | 4                            | 31.7                                          |
| 4                | 5                            | 41.1                                          |

Each chain lead from a wire to the next nail runs 11.6 cm, and the short-leg lead to nail 1 runs 16.5 cm, both through a raised midpoint. Every path stays within 90% of a 50 cm lead, so one set of five leads covers all four counts without moving the lemons. The LED stands left of lemon 1 in the view.

The checks establish static fit only. Voltage, current, LED brightness and how long the lemons keep working need a physical trial. No electrical simulation or family results are recorded.

## 🔬 Checked science

- Zinc from the nail dissolves in the acidic citrus juice and leaves electrons behind, which drive the current through the LED.[^1]
- Cells joined in a row (positive to negative) add their voltages, so more lemons give a bigger push.[^2] The source uses ordinary batteries. A lemon cell is weak and has a high internal resistance, so the push adds but the current stays small.
- An LED lets current through in one direction only, so reversing its legs can make it light.[^3]
- Cells in a torch are joined in series and add up the same way.[^4] Replaced the card’s “remote-control cells” example with “torch cells”, which this source names.
- Zinc and copper dissolve into the lemons, so they are not eaten afterwards: unable to verify. The README safety line stays as a precaution. No source was opened for it.

## 📝 Changelog

- **v3.0** — Add the printable *Metal spacing and insertion depth* sheet and expand the illustrated build to 12 steps.
- **v2.0** — Add family play and discovery tasks to *Lemon battery* and revise the trial instructions.
- **v1.1** — Start the LED test on one lemon and move only the long leg’s clip through the series.
- **v1.0** — Replace inaccessible sources for *Lemon battery* and update the supporting notes.
- **v1.0** — Introduce *Lemon battery* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Orange/Lemon Battery, UC Davis Chemistry demonstrations, LibreTexts. <https://chem.libretexts.org/Courses/University_of_California_Davis/UCDemos/Orange_Lemon_Battery>. "Zn atoms dissolves in the acidic citrus juice leaving 2 negatively charged electrons" Fetched 2026-12-15.

[^2]: 3.2: Series Batteries, Electric Circuits VI Experiments, Workforce LibreTexts. <https://workforce.libretexts.org/Bookshelves/Electronics_Technology/Electric_Circuits_VI_-_Experiments_(Kuphaldt)/03%3A_DC_Circuits/3.02%3A_Series_Batteries>. "their respective voltages add" Fetched 2026-12-15.

[^3]: One Day Computer Interface Workshop, LEDs, MIT. <https://web.mit.edu/rec/www/workshop/LED.html>. "Since they are diodes, they pass current only in one direction, from anode to cathode." Fetched 2026-12-15.

[^4]: Electromotive Force: Terminal Voltage, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/21-2-electromotive-force-terminal-voltage>. "Series connections of voltage sources are common—for example, in flashlights, toys, and other appliances." Fetched 2026-12-15.
