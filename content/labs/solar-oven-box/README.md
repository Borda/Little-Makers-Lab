# ☀️ Solar oven box

Ages 7–12 with an adult, about 70–130 minutes including two runs of up to 30 minutes. How many minutes does a square of chocolate take to soften inside a shoebox oven, and how many on the same black paper next to it in the sun? The child builds the oven from a shoebox, kitchen foil, black paper and cling film. They carry the oven and an open control square into the sun at the same moment and look at both squares every 5 minutes. A second run without the film shows how much the film alone adds.

The closest lab is [Tmavá a světlá plocha](../dark-surface/README.md) in the same chapter, which compares the colour of the surface under a thermometer. Here the colour stays the same, because both squares lie on black paper. The variable is the trap: the foil lid sends in extra light, the film keeps the warm air in and the cardboard holds the warmth. [Měknutí čokolády](../softening-chocolate/README.md) also softens chocolate, but it heats it with a warm water bath, not with sunlight.

## 🧪 Family trial

Choose a garden table, terrace or balcony with direct sun and no wind, ideally between late spring and early autumn around midday. Provide a shoebox with its lid (about 32 × 19 × 11 cm), 40 cm of kitchen foil and 40 cm of cling film from 30 cm rolls, two black A4 sheets, a 32 × 6 cm strip of parcel cardboard, tape and three squares of milk chocolate from one bar at room temperature. You also need a clock, a pencil, a ruler and scissors.

1. In the shade, lay the foil shiny side down, put the lid on it flat side down, fold the foil edges over the rim into the lid and tape them, one side after another. The flat side of the lid is now a smooth mirror.
2. Hold the lid, foil forwards, against the outside of the back wall so that its lower 4 cm overlap the wall. Fix it in the middle with a short piece of tape. Then run one long strip along the whole joint, half on the foil and half on the inside of the wall.
3. Cut the cardboard strip, as long as the box and 6 cm wide. Fold it into parts of 3, 8, 18 and 3 cm, the first two folds to one side and the last one to the other. Tape the 3 cm end next to the 8 cm part low on the outside of the back wall, so that the 8 cm part lies on the table. Set the lid upright and tape the other end, pointing up, to its back, where a hand reaches it freely.
4. Fold up 3 cm along a long side of one black sheet and lay it on the floor of the box with the folded edge at the front wall. Put one chocolate square in the middle, nearer the lid, and choose an edge to watch.
5. Stretch the cling film over the opening. Tape it to the front and end walls and tape its back edge onto the foil.
6. Fold the second black sheet in half and put the second square in its middle. An adult chooses a sunny place out of the wind. Carry the oven and the folded sheet into the sun together and set them side by side, with the lid on the side away from the sun. Note the time.
7. Every 5 minutes, look at both squares from the side, without lifting the film. Record the minute when the edges of each square first look rounded and glossy. Stop after 30 minutes, or earlier if clouds cover the sun or the wind rises.
8. Let the oven cool in the shade. The adult peels off the film. Put in the third square and repeat in the same place without the film.

Keep the same bar, square size, black paper, place and start for each comparison. The oven and the control share the same sun because they start together. The run without the film comes later, so the sun may have moved, and a single run only suggests a difference. Repeat on another day before drawing conclusions.

**Hinge and prop.** The long strip holds the lid along the whole wall instead of at two corners. The lower 4 cm of the lid press against the wall when the wind pushes from the front. The folded strip closes a triangle between the wall, the table and the back of the lid, so it resists a push from either side and widens the base by 8 cm. It sits behind the lid, clear of the film and the light. The child fixes the upright angle last, with the piece of tape on the lid. The adhesive on a hot day, the folds in the cardboard and the hold in a gust need a physical trial.

**Why it warms.** Sunlight passes through the clear film, and the upright foil lid reflects extra light into the box. The black paper absorbs most of that light and warms up, and it warms the air and the chocolate on it. Outside, the wind carries the warmed air away from the control square. Inside, the film keeps the warm air in, and the cardboard walls slow the loss of heat through the sides. A closed car parked in the sun warms in the same way. The card states this cause chain and leaves the minutes for the child to measure.

**Softening sign.** The test needs a sign that can be read through the film, because lifting the film lets the warm air out. The card uses rounded, glossy edges. Whether this sign is clear enough through cling film, and how many minutes it takes on a typical Czech summer day, needs a physical trial. On a cool day the control square may not soften within 30 minutes. Record that as a result too.

**Safety.** Never look at the Sun or at its reflection in the foil. The child checks the squares from the side, below the lid. An adult chooses and watches the site, keeps the oven on a steady table and stops the test in wind or when clouds come. The dark inside and the film can get hot, so touch the outside of the box first and let the oven cool in the shade before the film comes off. Check for allergies before using chocolate. Eat a square only if it stayed clean on its paper, and never one that touched the table or the ground. The adult help, heat warning and windless day follow the source above. The rule about looking at the Sun and its reflection is the lab's own precaution.

**Sources.** The build adapts the [pizza box solar oven from Scientific American](https://www.scientificamerican.com/article/sunny-science-build-a-pizza-box-solar-oven/): a foil-lined flap reflects sunlight into the box, black paper absorbs it, and plastic wrap lets light in and holds the heat. The same page advises adult help, caution because the oven can get quite hot, and a warm day without wind. Its s'more softened in about 30 to 35 minutes on a sunny 85 to 90 °F afternoon, which is why the card allows up to 30 minutes per run. This lab uses a shoebox with its lid as the flap, so the only cutting is one straight cardboard strip. Foil covers only the lid, which keeps the build short. The page also lines the inside with foil, which a family can add as an improvement. Instead of a s'more, the lab compares a square in the oven with an identical open control.

**Estimated budget.** Allow about CZK 60–90: CZK 30 for a bar of chocolate and a share of rolls of foil, cling film and tape. Reuse the shoebox and borrow the clock. These are planning estimates, with no purchases or price survey.

## 📐 Geometry

The [model](scripts/solar_oven_box.py) reads [centimetres](dimensions.yaml). Running `make model solar-oven-box` measured these values:

- The lid rises 15.6 cm above the rim and overlaps the outside of the back wall by 4 cm. The hinge tape covers the lowest 1 cm of that foil, which the light check does not subtract.
- The prop's top fold meets the back of the lid 16.28 cm above the table. Its sloping part leans 25.3° from upright and passes 0.95 cm from the lower rim of the lid. Its foot reaches 8 cm behind the box.
- The A4 sheet fits the floor, and its extra 2.6 cm folds up the front wall. The child folds 3 cm before laying the sheet, a length that is easy to measure, which leaves about 4 mm of floor uncovered.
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

## 🍼 Bottle trough

The optional [bottle trough sheet](drawings/craft.svg) adds a curved foil mirror made from half of a clean plastic bottle. The card route stays complete. Its challenge for ages 10–12 points to the trough, and the card footer links to the sheet.

- **Pictures 1–4.** The child cuts out the strip. The sheet prints a 15 × 3 cm marking strip and the 5 × 5 cm calibration square at full size. The child lays the strip along the straight side of a large bottle (1.5 l or 2 l, 8–11 cm across), draws along its long edge and at both ends, turns the bottle half a turn and draws again. An adult cuts off both ends, cuts the tube in half along the long lines and tapes every cut edge. The child lines one half with foil, shiny side up, folds the foil over the rims and tapes it on the outside.
- **Pictures 5–6.** The hand and the dashed line show two equal squares at the same distance from the lid. The two boxes take the minutes for the square on paper and for the square in the trough. The trough goes in before the film. For an oven that is already built, the adult peels off the film and the child stretches new film afterwards. In the shade, the child tapes the trough to the black paper beside the middle square, its length pointing at the lid. A fresh square goes in the middle and another in the bottom of the trough, both the same distance from the lid. Both squares share the same oven, film, sun and start time, so the curved foil is the main change. The square in the trough lies on foil rather than black paper, so the surface under it changes too. Every 5 minutes, the child looks from the side, steeply down over the end wall nearest the trough, as the card already asks. The child writes the minutes for each square. One run only suggests a difference, so repeat it on another sunny day at the same hour.
- **Safety.** An adult cuts the bottle, tapes the cut edges and handles the hot oven. Let it cool in the shade before the adult removes the film. Never aim the shiny trough at eyes, faces or anything flammable. Pictures 2 and 3 carry the adult symbol. The text above the strip repeats the warning about eyes, faces and flammable things. The build uses tape only. A metal can was not used because cutting it lengthwise leaves a long sharp edge.
- **Card text.** The challenge for ages 10–12 adds the trough, and the adult box names the cutting and the warning about aiming it. Covering the lid foil with paper makes a good extra run.

`make model solar-oven-box` builds the trough beside the middle square for the narrowest and widest bottle. It hides the trough from the render, so the opening image is unchanged. The light check traces straight rays across the trough. With the trough pointing at the sun, each ray falls straight down in the cross-section. It travels towards the lid in proportion to its path, so one trace serves every elevation. For each elevation the model drops rays that the front wall blocks or that would need foil in front of the trough's cut end. It counts rays that end on the top or sides of the square after up to four reflections. Light lost at each reflection is ignored.

| Check                                                        | Bottle 8 cm across | Bottle 11 cm across |
| ------------------------------------------------------------ | ------------------ | ------------------- |
| Trough width × length (cm)                                   | 8.00 × 15.00       | 11.00 × 15.00       |
| Gap to the middle square / to the end wall (cm)              | 3.30 / 3.20        | 1.80 / 1.70         |
| Trough rim below the film (cm)                               | 6.67               | 5.17                |
| Bottom of the square above the black paper (cm)              | 0.22               | 0.16                |
| Width of sunbeam on the square at 45° / 55° / 63° (cm)       | 5.55 / 5.61 / 5.61 | 5.08 / 5.49 / 5.49  |
| Same width as a multiple of the 2.4 cm a flat square catches | 2.31 / 2.34 / 2.34 | 2.12 / 2.29 / 2.29  |

- The trough runs from 6.20 cm in front of the box centre to 8.80 cm behind it, 0.4 cm short of the back wall. Its square lies 4 cm towards the lid, like the middle square, and is lit directly at every listed elevation.
- The 15 cm strip and the trough length are checked to match. They must be redrawn together if the length changes.
- Seen from the side over the end wall, the sight line to the trough square slopes down at about 58° and clears the trough rim. The model checks this for both bottles.
- Two other mounts were considered before the design was chosen. In a scratch trace, half a bottle lying along the lid sent less light into the box than the strip of flat lid it covers. Half a bottle standing upright on the lid was assessed from its opening alone: that opening is no wider than the lid strip it covers, so it cannot add light. The trough therefore sits inside the oven. It does not add light to the box. It gathers the light that falls on its opening onto one square.

Open limits: the bottle diameters and a straight side of at least 15 cm are assumptions, not measured local bottles. Kitchen foil, wrinkles and ribs on the bottle lose some light at each reflection. The trough covers 8 to 11 × 15 cm of black paper, so the oven air may warm a little less. The model predicts no winner. Whether rounded edges can be seen inside the trough through the film needs a physical trial. So does any glare from the trough and the lid towards the child's eyes, which the straight-ray model does not trace. The blind picture check and a child trial are also pending. Estimated extra cost is a reused bottle, a little more foil and tape and two more squares from the same bar, within the existing budget. No prices have been checked.

## 🔬 Checked science

- Black is the most effective absorber of radiation, so the black paper takes in more of the light than a pale surface would.[^1]
- A smooth mirror sends light off at one set angle, which is why the lid must be smooth foil to throw light into the box.[^2] The source describes a mirror, not kitchen foil. Crumpled foil is rough and would scatter the light instead, which the card's "Is the foil smooth?" check guards against.
- A closed car heats up in the sun because the hot dark parts heat the air trapped inside it.[^3]
- Cling film and cardboard keeping the warm air inside the box: unable to verify, because no readable source of an allowed kind describes plastic wrap or cardboard in a solar oven; the card says that warm air stays under the film and compares it with a closed car, where the source describes trapped heated air. The lab's design source, an article in Scientific American, is a magazine and not one of the allowed kinds.

## 📝 Changelog

- **v4.1** — Hold the foil lid with one long tape strip and a folded cardboard prop. Add the cardboard strip, ruler and scissors to the supplies. Set the time to 70–130 minutes and the picture guide to 8 steps.
- **v4.0** — Add a simpler start and a link to *Softening chocolate*. Set the time to 90 minutes instead of 75. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *Solar oven box* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Bottle trough*, with numbered pictures, adult marks and a print-size check, and update the supply list, update the adult help, adapt the challenges to the new build.
- **v1.0** — Introduce *Solar oven box* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 11.2 Heat, Specific Heat, and Heat Transfer, OpenStax Physics. <https://openstax.org/books/physics/pages/11-2-heat-specific-heat-and-heat-transfer>. "Black is the most effective absorber and radiator, and white is the least effective." Fetched 2026-12-15.

[^2]: 1.2 The Law of Reflection, OpenStax University Physics Volume 3. <https://openstax.org/books/university-physics-volume-3/pages/1-2-the-law-of-reflection>. "A mirror, on the other hand, has a smooth surface (compared with the wavelength of light) and reflects light at specific angles" Fetched 2026-12-15.

[^3]: During a Heat Wave, National Weather Service, NOAA. <https://www.weather.gov/safety/heat-during>. "give off long wave radiation, which then heats the air trapped inside a vehicle" Fetched 2026-12-15.
