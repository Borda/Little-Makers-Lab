# 🔦 Star brightness

## 🧪 Family trial

Ask which height makes the brightest spot. Work indoors at a table with dim, steady lighting. Use the same matte white sheet and a low, steady, diffuse beam throughout. A clean one-litre milk carton is the measuring station, so the child needs no helper to hold a ruler.

1. Lay the carton down and draw lines 5, 10 and 15 cm from its base with a permanent marker. Pencil does not write on the coated card. Add the numbers.
2. Put a dot in the middle of the sheet and write the guess in a corner. Stand the carton against the right edge with the numbers facing the child. The sheet may lie either way.
3. Hold the torch in one hand, with its lens above the dot and level with a line. Look from the height of that line. Shine straight down and mark both edges of the spot with the other hand. Use the same judgement about where the light ends every time.
4. Switch off, measure between the two fresh marks and write the width in the table. Repeat at the other lines. The marks of a wider spot lie outside the earlier ones.
5. Shine from all three heights again in quick succession and rank the brightness next to the dot, allowing ties. Compare the ranking with the guess.

If you cannot see an edge, record that observation. If the light spills off the paper, start all three trials again with a more suitable borrowed torch. For the extra challenge, add a line at 12 cm, predict the width and check it.

Allow about 15 minutes: 3 for the carton, 2 for each height and 5 for the ranking and the table. Estimated additional cost is CZK 0 with a spare sheet, an empty carton and an existing or borrowed pencil, marker, ruler and AA torch with batteries. No purchases, print trial or family trials have been recorded.

## 📐 Geometry

The [model](scripts/star_brightness.py) uses the [dimensions](dimensions.yaml) to stand a 7 × 7 cm carton against the longer edge of a flat 21 × 29.7 cm sheet. Its near side is 10.5 cm from the dot. This is the tighter case. Against a shorter edge the carton stands 14.85 cm from the dot, and the nearest paper edge is still 10.5 cm away. The studio shows the station before the test, with the torch resting on the table and switched off. The torch is 10 cm long with a head 6.4 cm wide. A 48° beam that leaves the whole lens gives a clearance check for each height.

| Lens height (cm) | Illustrative patch width (cm) | Minimum clearance to carton or paper edge (cm) |
| ---------------: | ----------------------------: | ---------------------------------------------: |
|                5 |                          9.89 |                                           5.55 |
|               10 |                         14.34 |                                           3.33 |
|               15 |                         18.80 |                                           1.10 |
|               12 |                         16.13 |                                           2.44 |

All four placements passed. The beam angle is a design choice. Real optics, ambient light and the observer affect the perceived edge and brightness. The picture beside the explanation shows the same eight rays falling on two squares or on four. It is a scheme, not a measurement. Physical measurements and child usability remain open.

## 💡 Science and precautions

The comparison keeps one source and changes its distance. A torch directs light into a beam, and we see reflected light from paper. These observations cannot establish an inverse-square relationship or tell us how far away two different stars are.

Keep the torch pointed at the paper, never into eyes. An adult checks the battery cover and switches off at any discomfort.

## 🔬 Checked science

- Light from a source spreads over a bigger area as the distance grows, so each part of that area gets less light.[^1] This holds for a point source (inverse-square law). A torch beam is not a point source, so the card measures widths and does not check the 1/4 rule.
- A star looks dimmer when it is farther away.[^2] Real stars also differ in true brightness, so a close dim star can outshine a far bright one.
- Never shine a torch into eyes.[^3]
- Batteries other than button cells are also a swallowing hazard for young children, so the torch cover must stay closed.[^4] The source names AAA cells and is written for parents. Checking the torch cover is a design precaution that follows from it.

## 📝 Changelog

- **v3.1** — Clarify step 2.
- **v3.0** — Add a simpler start and a link to *Planet hunt*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Star brightness* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Star brightness* and update the supporting notes.
- **v1.1** — Add checked-science sources on light spread and reword the brightness reason.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Star brightness* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Astronomy 1 Fall 2019 Lecture 9, UC Santa Barbara Department of Physics. <https://web.physics.ucsb.edu/~astro/f2019/f2019_lecture9.pdf>. "Radiation from a light source illuminates an area that increases as the square of the distance from the source." Fetched 2026-12-15.

[^2]: Sun As A Star: Science Learning Activities for Afterschool, NASA. <https://science.nasa.gov/wp-content/uploads/2023/09/Sun_as_a_Star-_Afterschool_Learning_Activities.pdf>. "how bright a star appears to be also depends on how far away from us it is." Fetched 2026-12-15.

[^3]: Light, lighting and screens, Swiss Federal Office of Public Health. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "Never aim the beam of an LED flashlight at the eyes of another person or animal." Fetched 2026-12-15.

[^4]: How Much Do You Know About Button Battery Safety?, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/buttonbattery.pdf>. "Other sizes, such as AAA batteries, are also an ingestion hazard and should be kept out of reach of young children." Fetched 2026-12-15.
