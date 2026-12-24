# 🧲 Paper clip chain

How many clips stay attached below the held top clip when the child pulls the chain away from a fixed magnet? The [magnet and clip lab](../magnet-layers/README.md) tests direct attraction through card. This experiment examines attraction from one steel clip to the next.

## 🧪 Family trial

A shoebox without its lid holds the magnet, so one child has both hands free. The child finds the face that pulls more, lays the box with its opening up and tapes the magnet to the middle of a longer wall with that face towards the inside. Lines 1 and 5 cm from the magnet are drawn on the bottom of the box. The box then stands with the magnet at the top and the lines on its back wall.

Hang up to three matching 3 cm steel clips end to end below the magnet. Keep the loops separate. If the third clip will not join, use two clips for every trial. If two cannot form a chain, record that observation and stop the gap comparison.

Predict first. Hold the top clip by its sides, clear of the joint below it, and pull it straight down until its top is level with a line. For the touching row, hold the clip without pulling. After 2 seconds count the clips below the held one. Rebuild the chain at the magnet before each row, with the same clip at the top. Read the lines from straight in front, because the clips hang about 2 cm before the back wall.

Every count from zero to two is a valid result. A clip can keep some magnetism for a while, so the chain may also hold away from the magnet. No family trial has yet shown whether the counts differ between the lines.

The tape lies between the case and the top clip. It is the same in every row, so it does not change the comparison.

## 🧑 Safety and supplies

An adult supervises, inspects the sealed case, keeps track of the clips, and stops if the case is damaged or any part comes loose. The child handles only the large weak magnet in its case, such as a classroom board magnet. Exclude small, loose and strong magnets. Keep the clips and magnet out of mouths and away from younger children. Seek immediate medical care for suspected magnet ingestion. Allow CZK 0 with a reused shoebox, reused clips and a borrowed suitable magnet. Any open box with the listed inner size will do. Age, duration and cost are estimates.

## 📐 Geometry

The [model](scripts/clip_chain.py) checks the [dimensions](dimensions.yaml) of the box as it stands, 28 cm wide, 18 cm high and 10 cm deep inside. Three 3 cm wires meet end to end below a taped case 1.65 cm high. The lowest clip hangs 7.33 cm above the floor of the box at touch, 6.33 cm at the 1 cm line and 2.33 cm at the 5 cm line. The clips hang 2.21 cm in front of the back wall, which leaves room for fingers. Each 15 cm strip of tape leaves 3.60 cm on the cardboard on both sides. The model does not simulate magnetism.

## 🔬 Checked science

- A magnet makes a steel clip near it into a magnet.[^1]
- That clip then pulls the next clip, and so on down the chain.[^2]
- A far magnet pulls less, so the chain breaks more easily.[^3] The source tests how far away a magnet can attract a paper clip.
- A steel door becomes magnetic at the magnet, so the magnet sticks to it.[^5] The source speaks of iron and steel in general.
- The chain may hold together away from the magnet.[^6]
- A swallowed magnet needs urgent medical help even without symptoms.[^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Uncoupled carriages*. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v2.0** — Add family play and discovery tasks to *Paper clip chain* and revise the trial instructions.

- **v1.1** — Cite Kentucky’s paper clip test for magnetic attraction over distance.

- **v1.1** — Add checked-science sources, a ruler zero point, and clarify the magnet and clip reason.

- **v1.0** — Introduce *Paper clip chain* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Induced Magnetism, curriculum unit 99.07.04, Yale–New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/1999/7/99.07.04/6>. "When a paper clip, or any small piece of iron or steel, is attracted to a magnet, the clip itself becomes a magnet." Fetched 2026-12-15.

[^2]: Induced Magnetism, curriculum unit 99.07.04, Yale–New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/1999/7/99.07.04/6>. "Each paper clip becomes a magnet and attracts other clips and becomes a magnet itself." Fetched 2026-12-15.

[^3]: Range of the Magnetic Force, University of Kentucky. <https://www.pa.uky.edu/sciworks/emmod/em/magnet2.htm>. "The magnetic force gets weaker with distance." Fetched 2026-12-15.

[^5]: Contagious Magnetism, University of Kentucky. <https://www.pa.uky.edu/sciworks/physicspettingzoo/ContagiousMagnetism.htm>. "Iron and steel stick to magnets because they become magnets, at least temporarily." Fetched 2026-12-24.

[^6]: Contagious Magnetism, University of Kentucky. <https://www.pa.uky.edu/sciworks/physicspettingzoo/ContagiousMagnetism.htm>. "Once you have built the chain, you can remove it and carry it around." Fetched 2026-12-24.

[^4]: Fresh warning on dangers of swallowing mini toy magnets, Cambridge University Hospitals NHS Foundation Trust. <https://www.cuh.nhs.uk/news/fresh-warning-on-dangers-of-swallowing-mini-toy-magnets/>. "If you think your child may have ingested magnets, seek urgent medical attention even if they are well, with no symptoms." Fetched 2026-12-15.
