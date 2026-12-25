# 🌈 Garden rainbow

Where do you have to stand to see a rainbow in a mist of water? [Spectrum on a CD](../disc-spectrum/README.md) finds colours on a disc under a lamp. Here the child makes the colours in water drops and uses their own shadow to find them.

## 🔍 Trial design

The child faces their shadow, stretches out both arms and sprays once high and once straight ahead, then turns side-on to the shadow and sprays the same way again. The number of sprays, the bottle and the two heights stay the same, so only the direction changes. The child draws a dot in the column where the colours appeared and repeats both directions. No dot means no rainbow. The two heights matter because the bow sits higher when the Sun is low. The child's choice is which side to turn to.

The shadow replaces any instruction about where the Sun is, so the child never needs to look for it. The furthest turn, side-on, still keeps the Sun out of view. The challenge with tiny steps stops there too.

The adult fills a new, clean spray bottle halfway and sets a fine mist. A bottle that has held a cleaner or plant spray must not be used. A garden hose with a fine rose also works. The adult picks a calm morning or late afternoon, when the shadow is longer than the child. The Sun then stands lower than 45°, and one of the two sprays reaches the bow. Around a summer noon the Sun stands higher and the colours sit nearer the ground. The first challenge therefore adds a low spray. A dark bush or wall behind the mist makes the colours easier to see.

Design assumption, unable to verify here: a child of 4 can pull the trigger of a small spray bottle that holds about 250 ml with both hands. Otherwise the easier start lets the adult spray. No family has tried the activity yet. A trial must confirm that children aged 4–6 notice the colours at the first or second try, because each cloud lasts only a moment.

Estimated consumables CZK 0. A new spray bottle costs about CZK 50. The guess takes about 1 minute, finding the shadow 2, the four rounds of two sprays about 6 and the dots 1. The 10–12 challenge needs a second visit when the shadow has changed.

## 📐 Geometry

Run `make model garden-spray-rainbow` from the repository root. The model places a child 115 cm tall in sunlight at 40° and checks that the shadow is longer than the child and ends before the hedge. It then measures, from the child's eye, the angle between every drop and the point opposite the Sun. For a Sun between 20° and 45° high, at least one of the two sprays, 25° up and level, puts some drops between 40.6° and 42° when the child faces the shadow, and none does when the child stands side-on. The mist is an assumed cone, not a measured spray.

## 🔬 Checked science

- Light enters a drop, is reflected from its back and is refracted on the way in and out.[^1] Each colour bends by a different amount, so the light is dispersed into colours.[^2]
- A rainbow is seen only when looking away from the Sun.[^3] The shadow of the head marks the point directly opposite the Sun.[^4]
- The colours return at a fixed angle of about 40.6–42° from the line through that point.[^5] Drops in front of a child who stands side-on lie outside this angle, so their colours miss the eye.
- As the Sun climbs, the bow sinks.[^6] The 10–12 challenge tests this with the length of the shadow.
- A dark background makes the colours most striking, and lawn sprinklers show them too.[^7]
- A fine spray with the Sun behind the viewer is a known way to make a small rainbow.[^8]
- The picture of one drop is simplified. It spreads the colours wider than a real drop does and sends them all to one eye. In truth the eye receives each colour from different drops.[^9]

## 📝 Changelog

- **v1.1** — Redraw the walkthrough.
- **v1.0** — Introduce *Garden rainbow* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 25.5 Dispersion: The Rainbow and Prisms, College Physics, OpenStax. <https://openstax.org/books/college-physics/pages/25-5-dispersion-the-rainbow-and-prisms>. "Light enters a drop of water and is reflected from the back of the drop" Fetched 2026-12-24.

[^2]: 25.5 Dispersion: The Rainbow and Prisms, College Physics, OpenStax. <https://openstax.org/books/college-physics/pages/25-5-dispersion-the-rainbow-and-prisms>. "Since the index of refraction of water varies with wavelength, the light is dispersed, and a rainbow is observed" Fetched 2026-12-24.

[^3]: 25.5 Dispersion: The Rainbow and Prisms, College Physics, OpenStax. <https://openstax.org/books/college-physics/pages/25-5-dispersion-the-rainbow-and-prisms>. "You may have noticed that you see a rainbow only when you look away from the sun." Fetched 2026-12-24.

[^4]: Submodule 4: Rainbows, page 4, Patterns in Nature, Arizona State University. <https://www.asu.edu/courses/phs208/patternsbb/PiN/mod/light/opticsnature/bow.html>. "the shadow of our head on the ground marks the point called the antisolar point, where the sun is directly opposite of us" Fetched 2026-12-24.

[^5]: Submodule 4: Rainbows, page 4, Patterns in Nature, Arizona State University. <https://www.asu.edu/courses/phs208/patternsbb/PiN/mod/light/opticsnature/bow.html>. "refraction and reflection of light by the locus of raindrops between 40.6 and 42° of the observer's antisolar line" Fetched 2026-12-24.

[^6]: Primary rainbow, International Cloud Atlas, World Meteorological Organization. <https://cloudatlas.wmo.int/en/primary-rainbow.html>. "As the Sun or Moon rise in elevation, the centre of the arc, and so of the primary rainbow, lowers below the horizon." Fetched 2026-12-24.

[^7]: 25.5 Dispersion: The Rainbow and Prisms, College Physics, OpenStax. <https://openstax.org/books/college-physics/pages/25-5-dispersion-the-rainbow-and-prisms>. "The effect is most spectacular when the background is dark, as in stormy weather, but can also be observed in waterfalls and lawn sprinklers." Fetched 2026-12-24.

[^8]: How Rainbows Are Made, UCAR Center for Science Education. <https://scied.ucar.edu/kids/sky-wonders/rainbows>. "Try keeping the Sun behind you and the water droplets in front of you." Fetched 2026-12-24.

[^9]: 25.5 Dispersion: The Rainbow and Prisms, College Physics, OpenStax. <https://openstax.org/books/college-physics/pages/25-5-dispersion-the-rainbow-and-prisms>. "Different colors emerge in different directions, and so you must look at different locations to see the various colors of a rainbow." Fetched 2026-12-24.
