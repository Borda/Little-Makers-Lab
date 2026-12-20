# 💡 One-way light

Does the same LED light up when it faces the opposite way? [A bulb circuit](../bulb-circuit/README.md) asks whether the loop is complete. This card keeps the loop and changes the LED’s orientation.

## 🧪 Family trial

On a dry indoor table, draw a paper circuit with a 4 cm gap. Copy the LED symbol onto a 4 × 4 cm scrap. The triangle shows the direction in which the LED can conduct and the outward marks identify a light-emitting diode. The rectangle on the paper represents a current-limiting resistor. With the battery symbol and circuit fixed, start at + and trace through the LED symbol to − only in the direction of the triangle. Predict and try the same card facing forward, then facing backwards, then back in the first position. Record separately what the model permits and what any live circuit actually does.

An adult can verify the prediction on a borrowed prewired classroom polarity demonstration with an enclosed AA supply and an LED with built-in current limiting. Follow the maker’s age and testing instructions. Use only a kit intended for both settings. Keep the same LED, path and supply. Work on a dry table away from outlets. Switch off on damage or warming. If the LED fails to light in its reference setting, use the paper version. The estimated 20 minutes includes making the card. Reused paper and household tools can bring costs to CZK 0.

## 📐 Model

The [Blender assembly](scripts/one_way_lights.py) uses the [dimensions in centimetres](dimensions.yaml). The 4 × 4 cm tile bridges the matching 4 cm break in all three poses. The model checks alignment in each pose. The triangle tip shifts from its base by +1.37, −1.37 and +1.37 cm along the external path in A, B and C. It represents the tracing activity. Light output, print usability and family trials remain pending.

## 📚 Sources

- [Institution of Engineering and Technology](https://education.theiet.org/primary/teaching-resources/drawing-electrical-circuit-diagram-symbols/) shows the symbols for a series LED circuit and its protective resistor.
- [SparkFun’s LED tutorial](https://learn.sparkfun.com/tutorials/light-emitting-diodes-leds/all) explains the direction of current, forward voltage and limiting current. The paper trace shows the allowed direction.

## 🔬 Checked science

- An LED lets current through in one direction only; the triangle in its symbol shows that direction.[^1]
- Connected backward, an LED will not light, so a reversed card gives a dark LED.[^2]
- The example on the card that LED torch batteries are fitted by the + and − marks: unable to verify (no allowed source found); the claim is kept because it follows from the one-way rule, and it is listed for the family.
- Safety limits (a prewired kit with built-in current limiting, a dry table, no outlets) are design choices of this card, not science claims; the earlier safety page could not be opened (see report), so no source is cited for them.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *One-way light* and revise the trial instructions.
- **v1.1** — Reword the Predict question and the LED reason, and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for printed circuit lines.
- **v1.0** — Introduce *One-way light* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Current direction and the light emitting diode (LED), Department of Physics and Astronomy, University of Kentucky. <https://www.pa.uky.edu/sciworks/em/preview/volt3.htm>. "The triangle is meant to indicate that current flows only one way". Fetched 2026-12-20.

[^2]: Current direction and the light emitting diode (LED), Department of Physics and Astronomy, University of Kentucky. <https://www.pa.uky.edu/sciworks/em/preview/volt3.htm>. "the wrong way, no current flows and nothing happens at all." Fetched 2026-12-20.
