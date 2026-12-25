# 🥄 Conductivity tester

Compare a plain metal spoon, an uncoated rigid plastic spoon and the open gap. The child guesses light or dark before the trials. Keep the source, bulb and leads fixed. The empty gap is a check on the setup and the metal spoon provides a reference. A dark lamp alone cannot distinguish a poor connection from a material that passes too little current to light it.

## 🧪 Family trial

An adult wires a borrowed classroom kit beforehand on a dry indoor table. The kit has a fused AA holder, one 1.5 V incandescent lamp in a socket and three insulated clip leads. The lamp stays in series at all times. Trace the path from plus through the lamp to the gap before the first trial.

The child runs all three trials: writes the guesses, lays a spoon on the table with the ruler along its handle, takes one clip in each hand by the plastic sleeve, touches the bare handle at 0 and at 5 cm, watches the bulb, lays the clips apart and records the result. Touching needs no squeezing, keeps one hand on each clip and holds the two jaws 5 cm apart. The ruler sets the same spacing for both spoons and for the empty gap. It must be plastic, because a metal ruler could close the gap.

Only the adult fits and removes the one intact 1.5 V AA and stays by the trials. It goes in when the first spoon lies ready and the clips lie apart, stays in for the three trials and any challenge and comes out after them. A spoon can be swapped with the cell in, because the free clips then lie apart and the lamp stays in series. Any change to the wiring waits until the cell is out. Keep the cell out of children's reach between sessions. Hands, spoons and table stay dry. The clips touch only the spoons, never the holder, whose poles are never bridged. Test only the listed things and never use mains. If something warms up or looks damaged, the child lets go and calls the adult, who removes the cell. If metal stays dark, the child presses both clips onto bare metal, then the adult takes out the cell and checks it and the lamp. If the bulb lights with no spoon, the clips touch. Without a kit, the child draws the path and a spoon in its gap. This finds the gap but does not test the materials.

The 7–9 challenge touches the metal handle 2 cm and 8 cm apart. The 10–12 challenge puts a torn strip of the paper under one clip. The AA stays in for the challenges. The child touches the clips only to the spoon, never to the holder or the lamp socket.

Allow about 20 minutes. The adult needs about 5 minutes for the wiring, the child about 5 minutes for the path and the guesses, and the three trials take about 10 minutes. Reuse spoons, paper, a ruler and a pencil and borrow the circuit set. A compatible cell already on hand keeps the material cost at CZK 0. An optional replacement at about CZK 20 is a planning estimate. No new purchase is required.

## 📐 Model

The [assembly](scripts/conductivity_tester.py) uses the [dimensions](dimensions.yaml) in centimetres. Both spoon handles measure 1.25 cm across and seat under two clips 5.00 cm apart. The holder fits a representative 5.00 × 1.44 cm AA. After these checks the saved model shows the state before the first trial: an empty holder, a dark bulb, an open gap, two spoons and the AA beside them. The geometry establishes fit only. Electrical performance, print and family trials are pending.

## 📚 Sources

- [OpenStax on conductors and insulators](https://openstax.org/books/college-physics-2e/pages/18-2-conductors-and-insulators) explains why charge moves more easily through metal than through plastic. The two spoons and the open gap test that distinction at the same pair of contacts.
- [OpenStax on electric hazards](https://openstax.org/books/college-physics-2e/pages/20-6-electric-hazards-and-the-human-body) describes short circuits, heat from worn insulation and how wet skin lowers resistance. Dry surfaces, classroom-rated equipment and disconnected power during adjustments are design choices of this lab. [Energizer E91 datasheet](https://data.energizer.com/pdfs/E91_Max_EU.pdf) gives "Nominal Voltage: 1.5 volts", a length of 49.50–50.50 mm and a diameter of 13.70–14.50 mm. Fetched 2026-12-24.

## 🔬 Checked science

- Metals let charge move through them easily, so a bare metal spoon completes the circuit.[^1]
- Glass, rubber and plastic do not let charge move through them; cables use metal wire with a plastic cover.[^2] A plastic spoon stays dark because it passes far too little current to light the bulb, not because it passes exactly none.
- Current flows only along a closed path from one battery terminal through the load to the other, so the open gap stays dark.[^3]
- A short circuit is a low-resistance path across a source, so the two holder poles are never linked directly.[^4]
- Heat from a short circuit can melt or ignite nearby material, so the family stops at heating or damage.[^5] The page describes a 120 V short; a 1.5 V AA is far weaker, but the same rule is kept for the kit.

## 📝 Changelog

- **v3.1** — Clarify the supplies, the adult help, the challenges, the troubleshooting, steps 2, 3 and 4 and building step 3. Correct the English wording of the link to the next lab. Redraw the troubleshooting pictures, the test pictures, the walkthrough and building picture 3. Let the child hold the clips by their plastic sleeves while an adult fits and removes the battery.

- **v3.0** — Add a simpler start and a link to *Two bulbs in series*. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.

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
