# 🧲 Carriages without a coupling

Which pairs of poles make the free carriage roll closer or farther away? The [magnetic maze](../magnetic-maze/README.md) uses a magnet to steer a steel clip. This trial uses interactions between two magnets to move a carriage.

## 🧪 Family trial

Use two matching free-rolling flat toy carriages, or unpowered toy cars with flat roofs, without magnets of their own, about 7 cm long and shorter than the magnets. Borrow two large, weak, fully enclosed classroom bar magnets about 8 cm long with the poles marked at their ends. Tape each case lengthwise across its middle with an 8 cm strip so that both ends stick out equally past the carriage. A turned carriage then keeps the same gap and nothing has to be taped again. Keep tape off the wheels and leave the pole marks visible. If the magnet is shorter than the carriage, tape it with one end past the edge and tape it again, turned round, for the other pairs.

Use a hard, level indoor floor on which a single carriage stays put. The child names a station on a short piece of tape and sticks it to the floor. An adult holds the first carriage beside it. The child lays a plastic ruler against both magnets, sets a 1 cm gap, removes the ruler, writes a guess and releases the second carriage without a push. Record closer, away or still. Start with N–S. Turn the second carriage for N–N, then turn both for S–S. Set the same gap before every run. If a carriage stays still, check for tape on a wheel, then repeat all three pairs from 5 mm. Wheel drag can mask movement even though the poles exert a force.

## 🧑 Safety and supplies

An adult supervises, checks the cases and tape, and holds the fixed carriage. Use the activity only with large, weak, child-appropriate sealed magnets. Keep fingers clear of the closing gap. Stop if a case is damaged or any part comes loose. Keep the magnets out of mouths and away from younger children. Seek immediate medical care for suspected magnet ingestion. See [Health Canada magnet safety](https://www.canada.ca/en/health-canada/services/toy-safety/magnets.html). Allow CZK 0–10 for tape with existing or borrowed toys and magnets. Age, duration and cost are estimates.

## 📐 Geometry

The [model](scripts/magnetic_train.py) checked all three configurations at a 1.00 cm gap. Each 8 cm case projects 0.35 cm past both ends of its 7.3 cm deck, so a carriage turned by half a turn keeps the gap. The eight wheels contact the floor and have 0.18 cm side clearance from the decks. The illustration shows the N–N starting position. The model establishes fit and alignment. The free carriage’s movement, print output and use by a child need family trials.

## 🔬 Checked science

- Like magnetic poles push apart and unlike poles pull together, so the free carriage approaches at N–S and moves away at N–N and S–S.[^1] Whether it visibly rolls also depends on wheel drag and the gap.
- The N end of a compass needle is pulled towards the S pole of another magnet. The source gives the same cause for Earth, whose magnetic pole near the geographic North Pole is a south magnetic pole.[^3]
- Swallowed magnets are dangerous and need immediate medical care.[^2] Health Canada warns about small, powerful magnets. The card uses only large, weak, enclosed ones.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Magnetic north*. Redraw the illustrations in the shared style. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Uncoupled carriages* and revise the trial instructions.
- **v1.2** — Add magnet safety sources and reword the carriage setup and pole-pair steps.
- **v1.1** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Carriages without a coupling* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: College Physics 2e, 22.1 Magnets, OpenStax. <https://openstax.org/books/college-physics-2e/pages/22-1-magnets>. "It is a universal characteristic of all magnets that like poles repel and unlike poles attract." Fetched 2026-12-24.

[^3]: College Physics 2e, 22.1 Magnets, OpenStax. <https://openstax.org/books/college-physics-2e/pages/22-1-magnets>. "That is why the north pole of your compass is attracted toward the geographic north pole of Earth". Fetched 2026-12-24.

[^2]: Magnets, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/magnets.html>. "Seek immediate medical attention if someone swallows, or is suspected of swallowing, one or more magnets." Fetched 2026-12-24.
