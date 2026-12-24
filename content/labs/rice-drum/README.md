# 🥁 Drum with rice on top

A child can see a drum skin move by watching what happens to the grains resting on it. The comparison asks whether a gentle tap on the rigid rim or on the free span of film produces the higher visible jump. The [paper kazoo](../paper-kazoo/README.md) asks how a touch affects a buzz. [Vibration isolation](../vibration-isolation/README.md) uses touch to detect vibration passing into a table.

## 🧪 Family trial

Use a dry, smooth plastic bowl on a stable table indoors. An adult cuts a 24 cm square of cling film. The child stretches and presses it on, two opposite edges first and the other two after a quarter turn. Pulling both ways at once keeps the bowl in place. If the film slips, fix each edge with a short strip of tape. Stop if it tears, comes loose or the taps get loud. Keep the film away from faces and collect all five grains and the film after the trial.

1. Lay the ruler across the film with its zero at the outside edge of the rim. Draw a dot 2 cm in with a permanent marker. Take the ruler away. Predict which tap will produce the higher jump.
2. Start each tap with the same five grains still in the centre. Use the same fingertip, a gentle touch and the same viewing position from the side. Tap the rim next to the dot and then the dot. Complete three pairs.
3. Judge the largest visible gap between a grain and the film after each tap. Record 0 for no visible jump, 1 for a gap shorter than a grain and 2 for at least one grain length. A slide alone counts as 0. Keep ties. If nothing jumps, stretch the film again and tap a little harder on both spots.
4. For ages 7–9, compare the sums of the rim and film points. For ages 10–12, choose a new dot, such as 4 cm from the rim, predict the points and check with three taps.

A younger helper can tap the film and call out when a grain jumps.

Finger force and judging brief jumps by eye both introduce uncertainty. The scores describe height bands. They cannot establish sound level, frequency or precise height. Check in a family trial that the child can stretch the film without help, reset the rice and distinguish the bands.

## 📐 Geometry

The [model](scripts/rice_drum.py) uses [centimetres](dimensions.yaml). Running `make model rice-drum` verified a 16 cm diameter and a 4 cm fold at the midpoint of the film edge. The film surface sits 6.0015 cm above the table. All five separate grains touch it within 1.62 cm of the centre. The measured circular sections place the taps 0, 2 and 4 cm in from the rim. Both inner points clear the rice and the lip by more than the model’s 1 cm fingertip allowance. An ink dot marks the point at 2 cm.

The film gathers are illustrative. Adhesion, tension, motion, print quality and child use await physical checks. The 15 minutes and ages 7–12 are estimates. Allow under CZK 10 for the portion of film and rice, assuming a household bowl, tape, marker, pencil, ruler and scissors. This is a planning estimate with no purchases recorded.

## 📚 Sources and precautions

- [Herschell Carrousel Factory Museum, Seeing Sound & Vibrations, page 4](https://www.carrouselmuseum.org/uploads/6/0/3/8/6038428/carrousel_courier_jr._ii.pdf#page=4) describes rice on tightly stretched film and fingertip drumming. This card adds two measured tap positions and three paired observations. It uses direct contact to move the film.
- [NHS baby and toddler safety](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/) covers choking on small objects and suffocation hazards from plastic bags. Apply the same precautions to loose grains and thin film by keeping them out of reach of younger siblings.
- [NIDCD hearing guidance](https://www.nidcd.nih.gov/health/protect-your-childs-hearing) recommends reducing noise and increasing distance. Keep the bowl on the table and stop if the taps become loud.

## 🔬 Checked science

- Tapping a stretched film makes it vibrate, and rice on it dances.[^1] The museum page taps the bowl and hums at the film. This card taps the film directly.
- Membranes, strings and other vibrating objects produce sound.[^2]
- The rim barely moves because a fixed edge is a node, a place that does not vibrate.[^3] The source shows this for a string fixed at both ends. A bowl rim under film is a simplified match.
- A loud speaker makes sound by oscillating a cone.[^4] The card asks the child to feel this shaking with a palm. The old card line that crumbs jump on a speaker was dropped. unable to verify the crumbs example.
- Small objects can choke young children and plastic bags are a suffocation risk, so rice and film stay out of their reach.[^5][^6] The sources speak of babies and toddlers. Cling film is not named.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Rice rainstick*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Drum with rice on top* and revise the trial instructions.
- **v1.1** — Cite the Yale lesson on vibrating drumheads.
- **v1.1** — Add checked-science sources and move tapping to the film, and reword the reason on vibration.
- **v1.0** — Introduce *Drum with rice on top* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Carrousel Courier Jr., Seeing Sound & Vibrations (p. 4), Herschell Carrousel Factory Museum. <https://www.carrouselmuseum.org/uploads/6/0/3/8/6038428/carrousel_courier_jr._ii.pdf>. "Vibrations can cause sound, just like sound can cause vibrations as you have just proven with your sprinkles or rice." Fetched 2026-12-15.

[^2]: The Science of Sound and Musical Instruments, Yale-New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/2000/5/00.05.05/6>. "The strings on the guitar, or the air column in the clarinet, and the head of the drum are examples of vibrating systems." Fetched 2026-12-15.

[^3]: University Physics Volume 1, section 16.6 Standing Waves and Resonance, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance>. "A node occurs at each end of the string." Fetched 2026-12-15.

[^4]: University Physics Volume 1, section 17.1 Sound Waves, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/17-1-sound-waves>. "A speaker produces a sound wave by oscillating a cone, causing vibrations of air molecules." Fetched 2026-12-15.

[^5]: Baby and toddler safety, NHS. <https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/>. "Young children may also put small objects in their mouths that could cause choking." Fetched 2026-12-15.

[^6]: Baby and toddler safety, NHS. <https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/>. "Keep plastic bags, including nappy bags, out of reach and sight of young children." Fetched 2026-12-15.
