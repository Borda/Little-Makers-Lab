# 🔭 Cardboard periscope

## 📬 Family trial

An adult cuts two 21 × 5 cm sides from a recycled box. The child traces them from the sheet or draws them with a ruler. The marked side gets a 5 × 5 cm square at each end and a diagonal in each square, both sloping the same way. Use two intact flat plastic mirrors, 7 × 7 cm. A square mirror fits either way round and its edge matches the 7 cm diagonal. Keep a protective frame. A smaller square mirror stands in the middle of its line. For the foil route, stretch a 10 × 10 cm square of kitchen foil over each 7 × 7 cm card, shinier side out, and tape the margins behind.

Stick tape to the back of each mirror along two opposite edges and bend the free halves backwards. The child can then stand a mirror on its line with one hand and press the tape with the other. The second side lands on the bent upper tapes and is pressed from the open ends.

Tape the arrow to a wall with its centre 18 cm above a steady indoor table. Stand a box 12–15 cm tall in front of it and lean the periscope on the box. The child kneels with an eye just above the table. Compare the view without the periscope, through the mirrors and with a 16 × 10 cm paper cap folded over the top. Record the direction, a blur or nothing. The child chooses the direction of the arrow. A friend can turn it between guesses.

Estimated additional cost is CZK 0–10 with reused packaging, paper, foil or intact household mirrors and existing tape and tools. Try borrowed compact mirrors if acrylic mirrors are unavailable. No purchase or test recorded.

## 📐 Geometry

The [model](scripts/box_periscope.py) reads the [dimensions](dimensions.yaml) and passes these checks.

| Check                                                    | Result (cm) |
| -------------------------------------------------------- | ----------- |
| Distance between the centres of the two 45° mirrors      | 16.00       |
| Box top above the highest direct sight line to the arrow | 5.43        |
| Visible height at the wall, for an arrow card 8 cm high  | 10.00       |
| Lowest sight line to the card above the box top          | 0.25        |
| Length of the paper cap over the 5 cm high upper opening | 5.50        |
| Foil margin on each edge before folding                  | 1.50        |

A box taller than 15 cm starts to hide the bottom of the arrow card, so 15 cm is the upper limit. From an eye 2.5 cm above the table a 12 cm box still hides the whole card, by 2.43 cm. The sheet holds the whole side at full size, so nothing has to be joined. The model tests ideal rays and the fit. It cannot predict how clearly foil shows the arrow. Taped joints, the slope a child achieves and the view of a real eye still need a family trial.

## 💡 Sources and precautions

The [Exploratorium periscope activity](https://annex.exploratorium.edu/science-explorer/periscope.html) uses two mirrors at 45°. This version uses two open cardboard sides and compares the view with and without a paper cap over the top.

The adult cuts the cardboard and checks the joints. Use plastic mirrors when available. Stop if a mirror slips, chips or cracks. Keep the periscope indoors, aim at the arrow in ordinary room light and never point it at the sun. [Exploratorium's instructions for adult and child construction](https://annex.exploratorium.edu/science-explorer/periscope.html).

## 🔬 Checked science

- Light reflects away from a mirror at the same angle at which it hits it.[^1]
- In a periscope the light hits the top mirror at 45 degrees, bounces down to the second mirror and reflects into your eye.[^2] The cardboard sides and the 16 cm gap are this lab's own geometry; the source builds a milk-carton version and notes a longer tube gives a smaller image.
- Covering the top opening breaks the light path, so the arrow disappears: this follows directly from the two-mirror path in the source, and no separate claim needs a source.
- Have an adult cut the cardboard and use intact mirrors, ideally plastic: the source asks a grown-up to do all the cutting, but gives no rule for glass mirrors, so the plastic advice is a design choice.
- The direction of a reflection depends on the local surface angle. Wrinkles may blur the image, much like ripples on water.[^3] Kitchen foil is a household trial material. The cited optical principle does not guarantee a readable image.

## 📝 Changelog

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
