# ☀️ Solar oven box

Ages 7–12 with an adult, about 75 minutes. How many minutes does a square of chocolate take to soften inside a shoebox oven, and how many on the same black paper next to it in the sun? The child builds the oven from a shoebox, kitchen foil, black paper and cling film. They carry the oven and an open control square into the sun at the same moment and look at both squares every 5 minutes. A second run without the film shows how much the film alone adds.

The closest lab is [Tmavá a světlá plocha](../dark-surface/README.md) in the same chapter, which compares the colour of the surface under a thermometer. Here the colour stays the same, because both squares lie on black paper. The variable is the trap: the foil lid sends in extra light, the film keeps the warm air in and the cardboard holds the warmth. [Měknutí čokolády](../softening-chocolate/README.md) also softens chocolate, but it heats it with a warm water bath, not with sunlight.

## 🧪 Family trial

Choose a garden table, terrace or balcony with direct sun and no wind, ideally between late spring and early autumn around midday. Provide a shoebox with its lid (about 32 × 19 × 11 cm), about 35 × 22 cm of kitchen foil, two black A4 sheets, tape, about 40 cm of cling film from a 30 cm roll and three squares of milk chocolate from one bar at room temperature. You also need a clock.

1. In the shade, lay the foil shiny side down, put the lid on it flat side down, fold the foil edges over the rim and tape them. The flat side of the lid is now a smooth mirror.
2. Hold the lid, foil forwards, against the outside of the back wall so that its lower 4 cm overlap the wall. Tape it on with two long strips so that it stands straight up.
3. Lay one black sheet on the floor of the box and fold the extra width up the front wall. Put one chocolate square in the middle, nearer the lid.
4. Stretch the cling film over the opening. Tape it to the front and end walls and tape its back edge onto the foil.
5. Fold the second black sheet in half and put the second square in its middle. An adult chooses a sunny place out of the wind. Carry the oven and the folded sheet into the sun together and set them side by side, with the lid on the side away from the sun. Note the time.
6. Every 5 minutes, look at both squares from the side, without lifting the film. Record the minute when the edges of each square first look rounded and glossy. Stop after 30 minutes, or earlier if clouds cover the sun or the wind rises.
7. Let the oven cool in the shade. The adult peels off the film. Put in the third square and repeat in the same place without the film.

Keep the same bar, square size, black paper, place and start for each comparison. The oven and the control share the same sun because they start together. The run without the film comes later, so the sun may have moved, and a single run only suggests a difference. Repeat on another day before drawing conclusions.

**Why it warms.** Sunlight passes through the clear film, and the upright foil lid reflects extra light into the box. The black paper absorbs most of that light and warms up, and it warms the air and the chocolate on it. Outside, the wind carries the warmed air away from the control square. Inside, the film keeps the warm air in, and the cardboard walls slow the loss of heat through the sides. A closed car parked in the sun warms in the same way. The card states this cause chain and leaves the minutes for the child to measure.

**Softening sign.** The test needs a sign that can be read through the film, because lifting the film lets the warm air out. The card uses rounded, glossy edges. Whether this sign is clear enough through cling film, and how many minutes it takes on a typical Czech summer day, needs a physical trial. On a cool day the control square may not soften within 30 minutes. Record that as a result too.

**Safety.** Never look at the Sun or at its reflection in the foil. The child checks the squares from the side, below the lid. An adult chooses and watches the site, keeps the oven on a steady table and stops the test in wind or when clouds come. The dark inside and the film can get hot, so touch the outside of the box first and let the oven cool in the shade before the film comes off. Check for allergies before using chocolate. Eat a square only if it stayed clean on its paper, and never one that touched the table or the ground. The adult help, heat warning and windless day follow the source above. The rule about looking at the Sun and its reflection is the lab's own precaution.

**Sources.** The build adapts the [pizza box solar oven from Scientific American](https://www.scientificamerican.com/article/sunny-science-build-a-pizza-box-solar-oven/): a foil-lined flap reflects sunlight into the box, black paper absorbs it, and plastic wrap lets light in and holds the heat. The same page advises adult help, caution because the oven can get quite hot, and a warm day without wind. Its s'more softened in about 30 to 35 minutes on a sunny 85 to 90 °F afternoon, which is why the card allows up to 30 minutes per run. This lab uses a shoebox with its lid as the flap, so no cutting is needed. Foil covers only the lid, which keeps the build short. The page also lines the inside with foil, which a family can add as an improvement. Instead of a s'more, the lab compares a square in the oven with an identical open control.

**Estimated budget.** Allow about CZK 60–90: CZK 30 for a bar of chocolate and a share of rolls of foil, cling film and tape. Reuse the shoebox and borrow the clock. These are planning estimates, with no purchases or price survey.

## 📐 Geometry

The [model](scripts/solar_oven_box.py) reads [centimetres](dimensions.yaml). Running `make model solar-oven-box` measured these values:

- The lid rises 15.6 cm above the rim and overlaps the outside of the back wall by 4 cm.
- The A4 sheet fits the floor, and its extra 2.6 cm folds up the front wall.
- The top of the chocolate square lies 9.97 cm below the film.
- The cling film overlaps the opening by 4 cm at each end, and by 5.5 cm at the front and on the foil at the back.
- The folded control sheet lies 3.70 cm beside the edge of the lid.

| Sun elevation (°) | Foil whose reflection enters the box (%) | Front-wall shadow ends at (cm from box centre) | Chocolate front edge (cm from box centre) |
| ----------------- | ---------------------------------------- | ---------------------------------------------- | ----------------------------------------- |
| 45                | 100                                      | 1.47                                           | 2.90                                      |
| 55                | 100                                      | -1.73                                          | 2.90                                      |
| 63                | 100                                      | -3.76                                          | 2.90                                      |

Positive distances lie towards the lid. Sunlight therefore reaches the whole chocolate square at every listed elevation. The model checks a gap of at least 3 cm between the control sheet and the lid. It does not trace shadows from a sun off the box axis. With the sun straight in front, the box and lid cast their shadows behind the box and away from the control. The rendered scene uses a 52.6° sun about 23° off the box axis. A hand calculation puts the box shadow about 0.7 cm short of the control sheet at that angle, so turn the oven to face the sun.

The checks establish static fit and straight-ray light paths. Temperature, softening time, wind, film sag and a child's completion need a physical trial. No family results are recorded.

## 🔬 Checked science

- Black is the most effective absorber of radiation, so the black paper takes in more of the light than a pale surface would.[^1]
- A smooth mirror sends light off at one set angle, which is why the lid must be smooth foil to throw light into the box.[^2] The source describes a mirror, not kitchen foil. Crumpled foil is rough and would scatter the light instead, which the card's "Is the foil smooth?" check guards against.
- A closed car heats up in the sun because the hot dark parts heat the air trapped inside it.[^3]
- Cling film and cardboard keeping the warm air inside the box: unable to verify, because no readable source of an allowed kind describes plastic wrap or cardboard in a solar oven; the card relies on the car example only for the idea of trapped warm air. The lab's design source, an article in Scientific American, is a magazine and not one of the allowed kinds.

## 📝 Changelog

- **v1.0** — Introduce *Solar oven box* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 11.2 Heat, Specific Heat, and Heat Transfer, OpenStax Physics. <https://openstax.org/books/physics/pages/11-2-heat-specific-heat-and-heat-transfer>. "Black is the most effective absorber and radiator, and white is the least effective." Fetched 2026-12-15.

[^2]: 1.2 The Law of Reflection, OpenStax University Physics Volume 3. <https://openstax.org/books/university-physics-volume-3/pages/1-2-the-law-of-reflection>. "A mirror, on the other hand, has a smooth surface (compared with the wavelength of light) and reflects light at specific angles" Fetched 2026-12-15.

[^3]: During a Heat Wave, National Weather Service, NOAA. <https://www.weather.gov/safety/heat-during>. "give off long wave radiation, which then heats the air trapped inside a vehicle" Fetched 2026-12-15.
