# 💡 A bulb circuit

When does a bulb light? Compare a gap on either side of one lamp with the complete loop. The crossed circle on the paper diagram represents the bulb.

## 🧪 Family trial

1. On a dry indoor table, draw the three circuits: gap on the right, no gap, gap on the left. Each battery is 4 × 2 cm, each bulb 2 cm wide and 3 cm above it, each gap 1 cm. Predict light or no light in each. Trace from plus through the bulb to minus without jumping a gap. Record whether the trace reaches minus.
2. For an optional live demonstration, borrow a classroom kit with one protected AA holder, two insulated leads with fitted connectors and a 1.5 V incandescent bulb in a two-terminal socket. Check the kit instructions and age rating. Use paper alone if any parts are damaged or incompatible.
3. The child directs the adult and watches. The adult alone wires the empty holder, keeping loose connectors apart. Both leads stay on the holder. Connect the left lead to the socket, then both, then the right only. Keep an open end at least 1 cm from its contact. Keep the same cell, bulb and leads. Before each test check that neither lead bypasses the bulb. Never connect the poles directly or use a wall outlet.
4. For each arrangement the adult inserts one intact 1.5 V alkaline AA as marked, then removes it immediately before any further changes. Stop on heating or damage. Keep the cell and bulb away from children. The child draws rays around the bulb that lit. Without a kit, the rays go to the drawing where the pencil reached minus. If a complete circuit stays dark, stop and have the adult check the unpowered kit against its manual.

A continuous drawing predicts a possible current path. It cannot establish battery condition, contact quality or brightness. The estimated 25 minutes includes about 10 for drawing, 5 for tracing and 10 for the kit. Reusing a leaflet and pencil can cost CZK 0. Allow roughly CZK 20 for an optional cell with borrowed equipment. These are planning estimates, with no purchase required or local price verified.

## 📐 Model

The [Blender assembly](scripts/bulb_circuit.py) uses [representative sizes](dimensions.yaml) in centimetres. The 5.00 cm cell, 1.44 cm in diameter, sits against the tray and touches each contact inside the 6.00 cm holder. The socket terminals are 4.00 cm apart centre to centre. The model check measured left and right gaps of 0 and 1.25 cm, 0 and 0 cm, then 1.25 and 0 cm in card order. Only the metal tips move for the gap checks. The cell is checked in its seat and then laid on the table, so the saved scene shows both leads connected to an empty holder and an unlit bulb. The gap size is illustrative. Electrical performance and family trials remain unverified.

## 📚 Sources

- [Georgia State University, Figure 21–2](https://physics.gsu.edu/hsu/LCh21.pdf#page=4) shows how a switch opens and closes a torch circuit. This card uses a break on either side of the bulb and adds a paper alternative.
- [Energizer battery care](https://oem.energizer.com/english/dos-donts/) covers correct polarity, keeping batteries away from children and heating from short circuits.[^bulb-care] The [E91 datasheet](https://data.energizer.com/pdfs/E91_Max_EU.pdf) gives the nominal voltage and size range used for the model.[^bulb-cell]

## 🔬 Checked science

- In this single loop, a break anywhere stops the current and the bulb stays dark. The pencil may travel up to the gap, but no charge flows in the open circuit. A torch switch opens that kind of circuit.[^bulb-path]
- A short circuit can heat a wire or battery.[^bulb-heat] As a precaution, the adult uses the 1.5 V kit briefly for each configuration and stops on heating.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Clothes peg switch*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *A bulb circuit* and revise the trial instructions.
- **v1.1** — Separate pencil continuity from an adult’s optional bulb test, keep the opening model neutral and update the circuit and heating sources.
- **v1.0** — Reuse shared 3D helpers for length checks and single-axis mesh measurements.
- **v1.0** — Introduce *A bulb circuit* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^bulb-care]: Dos and don'ts, Energizer. <https://oem.energizer.com/english/dos-donts/>. "Follow the symbols showing the correct way to position the positive (+) and negative (-) ends of the batteries." Fetched 2026-12-24.

[^bulb-cell]: Energizer E91 datasheet. <https://data.energizer.com/pdfs/E91_Max_EU.pdf>. "Nominal Voltage: 1.5 volts". Fetched 2026-12-24.

[^bulb-path]: The flashlight: A simple electrical circuit, Figure 21–2, Georgia State University. <https://physics.gsu.edu/hsu/LCh21.pdf#page=4>. "When the switch is in the open position the circuit is “broken,” and no charge can flow." Fetched 2026-12-24.

[^bulb-heat]: Physics Experiments That You Can Do at Home, Build an Electromagnet, University of Wisconsin–Madison. <https://sprott.physics.wisc.edu/wop/HomeExperiments/>. "Connecting a wire straight across a battery is a short circuit. The battery and wire can get hot quickly" Fetched 2026-12-20.
