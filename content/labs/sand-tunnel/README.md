# 🏖️ Tunnel under sand

Will the entrance stay round when the cardboard lining slides out? The child draws the same entrance twice in each trial. The first sketch captures its supported shape. The second shows what remains five seconds after removal.

## 🧪 Family trial

Use a level indoor table. An adult checks the sand and helps set out the tray. Measure one 250 ml cup of clean, slightly damp play sand. Stop if it gives off dust. Wash hands after play.

1. Ask for a prediction. Lay a dry tube lengthwise on the tray with 10 cm clear towards the child. Build the mound around the tube so the sand stays out of the bore. Leave 2 cm exposed at each end and pat a 1 cm layer over the top.
2. Sketch the entrance straight on. Slide the tube slowly along the tray and move it aside. Sketch the view again after five seconds, even if the opening disappears.
3. Rebuild twice with the same sand and a fresh matching dry tube. Keep the cover, packing, pull direction, speed and observation time as similar as possible. Compare all three pairs. A sticking tube can drag sand with it. Record this separately.

Allow about 20 minutes for ages 7–12. For a younger observer, trace the outline in the air. With reclaimed clean cardboard tubes, play sand already on hand and borrowed household tools, estimated extra spending is CZK 0. No purchase prices or family timings have been recorded.

## 📐 Geometry

The [model](scripts/sand_tunnel.py) uses the same [dimensions](dimensions.yaml) for all three starts. Running `make model sand-tunnel` verified contact with the tray, a 4 cm outer diameter, a 10 cm tube, 1 cm of cover and two 2 cm exposed ends. The 6 cm bank fits across a 24 × 20 cm tray with its 16 cm base running across the short side. An 8 cm slide brings the rear end level with the front of the bank, leaving 2 cm of tray for further travel.

The illustrative trapezoidal bank is 5 cm tall with a 5.7 cm crest. Subtracting the cylindrical bore leaves about 250 cm³ of packed sand. The slopes can vary with packing and moisture. The model checks fit only. Sand behaviour, the ease of withdrawal, printing and child trials remain unverified.

## 💡 Sources

- [Pakpour and colleagues, How to construct the perfect sandcastle](https://www.nature.com/articles/srep00549) explains how tiny water bridges between grains give moist sand stiffness. The tunnel test adapts this idea to a removable support. It does not measure moisture or predict a collapse.
- [Arizona Department of Health Services guidance on dust](https://www.azdhs.gov/documents/preparedness/epidemiology-disease-control/environmental-toxicology/adhs-dust-2025.pdf) informs the choice of clean sand and the stop rule. [New York State Department of Health](https://www.health.ny.gov/prevention/nutrition/resources/cleansafety.htm) recommends handwashing after sand play.

## 📝 Changelog

- **v1.0** — Introduce *Tunnel under sand* with Czech and English instructions, printable illustrations and a 3D assembly model.
