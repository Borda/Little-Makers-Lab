# 🔦 Changing the size of a shadow

## 🧸 Family trial

Stand a stable table against the wall and tape A4 landscape to the wall so its lower edge touches the table. An adult tapes the torch down with its lens 60 cm from the sheet and aims it at the middle. Mark 50, 40 and 30 cm from the lens on strips of tape. Start with a standing figure no more than 8 cm tall and 6 cm wide, its wide side facing the paper at 50 cm. Trace its outline from beside the table in dim light, turn the light on and measure the widest part horizontally. Repeat at 40 and 30 cm. Keep the same figure, orientation and room lighting. When the edge is soft, trace the dark middle every time.

The full activity suits ages 7–12 because the child measures the distances and the outlines. The adult only aims and tapes the torch. A younger child can choose an outline and slide the figure until the shadow fits.

A torch with one LED gives the sharpest edge. A wide reflector or lens acts as a larger light source, so the edge gets softer as the figure moves closer.

Allow 20 minutes. Estimated additional cost is CZK 0–10 with reused paper if available and a household figure, torch and tape measure. No purchases recorded. An existing building block can replace the figure.

## 📐 Geometry

The [model](scripts/growing_shadow.py) projects the vertices of a 6 cm wide and 1 cm thick wooden bear onto the [dimensioned](dimensions.yaml) A4 sheet. It checks clearance between the figure, lens and paper, keeps the widest part of each shadow above the table and records the modelled shadow width at each distance. The scene shows the first setting with the figure at 50 cm. At 50, 40 and 30 cm it measures widths of 7.26, 9.10 and 12.19 cm, with the top of each shadow 9.18, 10.89 and 13.77 cm above the table. The second move therefore widens the shadow more than the first. In the straight-ray model the shadow is twice as wide as the figure about halfway, near 30 cm. Real penumbra, beam coverage and ease of tracing depend on the torch and room lighting.

## 💡 Sources and precautions

Science Buddies’ shadow-size activity inspired the comparison. The [OpenStax ray model](https://openstax.org/books/college-physics/pages/25-1-the-ray-aspect-of-light) treats light as travelling in straight lines. This version fixes the light and paper and compares three traced widths against the first outline.

Use a normal visible-light household torch. The adult tapes the torch down and checks where the light falls. The child never looks into the lens. Stop if dazzled or if the setup moves, and turn on the room lights before moving around. [Swiss Federal Office of Public Health guidance on LED torches](https://www.bag.admin.ch/en/light-lighting-and-screens).

## 🔬 Checked science

- Light is modelled as travelling in straight lines called rays, so an object blocks a fan of them and leaves a shadow.[^1] The straight-ray model ignores the soft edge (penumbra) a real torch makes, which the trial notes already mention.
- With the torch and screen fixed, moving the figure closer to the torch makes its shadow larger.[^3] The widths of 7.26, 9.10 and 12.19 cm at distances of 50, 40 and 30 cm come from this lab's own model.
- Aim the torch only at the sheet and stop if anyone is dazzled.[^2] The source gives no limit for an AA torch; the wording is a design choice.

## 📝 Changelog

- **v3.1** — Bring the build closer in the opening picture.
- **v3.0** — Add a simpler start and a link to *Indoor pinhole camera*. Set the suggested age to 7–12 instead of 5–12. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add a shadow game and compare widths at marked distances.
- Source the relationship between torch distance and shadow width.
- **v1.2** — Replace inaccessible sources for *Changing the size of a shadow* and update the supporting notes.
- **v1.2** — Add a walkthrough drawing and rewrite the measuring step and reason text.
- **v1.1** — Shorten the English title and copy to fit the printable layout.
- **v1.0** — Introduce *Changing the size of a shadow* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 25.1 The Ray Aspect of Light, College Physics, OpenStax. <https://openstax.org/books/college-physics/pages/25-1-the-ray-aspect-of-light>. "In all of these cases, light is modeled as traveling in straight lines called rays." Fetched 2026-12-15.

[^3]: BEAM Away the Shadows, University of California, Berkeley, PDF p. 5. <https://beam.berkeley.edu/lessons_archive/BEAM_away_the_shadows.pdf#page=5>. "the closer an object is to a light source, the larger the shadow" Fetched 2026-12-16.

[^2]: Light, lighting and screens, Federal Office of Public Health FOPH (Switzerland). <https://www.bag.admin.ch/en/light-lighting-and-screens>. "Since blue light poses a risk to the retina of the eye above a certain intensity and irradiation time" Fetched 2026-12-15.
