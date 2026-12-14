# 🎸 Rubber band guitar

Which band plays the lowest note? This 20-minute card for ages 7–12 compares three plucked loops with different widths over the same opening. The [vibrating ruler](../vibrating-ruler/) compares the free lengths of a single rigid strip.

## 🧪 Family trial

Use a sturdy, shallow, clean cardboard box at a table in a quiet room. Find three intact flat bands of similar relaxed lengths and different widths. The example uses a reused 12 cm box and bands about 13 cm long laid flat. Choose loops that sit securely under light stretch. An adult fits them with both people wearing correctly fitting safety glasses and keeping their faces clear. Stop if a band slips, the carton bends, or fitting requires effort. Without glasses, use the illustration to predict the result and defer the plucking.

The child predicts the lowest note, then plucks each band gently in the middle for three passes. Keep the box orientation, listening position and pluck location fixed. Allow each sound to decay and record ties if the lowest notes sound the same. Equal playing spans and similar relaxed lengths make the setups comparable. Changing band width can also change the pull on the box, so use the result to rank these specific notes. The direction of a pitch change depends on both tension and mass per unit length.

Estimated cost for the used portion of an office-band assortment is CZK 5–20 with a reused box. The pencil and borrowed glasses are reusable household equipment. Availability of three suitable bands and actual costs remain to be checked at the family trial.

## 📐 Geometry

The [model](scripts/rubber_band_guitar.py) uses the [same dimensions](dimensions.yaml) for all three positions. The box is 12 × 9 × 2.4 cm. Each loop has a 0.09 cm thick ribbon and wraps over both short walls and back underneath. The opening cover and [comparison drawing](drawings/bands.svg) show the same three widths in order.

| Part   | Measured width (cm) | Clear span (cm) | Gap above box floor (cm) |
| ------ | ------------------- | --------------- | ------------------------ |
| Band A | 0.20                | 11.56           | 2.18                     |
| Band B | 0.40                | 11.56           | 2.18                     |
| Band C | 0.60                | 11.56           | 2.18                     |

All three bands passed the mesh fit and separation checks with `make model rubber-band-guitar`.

## 📚 Sources

- The cardboard guitar is adapted from [Questacon's Box Guitar](https://www.questacon.edu.au/learn-and-play/activities/box-guitar) and [Science Buddies' Rubber Band Guitar](https://www.sciencebuddies.org/stem-activities/rubber-band-guitar). The lidless tray lets all three loops cross the same opening without cutting an aperture or adding separate bridges.
- [OpenStax on standing waves](https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance) relates frequency on an ideal string to the vibrating length, tension and linear density. The model establishes static fit. Pitch order, audibility and handling remain for the family trial.
- The [American Academy of Ophthalmology's children's eye injury guidance](https://www.aao.org/eye-health/symptoms/injuries-children) identifies rubber bands as an eye hazard. The card adds adult fitting, slight stretch, eye protection and clear stop conditions.

## 📝 Changelog

- **v1.1** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Rubber band guitar* with Czech and English instructions, printable illustrations and a 3D assembly model.
