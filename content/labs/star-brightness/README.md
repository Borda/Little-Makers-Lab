# 🔦 Star brightness

## 🧪 Family trial

Ask whether raising the torch will make the centre of its spot look brighter. Work indoors at a table with dim, steady lighting. Use the same matte white sheet and a low, steady, diffuse beam throughout. Aim vertically at the centre dot and view the paper from one seat. A helper holds a ruler upright with its zero at the paper surface, outside the spot. Measure to the front of the lens.

1. Try 5, 10 and 15 cm. At each height, compare the light next to the dot and mark the left and right edges of the same bright patch. Use the same judgement about where it fades every time. Switch off and measure between the two fresh marks in centimetres.
2. Rank the three centres from brightest to dimmest, allowing ties. If you cannot see a boundary, record that observation. If the light spills off the paper, start all three trials again with a more suitable borrowed torch.
3. Compare the ranking with the prediction. For the extra challenge, predict and check the width at 12 cm.

Allow about 15 minutes. Estimated additional cost is CZK 0 with a spare sheet and an existing or borrowed pencil, ruler and AA torch with batteries. No purchases, print trial or family trials have been recorded.

## 📐 Geometry

The [model](scripts/star_brightness.py) uses the [dimensions](dimensions.yaml) to position a handheld torch over a flat 29.7 × 21 cm sheet. The upright 20 cm ruler begins at the paper surface, with its nearer edge 9.5 cm from the dot. The studio shows the 10 cm trial without hands. The outer edge of a 48° cone gives a clearance check for the drawing.

| Lens height (cm) | Illustrative cone width (cm) | Minimum clearance to ruler or paper edge (cm) |
| ---------------: | ---------------------------: | --------------------------------------------: |
|                5 |                         4.45 |                                          7.27 |
|               10 |                         8.90 |                                          5.05 |
|               15 |                        13.36 |                                          2.82 |
|               12 |                        10.69 |                                          4.16 |

All four mesh placements passed. The beam angle is a design choice. Real optics, ambient light and the observer affect the perceived edge and brightness. The drawing shows one possible pattern. Physical measurements and child usability remain open.

## 💡 Science and precautions

[UC Santa Barbara’s astronomy notes](https://web.physics.ucsb.edu/~astro/f2019/f2019_lecture9.pdf) explain how light from a given star spreads over a larger area with distance. [NASA’s Hubble glossary](https://science.nasa.gov/mission/hubble/multimedia/hubble-glossary/) distinguishes apparent brightness from brightness at a standard distance. The comparison here keeps one source and changes its distance. A torch directs light into a beam, and we see reflected light from paper. These observations cannot establish an inverse-square relationship or tell us how far away two different stars are.

The [Smithsonian Science Education Center’s flashlight exploration](https://ssec.si.edu/sites/default/files/images/How%20to%20Win%20Flashlight%20Tag-.pdf) suggests viewing a spot on a surface from 15 cm. This version adds two shorter distances and a width comparison. Keep the torch pointed at the paper, never into eyes. An adult checks the battery cover and switches off at any discomfort.

## 🔬 Checked science

- Light from a source spreads over a bigger area as the distance grows, so each part of that area gets less light.[^1] This holds for a point source (inverse-square law). A torch beam is not a point source, so the card measures widths and does not check the 1/4 rule.
- A star looks dimmer when it is farther away.[^2] Real stars also differ in true brightness, so a close dim star can outshine a far bright one.
- Never shine a torch into eyes.[^3]
- Batteries other than button cells are also a swallowing hazard for young children, so the torch cover must stay closed.[^4] The source names AAA cells and is written for parents. Checking the torch cover is a design precaution that follows from it.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Star brightness* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Star brightness* and update the supporting notes.
- **v1.1** — Add checked-science sources on light spread and reword the brightness reason.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Star brightness* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Astronomy 1 Fall 2019 Lecture 9, UC Santa Barbara Department of Physics. <https://web.physics.ucsb.edu/~astro/f2019/f2019_lecture9.pdf>. "Radiation from a light source illuminates an area that increases as the square of the distance from the source." Fetched 2026-12-15.

[^2]: Sun As A Star: Science Learning Activities for Afterschool, NASA. <https://science.nasa.gov/wp-content/uploads/2023/09/Sun_as_a_Star-_Afterschool_Learning_Activities.pdf>. "how bright a star appears to be also depends on how far away from us it is." Fetched 2026-12-15.

[^3]: Light, lighting and screens, Swiss Federal Office of Public Health. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "Never aim the beam of an LED flashlight at the eyes of another person or animal." Fetched 2026-12-15.

[^4]: How Much Do You Know About Button Battery Safety?, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/buttonbattery.pdf>. "Other sizes, such as AAA batteries, are also an ingestion hazard and should be kept out of reach of young children." Fetched 2026-12-15.
