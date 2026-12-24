# 💡 One-way light

Does the same LED light up when it faces the opposite way? [A bulb circuit](../bulb-circuit/README.md) asks whether the loop is complete. This card keeps the loop and changes the LED’s orientation.

## 🧪 Family trial

Cut an A4 sheet in half. On one half draw a rectangular track 16 × 8 cm. Its top side has 2 cm of line, a 2 cm gap for the resistor sign, 4 cm of line, a 4 cm gap for the card and 4 cm of line. The battery sign sits in a 1 cm gap in the middle of the bottom side, with its longer line and the + on the resistor’s side. Draw the LED symbol on a loose 4 × 4 cm card. Its line runs through the middle of two opposite sides, so the card fits the gap both ways.

First guess for A, B and C. Then move a pencil from + towards the LED. A pencil that reaches the wide side of the triangle goes on to −. A pencil that meets the bar first stops. Turn the same card half a turn for B and back again for C. The older child’s challenge reverses the battery on the second half of the sheet. The trace plays the rule and does not test a real LED.

An adult can check the prediction on a borrowed prewired classroom polarity demonstration with an enclosed AA supply and an LED with built-in current limiting. Follow the maker’s age and testing instructions. Use only a kit intended for both settings. Work on a dry table away from outlets. Switch off on damage or warming. If the LED fails to light in its reference setting, use the paper version. The estimated 20 minutes includes making the card. Reused paper and household tools can bring costs to CZK 0.

## 📐 Model

The [Blender assembly](scripts/one_way_lights.py) uses the [dimensions in centimetres](dimensions.yaml). The 4 × 4 cm card bridges the matching 4 cm gap in all three settings. The model checks alignment in each one. The triangle tip lies +1.37, −1.37 and +1.37 cm from its base along the track in A, B and C. Light output, print usability and family trials remain pending.

## 🔬 Checked science

- An LED lets current through in one direction only and the triangle in its symbol shows that direction.[^1]
- Connected the wrong way to a battery, an LED passes no current and stays dark. The same rule covers the turned card and an LED torch whose batteries all face the wrong way.[^2]
- The small arrows in the symbol stand for light.[^3]
- In the battery sign the longer line is the positive terminal.[^4]
- The pencil travels from + to −, the direction of conventional current.[^5] The card leaves out that electrons move the other way.
- The bar as a stop sign is a memory aid of this card, not a claim about the inside of an LED.
- The resistor appears only as a sign. That it limits the current in the optional kit: unable to verify in this review, so the card makes no claim about it.
- The safety limits, a prewired kit with built-in current limiting, a dry table and no outlets, are design choices of this card.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Lemon battery*. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *One-way light* and revise the trial instructions.
- **v1.1** — Reword the Predict question and the LED reason, and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for printed circuit lines.
- **v1.0** — Introduce *One-way light* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Current direction and the light emitting diode (LED), Department of Physics and Astronomy, University of Kentucky. <https://www.pa.uky.edu/sciworks/em/preview/volt3.htm>. "The triangle is meant to indicate that current flows only one way". Fetched 2026-12-20.

[^2]: Current direction and the light emitting diode (LED), Department of Physics and Astronomy, University of Kentucky. <https://www.pa.uky.edu/sciworks/em/preview/volt3.htm>. "the wrong way, no current flows and nothing happens at all." Fetched 2026-12-20.

[^3]: Current direction and the light emitting diode (LED), Department of Physics and Astronomy, University of Kentucky. <https://www.pa.uky.edu/sciworks/em/preview/volt3.htm>. "the curvy arrow is supposed to represent light being made." Fetched 2026-12-24.

[^4]: Physics, 19.2 Series Circuits, OpenStax. <https://openstax.org/books/physics/pages/19-2-series-circuits>. "the longer line represents the positive terminal of the battery, and the shorter line represents the negative terminal." Fetched 2026-12-24.

[^5]: University Physics Volume 2, 10.1 Electromotive Force, OpenStax. <https://openstax.org/books/university-physics-volume-2/pages/10-1-electromotive-force>. "positive charges leave the positive terminal, travel through the lamp, and enter the negative terminal." Fetched 2026-12-24.
