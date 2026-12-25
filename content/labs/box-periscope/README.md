# 🔭 Cardboard periscope

## 📬 Family trial

Use one washed and dried milk carton with a folded roof, 7 × 7 cm at the base and 20 cm tall up to the roof fold. Tape the roof shut. The child wraps two paper strips round the carton, one round the foot and one round the head on the opposite wall. Each strip is 21 × 7 cm and has a 5 × 5 cm window between two slits, 7.4 cm long and 0.6 cm wide at 45°. Wrapping makes the slits on opposite walls slope the same way. Without a printer, draw the strips from these measurements. An adult cuts all six openings with a knife on a board.

Each mirror sits on a stiff card, 10 × 7 cm. Use flat plastic mirrors, 7 × 7 cm. Tape covers both side edges of the mirror and holds it on the card. A smaller square mirror goes in the middle. For the foil route, wrap a 14 × 9 cm piece round the same card, shinier side out, and tape the margins behind. The card slides through both slits, so two walls carry it. Tape holds its ends.

Tape the arrow to a wall with its centre 17 cm above a steady indoor table. Stand a box 11–13 cm tall in front of it and stand the periscope against the box. The child kneels with an eye level with the lower window, about 3 cm above the table. Compare the view without the periscope, through the mirrors and with a 28 × 10 cm paper cap folded over the roof. Record the direction, a blur or nothing. The child chooses the direction of the arrow. A friend can turn it between guesses.

Estimated additional cost is CZK 0–10 with reused packaging, paper, foil or plastic household mirrors and existing tape and tools. No purchase or test of this build recorded.

## 📐 Geometry

The [model](scripts/box_periscope.py) reads the [dimensions](dimensions.yaml) and passes these checks. It sends rays from the eye through the modelled windows and mirrors to the centre and the four corners of the arrow card.

| Check                                                               | Result (cm) |
| ------------------------------------------------------------------- | ----------- |
| Spare thickness and spare length of the plate in a slit             | 0.12, 0.40  |
| Plate sticking out of the carton on each side                       | 1.50        |
| Carton left beside a slit and beside a window                       | 0.67, 1.00  |
| Heights at which the centre ray turns                               | 3.77, 16.38 |
| Eye heights that show the whole card from 12 cm away                | 2.8–4.1     |
| Lowest box above the highest direct sight line to the card          | 0.72        |
| Paper cap below the roof fold, for a window that ends 6 cm below it | 8.30        |
| Foil margins before folding                                         | 3.50, 1.00  |

All five rays reach the card over boxes 11 and 13 cm tall and 10 cm deep, and the paper cap stops all of them. The model tests ideal rays and the fit. It assumes a carton of exactly the listed size, so measure yours first. How well a child seats the cards, how firmly the tape holds and how clearly foil shows the arrow still need a family trial.

## 💡 Sources and precautions

The [Exploratorium periscope activity](https://annex.exploratorium.edu/science-explorer/periscope.html) uses two mirrors at 45°. This version slides two mirror cards through slits in one milk carton and compares the view with and without a paper cap over the roof.

The adult cuts the cards and the openings. Use only plastic mirrors or foil. Stop if a mirror slips, chips or cracks. Keep the periscope indoors, aim at the arrow in ordinary room light and never point it at the sun. [Exploratorium's instructions for adult and child construction](https://annex.exploratorium.edu/science-explorer/periscope.html).

## 🔬 Checked science

- Light reflects away from a mirror at the same angle at which it hits it.[^1]
- In a periscope the light hits the top mirror at 45 degrees, bounces down to the second mirror and reflects into your eye.[^2] The single carton, the mirror cards and the 13 cm between the openings are this lab's own geometry; the source also builds with milk cartons and notes a longer tube gives a smaller image.
- Covering the top opening breaks the light path, so the arrow disappears: this follows directly from the two-mirror path in the source, and no separate claim needs a source.
- Have an adult cut the openings and use only plastic mirrors: the source asks a grown-up to do all the cutting, but gives no rule for glass mirrors, so the plastic advice is a design choice.
- The direction of a reflection depends on the local surface angle. Wrinkles may blur the image, much like ripples on water.[^3] Kitchen foil is a household trial material. The cited optical principle does not guarantee a readable image.

## 📝 Changelog

- **v6.0** — Rebuild *Cardboard periscope* from one milk carton with mirror cards in sloping slits. Replace the template with two strips that mark every opening. Extend the picture guide to 8 steps and set the time to 35–60 minutes.
- **v5.0** — Add a simpler start and a link to *Mirrored film kaleidoscope*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v4.0** — Add the printable *Sides and secret arrows* sheet and revise the illustrated instructions.
- **v3.0** — Add family play and discovery tasks to *Cardboard periscope* and revise the trial instructions.
- **v2.0** — Add a kitchen foil build alongside mirrors and test the reflected arrow with the upper plate covered and uncovered.
- **v1.2** — Add checked-science sources and reword the mirror assembly steps for clarity.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cardboard periscope* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Make a Periscope, Exploratorium. <https://annex.exploratorium.edu/science-explorer/periscope.html>. "Light always reflects away from a mirror at the same angle that it hits the mirror." Fetched 2026-12-15.

[^2]: Make a Periscope, Exploratorium. <https://annex.exploratorium.edu/science-explorer/periscope.html>. "That reflected light hits the second mirror at a 45-degree angle and reflects away at the same angle, right into your eye." Fetched 2026-12-15.

[^3]: University Physics Volume 3, 1.2 The Law of Reflection, OpenStax. <https://openstax.org/books/university-physics-volume-3/pages/1-2-the-law-of-reflection>. "Since the light strikes different parts of the surface at different angles, it is reflected in many different directions, or diffused." Fetched 2026-12-20.
