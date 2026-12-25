# 🧭 Current and a compass

The child winds six turns of bell wire over a compass on a card square, leaves a gap for the needle and sends the current of one AA cell through a small bulb and the wire. The needle is drawn with the clips off, with the clips on and with the clips swapped.

## 🧪 Family trial

Use a dry indoor table. An adult strips 1 cm of insulation from both ends of the wire, joins the AA holder, the bulb and three clip leads and puts in the cell. The child cuts the square, winds the wire, aims the square along the resting needle and puts on the clips.

- The bulb always stays in the circuit. It limits the current, so the child may join the clips. Even when the red and the black clip touch, the current still runs through the bulb. Never connect the wire straight across the cell.
- Use one alkaline AA cell only and never a socket in the wall. Take the cell out after the test, or at once if anything warms or is damaged.
- Keep the cell, the bulb, scissors, phones and magnets at least 20 cm from the compass.
- Without coloured leads, mark the two free clips with red and black tape.

The compass, holder and bulb can be borrowed. Two metres of bell wire, a cell, a 1.5 V bulb and its socket are expected to stay within the CZK 50–200 budget. No purchases recorded. The same uncut wire, cell and holder serve in *Nail electromagnet*.

## 📐 Geometry

`make model current-compass` passed with the [centimetre dimensions](dimensions.yaml). The [model script](scripts/current_compass.py) lays the wire turn by turn and measures it.

| Measurement                             | Value (cm) |
| --------------------------------------- | ---------- |
| Clear gap between the two sets of turns | 1.01       |
| Width of the needle                     | 0.50       |
| Wire above the needle                   | 0.14       |
| Wire in six turns                       | 93.8       |
| Wire left for each tail                 | 53.1       |
| Compass to cell                         | 22.5       |

The first tail is measured as 45 cm on the card, so the second one keeps about 61 cm. The opening shows both tails partly coiled up.

The model does not calculate the current or the field. A rough estimate with B = μ₀I / 2πr, 0.2 A and wires about 1 cm above and below the needle gives several times 10 µT for six turns, comparable with the horizontal part of the Earth's field. The turn should therefore be easy to see, but the angle is not printed on the card.

## 🧪 Trial notes

No physical trial yet. To be checked:

- How far the needle turns with six turns and with three turns, using a common 1.5 V bulb.
- Whether the wire holds a round compass still on the square while a child of seven winds.
- Whether the crocodile clips are easy to open for a child of seven.

## 📚 Sources

- [OpenStax Physics, Magnetic Fields, Field Lines, and Force](https://openstax.org/books/physics/pages/20-1-magnetic-fields-field-lines-and-force) describes the deflected needle and the field round a wire.
- [OpenStax College Physics 2e, Torque on a Current Loop](https://openstax.org/books/college-physics-2e/pages/22-8-torque-on-a-current-loop-motors-and-meters) describes the motor.
- [Home Science Tools, Homemade galvanometer](https://www.homesciencetools.com/article/homemade-galvanometer/) is the design source for winding the wire round a compass and turning the current round.[^5] It is a craft source, not a science source. That build connects the wire straight to the cell. This lab adds the bulb, which limits the current.

## 🔬 Checked science

- A current in a wire deflects a compass needle.[^1]
- The needle is a magnet that lines up with the Earth's field while no current flows.[^6]
- The magnetic field of a current forms circles round the wire.[^2] Simplified model: these are the lines of a long straight wire. Near the needle, the parts of the turns above and below it push the same way.
- The direction of the field follows the direction of the current, so swapped clips turn the tip to the other side.[^3]
- In a motor, a magnetic field turns loops that carry a current.[^4] Simplified: in the motor the loops turn, and here the magnet turns.
- The distance of 20 cm, the single cell and the bulb in the circuit are design choices of this card.

## 📝 Changelog

- **v3.1** — Clarify the challenges. Correct the English wording of the adult help and the link to the next lab.
- **v3.0** — Add a simpler start and a link to *Nail electromagnet*. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Current and a compass* and revise the trial instructions.
- **v1.2** — Replace inaccessible sources for *Current and a compass* and update the supporting notes.
- **v1.2** — Add checked-science sources on magnetic fields around a current-carrying wire.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Current and a compass* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^5]: Galvanometer, Home Science Tools. <https://www.homesciencetools.com/article/homemade-galvanometer/>. "Wrap the wire tightly several times around the compass, leaving about eight inches of wire at each end." Fetched 2026-12-24.

[^1]: Physics, 20.1 Magnetic Fields, Field Lines, and Force, OpenStax. <https://openstax.org/books/physics/pages/20-1-magnetic-fields-field-lines-and-force>. "who found that a compass needle was deflected by a current-carrying wire." Fetched 2026-12-24.

[^6]: Physics, 20.1 Magnetic Fields, Field Lines, and Force, OpenStax. <https://openstax.org/books/physics/pages/20-1-magnetic-fields-field-lines-and-force>. "Its magnetic north pole is attracted to the magnet south pole of Earth’s internal magnet." Fetched 2026-12-24.

[^2]: Physics, 20.1 Magnetic Fields, Field Lines, and Force, OpenStax. <https://openstax.org/books/physics/pages/20-1-magnetic-fields-field-lines-and-force>. "The magnetic field lines form concentric circles around the wire." Fetched 2026-12-24.

[^3]: Physics, 20.1 Magnetic Fields, Field Lines, and Force, OpenStax. <https://openstax.org/books/physics/pages/20-1-magnetic-fields-field-lines-and-force>. "Point your right thumb in the direction of the current, and the magnetic field will be in the direction in which your fingers curl." Fetched 2026-12-24.

[^4]: College Physics 2e, 22.8 Torque on a Current Loop: Motors and Meters, OpenStax. <https://openstax.org/books/college-physics-2e/pages/22-8-torque-on-a-current-loop-motors-and-meters>. "When current is passed through the loops, the magnetic field exerts torque on the loops, which rotates a shaft." Fetched 2026-12-24.
