# 🎸 Rubber band guitar

Which band plays the lowest note? This 25–40-minute card for ages 7–12 compares three plucked loops of equal width and different relaxed lengths over the same box. The box stretches the shortest loop most, so tension is the thing that changes. The box then sits on a guitar cut from corrugated card, with a braced neck and a head, so the child keeps an instrument to play. The [vibrating ruler](../vibrating-ruler/) compares the free lengths of a single rigid strip. The next lab is the [water xylophone](../water-xylophone/).

## 🧪 Family trial

Use a sturdy, shallow, clean cardboard box at a table in a quiet room. Find three intact flat bands of equal width and relaxed lengths of about 11, 12 and 13 cm, measured laid flat. For another box, take a longest band a little longer than the box and two that are each a little shorter again. The child writes A, B and C on one narrow wall, because the stretched bands all look equally long. An adult fits them with both people wearing correctly fitting safety glasses and keeping their faces clear. Stop if a band slips, the carton bends, or fitting requires effort. Without glasses, use the illustration to predict the result and defer the plucking.

The child predicts the lowest note, then plucks each band gently in the middle for three passes. Keep the box orientation, listening position and pluck location fixed. Allow each sound to decay and record ties if the lowest notes sound the same.

An earlier edition compared bands of equal length and different widths. Equally long bands of one material are stretched equally by the same box. Tension and mass per length then both grow with the width, so on an ideal string the notes tie and the test says nothing. Different relaxed lengths give the bands different stretch. With an ideal-rubber estimate the pitches of A, B and C stand at about 1.7 : 1.4 : 1. This is calculated, not measured, and real bands may differ. The family trial must confirm that the order is audible.

The child cuts the guitar from one 32 × 15 cm card and tapes the finished box to it. The two side strips left from the neck become its brace and its head, so there is no waste to measure. The bands go round the box alone and the card lies below them. No band pulls on the neck and all three keep the same path, so the comparison is the same with or without the card. The box alone is the simpler start. To change a band, peel the tape off the card first. This build has not been tried with a child.

In the oldest group's challenge a pencil lies across the two long walls under all three bands and works as a movable bridge. Glasses stay on.

Estimated cost for the used portion of an office-band assortment is CZK 5–20 with a reused box and a reused parcel carton for the card. The pencil and borrowed glasses are reusable household equipment. Availability of three bands of equal width and different lengths and actual costs remain to be checked at the family trial.

## 📐 Geometry

The [model](scripts/rubber_band_guitar.py) uses the [same box dimensions](dimensions.yaml) for all three positions. The box is 12 × 9 × 2.4 cm. Each loop has a 0.09 cm thick ribbon and wraps over both short walls and back underneath. The opening shows the three fitted bands beside their letters. The [comparison drawing](drawings/bands.svg) shows how far the box stretches each relaxed loop.

| Part   | Relaxed flat length (cm) | Stretch on the box (% of relaxed length) | Measured width (cm) | Clear span (cm) | Gap above box floor (cm) |
| ------ | ------------------------ | ---------------------------------------- | ------------------- | --------------- | ------------------------ |
| Band A | 11                       | 31                                       | 0.40                | 11.56           | 2.18                     |
| Band B | 12                       | 20                                       | 0.40                | 11.56           | 2.18                     |
| Band C | 13                       | 11                                       | 0.40                | 11.56           | 2.18                     |

All three bands passed the mesh fit, stretch and separation checks with `make model rubber-band-guitar`.

A neck joined to the end wall would stand in the way of the middle band, which runs down that wall. The guitar card therefore lies under the whole box and its bands, and tape holds the two long walls that no band crosses.

| Guitar card                                | Measured (cm) |
| ------------------------------------------ | ------------- |
| Whole length with the head                 | 34.0          |
| Body length × width                        | 17 × 15       |
| Neck width / thickness of two glued layers | 5 / 0.6       |
| Brace glued onto the body                  | 3.0           |
| Head glued onto the end of the neck        | 3.0           |
| Gap from the brace to the nearest band     | 0.41          |
| Card beside the box at the waist           | 1.0           |

The model raises an error when a band reaches below the top of the card or touches the brace. It does not calculate how far the neck bends or how long the tape and glue hold.

## 🥫 Tin-can guitar

The optional [tin-can guitar sheet](drawings/craft.svg) turns the box comparison into a second instrument. The box route still works on its own. The card footer links to the sheet, and the adult box adds the can rim rule. The 12 cm length stays in the caption under the opening image.

- An adult picks a clean can opened with a smooth-edge opener, checks the rim and tapes it, with the tape folded over the edge. The adult box adds *Plechovka jen hladce otevřená, okraj zkontrolujte a přelepte.* / *Only a smooth-opened can. Check and tape the rim.* after the existing precautions. The sheet's text and picture 1 repeat the rule where the step happens.
- Check the 5 × 5 cm square with a ruler. The child cuts around the entire red outline of the 16 × 2 cm strip, which keeps its size because it is a 1 : 1 gauge. Picture 2 shows the child where to start at zero on the table, bend the strip up the side and across the opening, and check the far rim. The illustrated 7 cm diameter and 7 cm height are an example. The coloured zone accepts a total of 13.5–14.5 cm, close to the box length plus height of 14.4 cm.
- The yellow strips in pictures 1 and 3 identify the tape. Lay a 10 cm toilet roll tube (4–5 cm across) on the table and bridge the joint to the can with two strips. The neck carries no load. Picture 4 shows the view from the open end of the tube alongside the assembly. The loop crosses the opening at right angles to the neck and returns under the base.
- Wearing glasses, the adult fits a second band of the same kind as B. The box keeps all three bands. Picture 5 marks the middle of each free span with a finger. Alternate between the two B bands for three gentle, equal plucks each. The grid records a prediction about loudness, then the louder instrument and the lower note.
- Only one band goes on the can. Three bands at the box spacing of 2.6 cm would cross chords of about 5.1 cm on a 7.3 cm can, a path of about 24.4 cm against the 24 cm loop of a band like B, so the outer bands would hardly be stretched. This is calculated, not modelled.

The [model](scripts/rubber_band_guitar.py) builds the can guitar at both ends of the strip window beside the box and hides it from renders, so the opening image is unchanged. The box results above are unchanged.

| Check                                            | Can 8.5 × 5 cm | Can 6.5 × 8 cm | Box   |
| ------------------------------------------------ | -------------- | -------------- | ----- |
| Diameter plus height, or length plus height (cm) | 13.5           | 14.5           | 14.4  |
| Band stretch beyond the 24 cm loop (%)           | 12.9           | 21.2           | 20.0  |
| Clear span across the opening (cm)               | 8.43           | 6.43           | 11.56 |
| Depth below the band (cm)                        | 4.99           | 8.00           | 2.18  |
| Neck diameter (cm)                               | 5.0            | 4.0            | —     |
| Neck top / taped rim top (cm)                    | 4.91 / 5.01    | 3.91 / 8.02    | —     |
| Gap from neck to band (cm)                       | 4.05           | 3.05           | —     |

The rim tape is modelled as 0.15 mm thick and reaching 9 mm down each side, the can wall as 0.2 mm and the roll as 10 cm long with a 1 mm wall. The model checks that the band rests on the taped rim on both sides and passes under the base, that the loop is longer than its relaxed length on both cans and that the box falls inside the strip window.

The comparison is between two whole instruments. Besides the body, the can's clear span is shorter than the box's and the stretch can be lower, so a change in pitch or loudness may come from either. The sheet asks what the child hears and names no winner. On the round rim, a band off the middle crosses a shorter chord and is pulled sideways. The model shows a static fit only, so slipping is left to the family trial and the existing stop rule applies. The can sizes are design values, not measurements of local cans, and a can outside the window either leaves the band slack or stretches it more than on the box. The neck is at right angles to the band, unlike a real guitar. A pair of bands of the same kind can still differ slightly. The supplies on the card list the extra parts and mark them as needed only for the tin-can guitar: a clean smooth-opened can, a toilet roll, a second 12 cm band like B, the printed sheet, scissors and tape. They are reused or already at home, so the extra cost stays within the estimate above. Print, physical, picture-sequence and child trials of the sheet are pending.

## 📚 Sources

- The cardboard guitar is adapted from Questacon’s Box Guitar and Science Buddies’ Rubber Band Guitar. [Wesleyan University’s Making Guitars, activity 3](https://scienceoutreach.site.wesleyan.edu/files/2012/03/Guitar-Lesson-Plan.pdf) also stretches rubber bands across a box opening. The lidless tray lets all three loops cross the same opening without cutting an aperture or adding separate bridges.
- [OpenStax on standing waves](https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance) relates frequency on an ideal string to the vibrating length, tension and linear density. The model establishes static fit. Pitch order on real bands, audibility and handling remain for the family trial.
- The [American Association for Pediatric Ophthalmology and Strabismus](https://aapos.org/glossary/eye-injury-and-safety) lists rubber bands among everyday eye hazards. The card adds adult fitting, slight stretch, eye protection and clear stop conditions.

## 🔬 Checked science

- A plucked rubber band makes sound while it vibrates, and the sound stops when the vibration stops.[^1]
- A slower vibration, meaning a lower frequency, is heard as a lower pitch.[^2]
- On an ideal string the wave speed grows with the tension and falls with the mass per length.[^3] The frequency of the sound is proportional to that wave speed.[^5] A shorter loop on the same box is pulled tighter and has less mass per length, so it sounds higher. The source treats an ideal string fixed at both ends, and a stretchy band is only close to that.
- Tuning pegs change the tension of guitar strings.[^6]
- Rubber bands can injure eyes, so both people wear glasses and the adult fits the bands.[^4] The source names rubber bands in a list of everyday eye hazards.

## 📝 Changelog

- **v5.1** — Bow the floor of the box down under the pull of the bands in the second fault picture.
- **v5.0** — Tape the finished box to a guitar cut from corrugated card, with a braced neck and a head. Add two building steps, print the time as a range and make the bare box the simpler start. Set the time to 25–55 minutes.
- **v4.0** — Add a simpler start and a link to *Water xylophone*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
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

[^5]: University Physics Volume 1, section 16.3 Wave Speed on a Stretched String, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-3-wave-speed-on-a-stretched-string>. "the frequency of the sound produced is proportional to the wave speed" Fetched 2026-12-23.

[^6]: University Physics Volume 1, section 16.3 Wave Speed on a Stretched String, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-3-wave-speed-on-a-stretched-string>. "The tension of the strings is adjusted by turning spindles, called the tuning pegs, around which the strings are wrapped." Fetched 2026-12-23.

[^4]: Eye Injury and Safety, American Association for Pediatric Ophthalmology and Strabismus. <https://aapos.org/glossary/eye-injury-and-safety>. "Many common household items can injure the eyes. These include bungee cords, forks, coat hangers, rubber bands, gardening tools, and kitchen tools." Fetched 2026-12-20.
