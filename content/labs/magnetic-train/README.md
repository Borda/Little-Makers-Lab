# 🧲 Carriages without a coupling

Which pairs of poles make the free carriage roll closer or farther away? The [magnetic maze](../magnetic-maze/README.md) uses a magnet to steer a steel clip. This trial uses interactions between two magnets to move a carriage.

## 🧪 Family trial

Use two matching free-rolling toy carriages or unpowered toy cars with flat decks and no built-in magnets. Borrow two large, weak, fully enclosed classroom bar magnets with opposite poles marked at their short ends. Tape each case securely along its deck with its facing end slightly beyond the deck edge. Keep tape off the wheels and leave the pole marks visible. Use a hard, level indoor floor. Check that the free carriage stays put before bringing the other magnet up to it.

Set the two cases in line at the same height with a 1 cm gap between their ends. An adult holds the first carriage still. Predict what will happen, then release the other without a push. Record closer, away or still from its first visible movement. Retape the reversed cases to the same places on the same carriages to try N–S, N–N and S–S. Reset the wheels on the same line and start with the same gap. If all trials stay still, check for dragging wheels or loose tape. A separate set can use a smaller gap, held constant across all three pairs. Wheel drag can mask movement even though the poles exert a force.

Like poles repel and unlike poles attract. Whether the free carriage visibly rolls depends on the wagon and setup. See [OpenStax on magnets](https://openstax.org/books/college-physics-2e/pages/22-1-magnets).

## 🧑 Safety and supplies

An adult supervises, checks the cases and tape, and holds the fixed carriage. Use the activity only with large, weak, child-appropriate sealed magnets. Keep fingers clear of the closing gap. Stop if a case is damaged or any part comes loose. Keep the magnets out of mouths and away from younger children. Seek immediate medical care for suspected magnet ingestion. See [Health Canada magnet safety](https://www.canada.ca/en/health-canada/services/toy-safety/magnets.html). Allow CZK 0–10 for tape with existing or borrowed toys and magnets. Age, duration and cost are estimates.

## 📐 Geometry

The [model](scripts/magnetic_train.py) checked all three configurations at a 1.00 cm gap. Each 6 cm case projects 0.35 cm past the facing end of its 8 cm deck. The eight wheels contact the floor and have 0.18 cm side clearance from the decks. The illustration shows the initial N–N setup. The model establishes fit and alignment. The free carriage’s movement, print output and use by a child need family trials.

## 📝 Changelog

- **v1.1** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Carriages without a coupling* with Czech and English instructions, printable illustrations and a 3D assembly model.
