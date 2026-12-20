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

## 🥫 Tin-can guitar

The optional [tin-can guitar sheet](drawings/craft.svg) turns the box comparison into a second instrument. The box route still works on its own. Its last challenge now asks the child to build the can guitar and guess where the band sounds louder, the card footer links to the sheet, and the adult box adds the can rim rule. To keep that rule in full on page 1, the box supply now reads *1 pevná kartonová krabička bez víka* / *1 sturdy cardboard box without a lid*. The 12 cm length stays in the caption under the opening image.

- An adult picks a clean can opened with a smooth-edge opener, checks the rim and tapes it, with the tape folded over the edge. The adult box adds *Jen hladce otevřená plechovka, okraj zkontrolujte a přelepte.* / *Use only a smooth-opened can. Check and tape its rim.* after the three existing precautions, which stay word for word. The sheet's text and picture 1 repeat the rule where the step happens.
- Check the 5 × 5 cm square with a ruler. An adult cuts around the entire red outline of the 16 × 2 cm strip. Picture 2 shows the child where to start at zero on the table, bend the strip up the side and across the opening, and check the far rim. The illustrated 7 cm diameter and 7 cm height are an example. The coloured zone accepts a total of 13.5–14.5 cm, close to the box length plus height of 14.4 cm.
- The yellow rolls in pictures 1 and 3 identify the tape. Lay a 10 cm toilet roll tube (4–5 cm across) on the table and bridge the joint to the can with two strips. The neck carries no load. Picture 4 shows the view from the open end of the tube alongside the assembly. The loop crosses the opening at right angles to the neck and returns under the base.
- Wearing glasses, the adult fits a second band of the same kind as B. The box keeps all three bands. Picture 5 marks the middle of each free span with a finger and a blue ring. Alternate between the two B bands for three gentle, equal plucks each. The grid records a prediction about loudness, then the louder instrument and the lower note.
- Only one band goes on the can. Three bands at the box spacing of 2.6 cm would cross chords of about 5.1 cm on a 7.3 cm can, a path of about 24.4 cm against the 26 cm loop, so the outer bands would hang slack. This is calculated, not modelled.

The [model](scripts/rubber_band_guitar.py) builds the can guitar at both ends of the strip window beside the box and hides it from renders, so the opening image is unchanged. The box results above are unchanged.

| Check                                            | Can 8.5 × 5 cm | Can 6.5 × 8 cm | Box   |
| ------------------------------------------------ | -------------- | -------------- | ----- |
| Diameter plus height, or length plus height (cm) | 13.5           | 14.5           | 14.4  |
| Band stretch beyond the 26 cm loop (%)           | 4.2            | 11.9           | 10.8  |
| Clear span across the opening (cm)               | 8.43           | 6.43           | 11.56 |
| Depth below the band (cm)                        | 4.99           | 8.00           | 2.18  |
| Neck diameter (cm)                               | 5.0            | 4.0            | —     |
| Neck top / taped rim top (cm)                    | 4.91 / 5.01    | 3.91 / 8.02    | —     |
| Gap from neck to band (cm)                       | 4.05           | 3.05           | —     |

The rim tape is modelled as 0.15 mm thick and reaching 9 mm down each side, the can wall as 0.2 mm and the roll as 10 cm long with a 1 mm wall. The model checks that the band rests on the taped rim on both sides and passes under the base, that the loop is longer than its relaxed length on both cans and that the box falls inside the strip window.

The comparison is between two whole instruments. Besides the body, the can's clear span is shorter than the box's and the stretch can be lower, so a change in pitch or loudness may come from either. The sheet asks what the child hears and names no winner. On the round rim, a band off the middle crosses a shorter chord and is pulled sideways. The model shows a static fit only, so slipping is left to the family trial and the existing stop rule applies. The can sizes are design values, not measurements of local cans, and a can outside the window either leaves the band slack or stretches it more than on the box. The neck is at right angles to the band, unlike a real guitar. A pair of bands of the same kind can still differ slightly. The can supply symbol is missing from the shared symbols, so the materials list is unchanged. The sheet's text and this section name the extra parts: a clean smooth-opened can, a toilet roll, tape, scissors and a fourth band like B. They are reused or already at home, so the extra cost stays within the estimate above. Print, physical, picture-sequence and child trials of the sheet are pending.

## 📚 Sources

- The cardboard guitar is adapted from Questacon’s Box Guitar and Science Buddies’ Rubber Band Guitar. [Wesleyan University’s Making Guitars, activity 3](https://scienceoutreach.site.wesleyan.edu/files/2012/03/Guitar-Lesson-Plan.pdf) also stretches rubber bands across a box opening. The lidless tray lets all three loops cross the same opening without cutting an aperture or adding separate bridges.
- [OpenStax on standing waves](https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance) relates frequency on an ideal string to the vibrating length, tension and linear density. The model establishes static fit. Pitch order, audibility and handling remain for the family trial.
- The [American Association for Pediatric Ophthalmology and Strabismus](https://aapos.org/glossary/eye-injury-and-safety) lists rubber bands among everyday eye hazards. The card adds adult fitting, slight stretch, eye protection and clear stop conditions.

## 🔬 Checked science

- A plucked rubber band makes sound while it vibrates, and the sound stops when the vibration stops.[^1]
- A slower vibration, meaning a lower frequency, is heard as a lower pitch.[^2]
- On an ideal string the wave speed depends on the tension and the mass per length, so a tighter or lighter band can change the pitch.[^3] The source treats an ideal string fixed at both ends. A stretchy band changes both tension and mass per length when stretched, so the card only ranks the notes heard and does not predict which width is lowest.
- Rubber bands can injure eyes, so both people wear glasses and the adult fits the bands.[^4] The source names rubber bands in a list of everyday eye hazards.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Rubber band guitar* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Tin-can guitar*, with numbered pictures, adult marks and a print-size check, and update the supply list, update the adult help, adapt the challenges to the new build.
- **v1.2** — Update the sources for string vibration and pitch.
- **v1.2** — Add checked-science sources behind each claim.
- **v1.1** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Rubber band guitar* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Sound, Lesson 1b: Soundmakers, Cal Poly Pomona and BSCS. <https://www.cpp.edu/respect/resources/documents_1st/sound/gr1.sound_lesson1b.pdf>. "An object or some other kind of material must vibrate to make a sound we can detect with our senses." Fetched 2026-12-15.

[^2]: Physics of Sound: How We Hear Sounds, Yale-New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/2003/4/03.04.03/8>. "a low pitch sound will have a low frequency" Fetched 2026-12-15.

[^3]: University Physics Volume 1, section 16.6 Standing Waves and Resonance, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance>. "the speed of the waves on the string is proportional to the square root of the tension divided by the linear mass density". Fetched 2026-12-15.

[^4]: Eye Injury and Safety, American Association for Pediatric Ophthalmology and Strabismus. <https://aapos.org/glossary/eye-injury-and-safety>. "Many common household items can injure the eyes. These include bungee cords, forks, coat hangers, rubber bands, gardening tools, and kitchen tools." Fetched 2026-12-20.
