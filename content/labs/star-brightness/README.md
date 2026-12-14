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

The [Smithsonian Science Education Center’s flashlight exploration](https://ssec.si.edu/sites/default/files/images/How%20to%20Win%20Flashlight%20Tag-.pdf) suggests viewing a spot on a surface from 15 cm. This version adds two shorter distances and a width comparison. Follow the [Hirshhorn Museum’s safety guidance](https://hirshhorn.si.edu/explore/mini-art-lesson-illumination-station/). Keep the torch pointed at the paper, never into eyes. An adult checks the battery cover and switches off at any discomfort.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Star brightness* with Czech and English instructions, printable illustrations and a 3D assembly model.
