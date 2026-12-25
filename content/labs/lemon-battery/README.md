# 🍋 Lemon battery

Ages 10–12, about 40 minutes. How many lemons joined in a row does it take before a red LED glows? An adult inserts a galvanised nail and a bare copper wire into each lemon. The child rolls and lays out the lemons, joins them with clip leads, copper of one to the nail of the next, then moves one red clip to include 2, 3 or 4 lemons and watches the LED in a dark room. The range starts at 10 because the child alone has to spread two thin LED legs, keep two clips apart on them and follow the direction of five leads. [Two bulbs on one path](../series-bulbs/README.md) shows that a single path runs through every part of a series circuit. [Solar electricity](../solar-electricity/README.md) turns light into electricity and is the next lab. Here a chemical reaction makes the electricity, and the child sees that cells in series add their push.

## 🧪 Family trial

Use a kitchen table indoors in a room that can be darkened. Provide 4 juicy lemons, 4 galvanised nails about 5 cm long, 4 stiff pieces of bare copper wire 8 cm long that an adult cuts with wire cutters, 1 red 5 mm LED, 5 crocodile-clip leads about 50 cm long (one red, one black and three others) and a plastic tray 50 cm long. A wipe-clean placemat can replace the tray. Avoid a bare metal baking sheet, which could connect the two LED clips.

1. The child rolls each lemon under a palm and lays the four in a row on the tray, 9 cm from middle to middle, with room for the LED beside lemon 1.
2. An adult pushes a nail and a copper wire into each lemon, 3 cm deep and 3 cm apart, with the nail always on the side nearer the LED. The metals must not touch inside the lemon.
3. The child joins the wire of lemon 1 to the nail of lemon 2 with a lead, then 2 to 3 and 3 to 4. These three leads stay in place for the whole test.
4. The child compares the LED legs, spreads them into a V, clips the red lead to the longer leg and the black lead to the shorter one. The black lead then goes to the nail of lemon 1 and stays there.
5. The child writes a guess, light or dark, for each row of the table. The free red clip goes to the copper wire of lemon 2. After one minute in the dark the child looks at the LED from the side at arm's length and records none, faint or clear.
6. The child switches the light on, moves only the red clip to lemon 3 and repeats the test, then does the same with lemon 4.

In the challenge the child leaves four lemons connected and swaps the two clips on the LED legs. Swapping them back resets the test.

**What to expect.** A faint glow at best, visible only in a dark room. The number of lemons at which it appears depends on the lemons, the nails and the LED, so the card does not promise a result. No glow even at four lemons is a valid record. If that happens, check that each lead between lemons runs from copper to nail, that the clips on the LED do not touch and that the black lead holds the shorter leg. A borrowed multimeter on the volts setting can show the voltage growing with each lemon. It is optional and does not appear on the card.

**Safety.**

- An adult cuts the wires and pushes in and pulls out every nail and wire. Keep fingers away from the points.
- Do not eat or drink the lemons or juice afterwards. Throw them away.
- Keep nails, copper wire and clips out of mouths and away from young children. Wash hands after the test.
- Never connect mains power or batteries to the lemons or the LED.
- Look at the LED from the side at arm's length, not close up.

**Estimated budget.** About CZK 150: lemons about CZK 40, nails and copper wire about CZK 30, a red LED under CZK 10 and a pack of clip leads about CZK 70. The tray is household equipment. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/lemon_battery.py) reads [centimetres](dimensions.yaml). Running `make model lemon-battery` built four 8 × 6 cm lemons 9 cm apart on a 50 cm tray. Each holds a nail and a wire 3 cm apart and 3 cm deep, the same in every lemon. The tips stay 2.56 cm above the bottom peel. The 2 cm of exposed nail and 5 cm of exposed wire leave room for the clips. The 2.78 cm gap between the metals means they cannot touch. The LED lies on the tray with its legs spread into a V, which keeps the two clips 1.06 cm apart.

| Lemons in series (count) | Leads in the circuit (count) | Long-leg lead to the last wire, straight (cm) |
| ------------------------ | ---------------------------- | --------------------------------------------- |
| 1                        | 2                            | 15.5                                          |
| 2                        | 3                            | 22.5                                          |
| 3                        | 4                            | 30.6                                          |
| 4                        | 5                            | 39.0                                          |

Each chain lead from a wire to the next nail runs 11.1 cm, and the short-leg lead to nail 1 runs 18.0 cm, both through a raised midpoint. Every path stays within 90% of a 50 cm lead, so one set of five leads covers all counts without moving the lemons.

The checks establish static fit only. Voltage, current, LED brightness and how long the lemons keep working need a physical trial. No electrical simulation or family results are recorded.

## 🔬 Checked science

- Zinc from the nail dissolves in the acidic citrus juice and leaves electrons behind.[^1] They travel through the lead towards the copper.[^5]
- Cells joined in a row (positive to negative) add their voltages, so more lemons give a bigger push.[^2] The source uses ordinary batteries. A lemon cell is weak, so the push adds but the current stays small.
- The LED lights only when there is enough push: several lemon cells are joined to reach enough voltage for an LED.[^6]
- An LED lets current through in one direction only, so the challenge with swapped clips changes the result.[^3]
- Cells in a torch are joined in series and add up the same way.[^4]
- Rolling a lemon frees juice inside it.[^7]
- The lemons are not eaten after the test.[^8]

## 📝 Changelog

- **v4.1** — Clarify the troubleshooting. Correct the English wording of the adult help, step 3 and building step 7. Redraw the troubleshooting pictures.
- **v4.0** — Add a simpler start and a link to *Solar power station*. Set the suggested age to 10–12 instead of 8–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Metal spacing and insertion depth* sheet and expand the illustrated build to 12 steps.
- **v2.0** — Add family play and discovery tasks to *Lemon battery* and revise the trial instructions.
- **v1.1** — Start the LED test on one lemon and move only the long leg’s clip through the series.
- **v1.0** — Replace inaccessible sources for *Lemon battery* and update the supporting notes.
- **v1.0** — Introduce *Lemon battery* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Orange/Lemon Battery, UC Davis Chemistry demonstrations, LibreTexts. <https://chem.libretexts.org/Courses/University_of_California_Davis/UCDemos/Orange_Lemon_Battery>. "Zn atoms dissolves in the acidic citrus juice leaving 2 negatively charged electrons" Fetched 2026-12-15.

[^5]: How to make a lemon battery, Australian National University College of Science and Medicine. <https://science.anu.edu.au/engagement/science-lab-experiments-home-school/how-make-lemon-battery>. "Electrons travel through the external wire toward the copper strip, generating an electric current." Fetched 2026-12-24.

[^2]: 3.2: Series Batteries, Electric Circuits VI Experiments, Workforce LibreTexts. <https://workforce.libretexts.org/Bookshelves/Electronics_Technology/Electric_Circuits_VI_-_Experiments_(Kuphaldt)/03%3A_DC_Circuits/3.02%3A_Series_Batteries>. "their respective voltages add" Fetched 2026-12-15.

[^6]: How to make a lemon battery, Australian National University College of Science and Medicine. <https://science.anu.edu.au/engagement/science-lab-experiments-home-school/how-make-lemon-battery>. "To build up enough voltage for an LED, connect your lemon cells in a series circuit." Fetched 2026-12-24.

[^3]: One Day Computer Interface Workshop, LEDs, MIT. <https://web.mit.edu/rec/www/workshop/LED.html>. "Since they are diodes, they pass current only in one direction, from anode to cathode." Fetched 2026-12-15.

[^4]: Electromotive Force: Terminal Voltage, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/21-2-electromotive-force-terminal-voltage>. "Series connections of voltage sources are common—for example, in flashlights, toys, and other appliances." Fetched 2026-12-15.

[^7]: How to make a lemon battery, Australian National University College of Science and Medicine. <https://science.anu.edu.au/engagement/science-lab-experiments-home-school/how-make-lemon-battery>. "Roll each lemon firmly on a table with your palm to break the internal juice vesicles without breaking the skin." Fetched 2026-12-24.

[^8]: How to make a lemon battery, Australian National University College of Science and Medicine. <https://science.anu.edu.au/engagement/science-lab-experiments-home-school/how-make-lemon-battery>. "Do not consume the lemons after inserting metal nails and copper wire into them." Fetched 2026-12-24.
