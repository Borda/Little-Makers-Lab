# 🔭 Cardboard periscope

## 📬 Family trial

Cut two 28 × 4 cm strips from a recycled box. Mark a 4 × 4 cm square at each end of one strip and draw parallel rising diagonals. Use two intact flat plastic mirrors 6 × 5.6 cm across. For an optional contrast trial, use two smooth 6 × 5.6 cm pieces of card. Stretch an 8 × 8 cm square of kitchen foil over each, shinier side out. Fold the margins behind and tape them down. Retain protective frames. Line up the shorter edges with the diagonals, faces towards each other. Tape the backs to both side strips.

Tape a bold arrow to a wall 26 cm above a steady indoor table. Keep the eye 2 cm above the tabletop. Place the 20 cm high box close enough to hide the arrow. Try the unaided view, both reflectors and the top reflector covered with paper. Record the direction, a blur or no image. Remove the cover and check again. For a second demonstration have someone turn the arrow between guesses. A written message is an extra challenge.

Estimated additional cost is CZK 0–10 with reused packaging, paper, foil or intact household mirrors and existing tape and tools. Try borrowed compact mirrors if acrylic mirrors are unavailable. No purchase or test recorded.

## 📐 Geometry

The [model](scripts/box_periscope.py) checks the fitted mirror edges and [dimensions](dimensions.yaml), obstruction of a direct ray and the two reflections of a centre ray to the same eye. The 45° faces are 24.00 cm apart. The box rises 8.09 cm above the unaided ray at its front edge, while the upper ray clears it by 6.00 cm. A sheet over the upper mirror intercepts the ray. The arrow sits on a wall. The two routes share the same nominal face geometry. The minimum foil margin is 1 cm on each side before folding. The model tests the ideal ray and the fit. It cannot predict how clearly the foil will show the arrow. Mirror attachment, field of view at a real eye and the legibility of a message still need a family trial.

## 💡 Sources and precautions

The [Exploratorium periscope activity](https://annex.exploratorium.edu/science-explorer/periscope.html) uses two mirrors at 45°. This version uses open cardboard side rails and tests the device with and without a single covered mirror.

The adult cuts cardboard and secures intact mirrors. Use plastic mirrors when available. Stop if a mirror slips, chips or cracks. Keep the periscope indoors and aim at the message in ordinary room light. [Exploratorium's instructions for adult and child construction](https://annex.exploratorium.edu/science-explorer/periscope.html).

## 🔬 Checked science

- Light reflects away from a mirror at the same angle at which it hits it.[^1]
- In a periscope the light hits the top mirror at 45 degrees, bounces down to the second mirror and reflects into your eye.[^2] The card's rails and 24 cm gap are this lab's own geometry; the source builds a milk-carton version and notes a longer tube gives a smaller image.
- Covering the top mirror breaks the light path, so the message disappears: this follows directly from the two-mirror path in the source, and no separate claim needs a source.
- Have an adult cut the cardboard and use intact mirrors, ideally plastic: the source asks a grown-up to do all the cutting, but gives no rule for glass mirrors, so the plastic advice is a design choice.
- The direction of a reflection depends on the local surface angle. Wrinkles may blur the image, much like ripples on water.[^3] Kitchen foil is a household trial material. The cited optical principle does not guarantee a readable image.

## 📝 Changelog

- **v4.0** — Add the printable *Sides and secret arrows* sheet and revise the illustrated instructions.
- **v3.0** — Add family play and discovery tasks to *Cardboard periscope* and revise the trial instructions.
- **v2.0** — Add a kitchen foil build alongside mirrors and test the reflected arrow with the upper plate covered and uncovered.
- **v1.2** — Add checked-science sources and reword the mirror assembly steps for clarity.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cardboard periscope* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Make a Periscope, Exploratorium. <https://annex.exploratorium.edu/science-explorer/periscope.html>. "Light always reflects away from a mirror at the same angle that it hits the mirror." Fetched 2026-12-15.

[^2]: Make a Periscope, Exploratorium. <https://annex.exploratorium.edu/science-explorer/periscope.html>. "That reflected light hits the second mirror at a 45-degree angle and reflects away at the same angle, right into your eye." Fetched 2026-12-15.

[^3]: University Physics Volume 3, 1.2 The Law of Reflection, OpenStax. <https://openstax.org/books/university-physics-volume-3/pages/1-2-the-law-of-reflection>. "Since the light strikes different parts of the surface at different angles, it is reflected in many different directions, or diffused." Fetched 2026-12-20.
