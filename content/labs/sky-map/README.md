# 🌌 Night sky wheel

## 🧪 Family trial

Ask which group stays entirely visible through one full turn. Trace a plate about 20 cm across on A4 paper. Fold the cut circle in half twice and use the fold intersection as the pivot. Mark A, B and C on three different rays at 2, 4 and 7 cm. Add two dots to each group closer to the pivot so its labelled dot stays the outermost. Mark the groups with their letters. Keep the centre under one finger and have a helper hold a 20 × 8 cm card just above the paper with its straight edge 5 cm from the pivot. Turn the paper slowly on a clear table. Stop if it catches and reset the centre and card. Use the same card position for all three groups. Record whether even one dot in a group disappears at any time.

The wheel works indoors in any weather. Help with scissors as needed. Allow about 20 minutes and an estimated CZK 0–10 for one sheet and reused card. Borrow the plate, pencil, ruler and scissors. No purchases are recorded.

## 📐 Geometry

The [Blender model](scripts/sky_map.py) uses the [dimensions](dimensions.yaml) and measures maximum star-centre radii of 2, 4 and 7 cm inside a 10 cm wheel radius. The mask edge is 5 cm from the pivot. The 7 cm track intersects it during a full turn. The 2 and 4 cm tracks clear it. The model leaves 0.025 cm between bare paper and mask, illustrating the clearance provided by the person holding the card. Paper handling, print and family trials remain open.

## 💡 Science

Earth's spin makes stars appear to wheel around the north celestial pole, near Polaris. At a given observing latitude, stars on sufficiently small circles around the visible pole stay above the horizon. The paper edge idealizes the horizon locally. The dots are invented groups, and the wheel does not show real constellations, times or a specific latitude. See the [New Mexico State University account of the celestial sphere](https://astronomy.nmsu.edu/geas/lectures/lecture08/slide01.html) and the [University of Nevada, Las Vegas guide to a planisphere](https://www.physics.unlv.edu/~jeffery/course/c_astlab/sups/001_constellations_sup.html).

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for flat disc construction.
- **v1.0** — Introduce *Night sky wheel* with Czech and English instructions, printable illustrations and a 3D assembly model.
