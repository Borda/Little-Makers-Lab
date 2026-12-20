# 🥄 Conductivity tester

Compare a plain metal spoon, an uncoated rigid plastic spoon and the open gap. Ask the child to predict light or dark before each trial. Keep the source, bulb and leads fixed. The empty gap is a check on the setup and the metal spoon provides a reference. A dark lamp alone cannot distinguish a poor connection from a material that passes too little current to light it.

## 🧪 Family trial

On a dry indoor table, draw A–C and trace from plus through the lamp. The paper test finds the gap and identifies where material matters. Use a protected classroom kit for any live observation. The adult keeps the 1.5 V incandescent lamp in series at all times, fits one intact 1.5 V AA as the kit recommends, and operates the leads throughout. Use a kit with a fused holder, fitted insulated clips and matching rated parts. Never bridge the holder poles or use mains. Clip to two separated points on a clean dry handle. Remove the cell before swapping samples and keep it out of children's reach. Stop for heating or damage. If metal stays dark, check the unpowered kit and clean contacts before comparing materials. Keep paper results and live observations separate.

Allow about 20 minutes. Reuse spoons, paper and a pencil and borrow the circuit set. A compatible cell already on hand keeps the material cost at CZK 0. An optional replacement at about CZK 20 is a planning estimate. No new purchase is required.

## 📐 Model

The [assembly](scripts/conductivity_tester.py) uses the [dimensions](dimensions.yaml) in centimetres. The spoon handle measures 1.25 cm across and the two flat contact pads are 5.50 cm apart. The checked tray fits a 5.00 × 1.44 cm representative AA. The open gap clears both pads. The saved model shows the metal reference. The plastic trial uses the same representative test envelope. The geometry establishes fit only. Electrical performance, print and family trials are pending.

## 📚 Sources

- [OpenStax on conductors and insulators](https://openstax.org/books/college-physics-2e/pages/18-2-conductors-and-insulators) explains why charge moves more easily through metal than through plastic. The two spoons and the open gap test that distinction at the same pair of contacts.
- [OpenStax on electric hazards](https://openstax.org/books/college-physics-2e/pages/20-6-electric-hazards-and-the-human-body) describes short circuits, heat from worn insulation and how wet skin lowers resistance. Dry surfaces, classroom-rated equipment and disconnected power during adjustments are design choices of this lab. [Energizer E91 datasheet](https://data.energizer.com/pdfs/E91_Max_EU.pdf) supplies representative AA dimensions.

## 🔬 Checked science

- Metals let charge move through them easily, so a bare metal spoon completes the circuit.[^1]
- Glass, rubber and plastic do not let charge move through them; cables use metal wire with a plastic cover.[^2] A plastic spoon stays dark because it passes far too little current to light the bulb, not because it passes exactly none.
- Current flows only along a closed path from one battery terminal through the load to the other, so the open gap stays dark.[^3]
- A short circuit is a low-resistance path across a source, so the two holder poles are never linked directly.[^4]
- Heat from a short circuit can melt or ignite nearby material, so the adult stops at heating or damage.[^5] The page describes a 120 V short; a 1.5 V AA is far weaker, but the same rule is kept for the kit.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Conductivity tester* and revise the trial instructions.

- **v1.1** — Use OpenStax to explain the difference between conductors and insulators.

- **v1.1** — Make adult steps clearer, reword the science reason and add checked-science sources.

- **v1.0** — Reuse shared 3D helpers for rounded electrical contacts, insulated leads and single-axis mesh measurements.

- **v1.0** — Introduce *Conductivity tester* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: College Physics 2e, 18.2 Conductors and Insulators, OpenStax. <https://openstax.org/books/college-physics-2e/pages/18-2-conductors-and-insulators>. "Some substances, such as metals and salty water, allow charges to move through them with relative ease." Fetched 2026-12-15.

[^2]: College Physics 2e, 18.2 Conductors and Insulators, OpenStax. <https://openstax.org/books/college-physics-2e/pages/18-2-conductors-and-insulators>. "The conducting wires allow electrons to move freely through the cables, which are shielded by rubber and plastic." Fetched 2026-12-15.

[^3]: College Physics 2e, 20.1 Current, OpenStax. <https://openstax.org/books/college-physics-2e/pages/20-1-current>. "A closed path for current to flow through is supplied by conducting wires connecting a load to the terminals of a battery." Fetched 2026-12-15.

[^4]: College Physics 2e, 20.6 Electric Hazards and the Human Body, OpenStax. <https://openstax.org/books/college-physics-2e/pages/20-6-electric-hazards-and-the-human-body>. "A short circuit is an undesired low-resistance path across a voltage source." Fetched 2026-12-15.

[^5]: College Physics 2e, 20.6 Electric Hazards and the Human Body, OpenStax. <https://openstax.org/books/college-physics-2e/pages/20-6-electric-hazards-and-the-human-body>. "Thermal energy delivered at this rate will very quickly raise the temperature of surrounding materials, melting or perhaps igniting them." Fetched 2026-12-15.
