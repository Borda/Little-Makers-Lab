# 🔩 Travelling nut

A marked nut advances along the same stationary bolt. Predict and read the travel at 2, 5 and 10 full turns. Keep the same edge, zero mark and direction. The repeated positions distinguish linear advance along a thread from the alternating stroke in [Piston and crank](../piston-crank/README.md).

## 📚 Sources and trial design

- On a single-start screw, one revolution advances by one thread pitch. We hold the bolt still and turn the nut to make that relationship visible. [Screw Threads](https://engineeringstatics.org/Chapter_09-screw-friction.html)
- Use a blunt, burr-free bolt with a matching nut. An adult seats the bolt head in clay on a stable indoor table. Keep the small parts away from younger siblings. Stop if the parts bind or the bolt moves. [CPSC small-part and choking guidance](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs)
- Reuse the hardware, marker and ruler. The clay and paper cost an estimated CZK 0–10 from household supplies. If the matching fastener is unavailable, borrow one. Prices and household availability have not been checked.

## 📐 Geometry and proof

`make model moving-nut` measured 5 cm of available thread and 0, 3, 7.5 and 15 mm of axial travel at 0, 2, 5 and 10 turns. The model establishes travel clearance and placement. Physical handling, thread fit of borrowed hardware, reading repeatability and child/print trials remain open.

## 🔬 Checked science

- Each full turn moves the nut along the bolt by the same distance, the lead.[^1] The source speaks of the screw travelling relative to its nut. Holding the bolt still and turning the nut gives the same relative travel. A single-start thread is assumed, and the lab's geometry model gives 1.5 mm per turn, not from the source.
- A bottle cap travels along its thread the same way: unable to verify. No allowed source on cap threads was found in the pages read. Listed for the family.
- Small parts such as a nut are a choking hazard for young children.[^2] The source is about labelling toys. It supports the card's advice to keep small parts away from younger children.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Travelling nut* and revise the trial heading.
- **v1.1** — Replace inaccessible sources for *Travelling nut* and update the supporting notes.
- **v1.1** — Add a bottle-cap note, an adult-measured travel step and checked-science sources.
- **v1.0** — Introduce *Travelling nut* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.1.4 Screw Threads, Engineering Statics: Open and Interactive, LibreTexts. <https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Engineering_Statics%3A_Open_and_Interactive_(Baker_and_Haynes)/09%3A_Friction/9.01%3A_Friction/9.1.04%3A_Screw_Threads>. "The mechanical advantage of a screw depends on its lead, which is the linear distance the screw travels in one revolution." Fetched 2026-12-15.

[^2]: Small Parts and Choking Hazard Labeling FAQs, US Consumer Product Safety Commission. <https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs>. "those children could choke on the small part, balloon pieces, small ball, or marble." Fetched 2026-12-15.
