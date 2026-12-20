# 🔦 Changing the size of a shadow

## 🧸 Family trial

Tape A4 landscape against the wall at a stable indoor table. Keep the lens 60 cm from the wall and the beam aimed at the paper throughout. Start with a standing figure no more than 8 cm tall and 6 cm wide, facing the paper at 50 cm from the lens. Trace its outline, then trace at 40 and 30 cm. Keep the same figure, orientation and room lighting. Use the same edge of any soft shadow for each trace and measure the widest part horizontally.

Allow 20 minutes. Estimated additional cost is CZK 0–10 with reused paper if available and a household figure, torch and tape measure. No purchases recorded. An existing building block can replace the figure.

## 📐 Geometry

The [model](scripts/growing_shadow.py) projects the vertices of a 6 cm wide flat fir-tree figure onto the [dimensioned](dimensions.yaml) A4 sheet. It checks clearance between the figure, lens and paper and records the modelled shadow width at each distance. The model shows the middle setting. At 50, 40 and 30 cm it measures widths of 7.21, 9.02 and 12.04 cm, with the top of each shadow 9.13, 10.82 and 13.64 cm above the table. Real penumbra, beam coverage and ease of tracing depend on the torch and room lighting.

## 💡 Sources and precautions

Science Buddies’ shadow-size activity inspired the comparison. The [OpenStax ray model](https://openstax.org/books/college-physics/pages/25-1-the-ray-aspect-of-light) treats light as travelling in straight lines. This version fixes the light and paper and compares three traced widths against the first outline.

Use a normal visible-light household torch. The adult braces the torch and checks where the light falls. Stop if dazzled or if the setup moves, and turn on the room lights before moving around. [Swiss Federal Office of Public Health guidance on LED torches](https://www.bag.admin.ch/en/light-lighting-and-screens).

## 🔬 Checked science

- Light is modelled as travelling in straight lines called rays, so an object blocks a fan of them and leaves a shadow.[^1] The straight-ray model ignores the soft edge (penumbra) a real torch makes, which the trial notes already mention.
- With the torch and screen fixed, moving the figure closer to the torch makes its shadow larger.[^3] The widths of 7.21, 9.02 and 12.04 cm at distances of 50, 40 and 30 cm come from this lab's own model.
- Aim the torch only at the sheet and stop if anyone is dazzled.[^2] The source gives no limit for an AA torch; the wording is a design choice.

## 📝 Changelog

- **v2.0** — Add a shadow game and compare widths at marked distances.
- Source the relationship between torch distance and shadow width.
- **v1.2** — Replace inaccessible sources for *Changing the size of a shadow* and update the supporting notes.
- **v1.2** — Add a walkthrough drawing and rewrite the measuring step and reason text.
- **v1.1** — Shorten the English title and copy to fit the printable layout.
- **v1.0** — Introduce *Changing the size of a shadow* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 25.1 The Ray Aspect of Light, College Physics, OpenStax. <https://openstax.org/books/college-physics/pages/25-1-the-ray-aspect-of-light>. "In all of these cases, light is modeled as traveling in straight lines called rays." Fetched 2026-12-15.

[^3]: BEAM Away the Shadows, University of California, Berkeley, PDF p. 5. <https://beam.berkeley.edu/lessons_archive/BEAM_away_the_shadows.pdf#page=5>. "the closer an object is to a light source, the larger the shadow" Fetched 2026-12-16.

[^2]: Light, lighting and screens, Federal Office of Public Health FOPH (Switzerland). <https://www.bag.admin.ch/en/light-lighting-and-screens>. "Since blue light poses a risk to the retina of the eye above a certain intensity and irradiation time" Fetched 2026-12-15.
