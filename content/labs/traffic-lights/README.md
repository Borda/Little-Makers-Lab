# 🚦 Paper traffic lights

Use four paper states and a movable arrow to build a desktop program. The arrow shows the stored state and a press followed by a release moves it one place. A full cycle is red → red and yellow → green → yellow → red. The Czech wording of the signal patterns is not yet checked against the law (see Checked science). The button timing is a rule for this tabletop model.

## 🧪 Trial

Reset to red before each trial, then compare one short press, one 3 s hold and two short presses. The rule predicts final cards 2, 2 and 3. The second release in the last trial is the only additional event. Use the same cards, order and starting position throughout. Use the model indoors on a clear table. Help with scissors as needed and stop if the child has trouble cutting the cards. Reused cardstock costs nothing. New paper used is estimated at CZK 2–10 and a shared set of markers, ruler and scissors at CZK 150–350.

For ages 10 and up, a borrowed micro:bit can show state numbers 1–4 on its LEDs. Start at 1 with button A released. In MakeCode, repeatedly read [button A's current state](https://makecode.microbit.org/reference/input/button-is-pressed). If A was down and is now up, advance once and update the LEDs, wrapping from 4 to 1. Save the current reading for the next check. Use short presses that can be detected and leave time for each LED update. Repeat the three trials and compare the display with the paper arrow. This optional translation to hardware has not been tested.

## 📐 Geometry

`make model traffic-lights` verified four 5 × 8 cm cards with 1 cm gaps, 1.65 cm circles within their boundaries, the 1.6 × 2 cm arrow centred below card 1 and clearance for the 4 cm button card. The Blender scene shows the starting state. Print, physical and child trials are pending.

## 🔬 Checked science

- A road signal shows red and amber together before green, and the pair means keep stopped until green shows.[^1] This is the United Kingdom signal. The order red, red and yellow, green, yellow, red is the model's cycle.
- The Czech signal patterns in Act No. 361/2000 Coll., § 70(2): unable to verify, because the e-Sbírka page fails its TLS check and returned no text, so the earlier link was removed.
- A machine can remember its current state and change it with each input, like the arrow marking which card is on.[^2] The source is a formal model with symbols; the paper arrow is an everyday picture of it.

## 📝 Changelog

- **v1.2** — Add checked-science sources, flag the unchecked Czech signal law, and reword the press test.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Paper traffic lights* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The Highway Code: Light signals controlling traffic, GOV.UK. <https://www.gov.uk/guidance/the-highway-code/light-signals-controlling-traffic>. "Do not pass through or start until GREEN shows." Fetched 2026-12-15.

[^2]: Models of Computation, Lecture 3: Finite-State Machines, University of Illinois Urbana-Champaign CS 374. <https://courses.grainger.illinois.edu/CS374AL1/fa2024/lec/notes/models/03-automata.pdf>. "At all times, the machine has a current state q." Fetched 2026-12-15.
