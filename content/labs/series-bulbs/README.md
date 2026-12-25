# 💡 Two bulbs in series

Lay two paper bulbs in one drawn path and trace it with a finger. Compare A with both in place, B without the bulb nearer minus and C without the bulb nearer plus. Putting the first bulb back before removing the second moves the gap and keeps everything else the same.

## 🧪 Family trial

Draw a path 20 cm wide and 10 cm high on landscape A4 with two 4 cm gaps. Cut two 4 × 4 cm paper bulbs. Guess how many bulbs light in A, B and C. Trace from plus to minus without skipping a gap and note where the finger stops. The paper shows whether the path is closed. Only the kit shows light.

Use a borrowed classroom kit for the optional live comparison. Use the kit manual to select a fused single-AA holder, two matched incandescent bulbs and insulated leads with fitted ends for the kit's series activity. The adult wires with power removed and keeps both sockets in the single loop. Check the wiring, seat both bulbs and insert one intact 1.5 V AA only briefly. Continue with the live comparison only when both lamps visibly light in A. Some matched bulbs may be too dim to see at this source voltage. Keep the paper result when that happens. Do not add a cell, link the supply poles directly or use a wall outlet. The adult removes the AA before touching the bulbs, lets the bulbs cool before moving them, and keeps the cell and bulbs away from children. Stop for heating or damage. Record the light separately from the finger's path.

Allow about 30 minutes: 15 for the paper path, 5 for the three traces and 10 for the kit. Paper, pencil, ruler, scissors and a borrowed circuit set can be reused. A compatible cell already on hand keeps the material cost at CZK 0. An optional replacement at about CZK 20 is a planning estimate. No new purchase is required.

## 📐 Model

The [assembly](scripts/series_bulbs.py) fits a 5.00 × 1.44 cm representative AA and checks both socket positions in the [centimetre model](dimensions.yaml). The sockets are 7.60 cm apart. The checked contact gaps in left/right order are 0.00/0.00 cm, 1.50/0.00 cm and 0.00/1.50 cm. The two lifted positions measure when a base is clear of its socket. For a live trial, fully remove the chosen bulb with power off. The saved pose shows both lamps seated and the AA beside its empty holder, before the adult starts the live trial. The script also checks that lines and gaps of the paper path add up to 20 cm, with two or three bulbs, and that it fits on A4. Circuit topology follows the paper path. Electrical output, print and family trials are pending.

## 📚 Sources

- [Teach Engineering series activity](https://www.teachengineering.org/activities/cub_electricity_lesson05_activity1) removes each bulb in turn in a two-bulb circuit. The three traced paths make this comparison available without a kit.
- In the same activity, the bulbs grow dimmer as more bulbs are added in series. A paper path shows continuity even when the real lamps are too dim to see.[^6]
- [OpenStax on electric hazards](https://openstax.org/books/college-physics-2e/pages/20-6-electric-hazards-and-the-human-body) describes short circuits, their heat and how wet skin lowers resistance.[^8] Dry surfaces, classroom-rated equipment and disconnected power during adjustments are design choices of this lab. [Energizer E91 datasheet](https://data.energizer.com/pdfs/E91_Max_EU.pdf) supplies representative AA dimensions.[^7]

## 🔬 Checked science

- The same current flows through each part of a series circuit.[^1]
- A gap therefore stops the current everywhere at once, also in a bulb between plus and the gap. This follows from the same current in every part.[^1] The finger is only a model: current does not set off from plus and stop on arrival.
- Take one bulb out of a series circuit and the remaining bulb does not light.[^2]
- A string of Christmas lights wired in series can stop when one bulb goes out.[^3] The same page notes that many newer strings have extra wiring, so only a section goes out; the card names an old string.
- Two bulbs in series share the source voltage, so each glows dimmer than a single bulb would.[^4] This is the simplified model; the page gives the voltage division for resistors, and real lamps change resistance as they warm.
- A short circuit is a low-resistance path across a source, so the supply poles are never linked directly.[^5]

## 📝 Changelog

- **v3.1** — Clarify the table and step 4. Correct the English wording of the adult help and step 2.
- **v3.0** — Add a simpler start and a link to *Doll’s house lighting*. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Two bulbs in series* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Two bulbs in series* and update the supporting notes.
- **v1.1** — Add checked-science sources and reword the shared path reason and challenge wording.
- **v1.0** — Reuse shared 3D helpers for rounded electrical contacts, insulated leads and single-axis mesh measurements.
- **v1.0** — Introduce *Two bulbs in series* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^6]: Series Circuits activity, TeachEngineering. <https://www.teachengineering.org/activities/cub_electricity_lesson05_activity1>. "The bulbs all got dimmer." Fetched 2026-12-24.

[^8]: College Physics 2e, 20.6 Electric Hazards and the Human Body, OpenStax. <https://openstax.org/books/college-physics-2e/pages/20-6-electric-hazards-and-the-human-body>. "When wet, salts go into ion form, lowering the resistance significantly." Fetched 2026-12-24.

[^7]: Energizer E91 product datasheet. <https://data.energizer.com/pdfs/E91_Max_EU.pdf>. "Nominal Voltage: 1.5 volts"; the drawing gives a length of 49.50 to 50.50 mm and a diameter of 13.70 to 14.50 mm. Fetched 2026-12-24.

[^1]: College Physics 2e, 21.1 Resistors in Series and Parallel, OpenStax. <https://openstax.org/books/college-physics-2e/pages/21-1-resistors-in-series-and-parallel>. "The same current flows through each resistor in series." Fetched 2026-12-15.

[^2]: Series Circuits activity, TeachEngineering. <https://www.teachengineering.org/activities/cub_electricity_lesson05_activity1>. "What happens to the light bulb in the circuit? (Answer: The remaining light bulb does not light up.)" Fetched 2026-12-15.

[^3]: Series Circuits activity, TeachEngineering. <https://www.teachengineering.org/activities/cub_electricity_lesson05_activity1>. "if one light goes out on a strand of Christmas lights then half of the strand or the entire strand stops working" Fetched 2026-12-15.

[^4]: College Physics 2e, 21.1 Resistors in Series and Parallel, OpenStax. <https://openstax.org/books/college-physics-2e/pages/21-1-resistors-in-series-and-parallel>. "Individual resistors in series do not get the total source voltage, but divide it." Fetched 2026-12-15.

[^5]: College Physics 2e, 20.6 Electric Hazards and the Human Body, OpenStax. <https://openstax.org/books/college-physics-2e/pages/20-6-electric-hazards-and-the-human-body>. "A short circuit is an undesired low-resistance path across a voltage source." Fetched 2026-12-15.
