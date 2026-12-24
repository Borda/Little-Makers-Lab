# 🥚 Mystery egg

Ages 7–12 with an adult, about 20 minutes plus a few minutes of adult preparation. What happens when you spin an egg, stop it for a moment with a fingertip and let go? A raw egg and a hard-boiled egg look the same from outside. An adult boils one egg in advance, lets it cool and marks both with dots without saying which is which. The child spins one egg at a time on a plate, stops it for about one second and watches whether it starts turning again, then guesses which egg has liquid inside. The [geological core](../geological-core/README.md) shows layers that were drilled out. Here nothing is opened: the child infers the state of the inside from how the outside moves, as seismologists did for the Earth's core.

## 🧪 Family trial

Use a table indoors. Provide two hen's eggs of the same size, a flat plate about 25 cm across, a kitchen bowl and a marker.

1. An adult boils one egg for about 10 minutes, lets it cool, then marks one egg with one dot and the other with two dots. The adult does not say which is raw.
2. The child lays the egg with one dot on its side in the middle of the plate. The other egg waits in the bowl.
3. The child puts both index fingers on the egg, one at each end, moves them quickly in opposite directions, then lets go.
4. The child touches the spinning egg from above, stops it, says "one" and lifts the finger. The child counts how long it keeps turning.
5. Repeat with the egg with two dots, then repeat the first egg. Keep the plate, the place on the plate, the way of spinning and the stop time the same. The only difference between the trials is what is inside the shell.
6. The adult cracks the egg the child calls raw into the bowl. Wash hands.

A shell that was held for a long time can stay stopped, so the touch is brief. The challenge for ages 10–12 asks for 5 s instead of 1 s; the result is for the child to find, and no result is recorded here.

**Why it works.** The shell stops under the finger but the liquid inside is still turning, so it drags the shell and sets it turning again. In a hard-boiled egg the contents are solid and stop with the shell. Moffatt and Shimomura describe the related rise of a spinning hard-boiled egg onto its end, but this lab uses only the stop-and-release test. **The Earth link.** Seismologists inferred a liquid outer core from earthquake waves: shear waves do not pass through it (Oldham 1906; Lehmann 1936 found the solid inner core). **Where the model stops.** Nobody can spin the Earth with a finger. The egg shows how motion can reveal liquid; it does not show how the core is made, what it is made of, or how earthquake waves are recorded.

**Safety.** Raw egg can carry bacteria on the shell, so wash hands after touching it, keep it away from food and bin a cracked egg. Spin on a plate so a cracked egg stays contained. The adult boils the egg and the child never handles hot water.

**Estimated budget.** About CZK 10 for two eggs. Borrow the plate, bowl and marker. This is a planning estimate with no purchase or price survey.

**Sources.** Cited by author and title; none was fetched or re-read while drafting, so check them before relying on a detail.

- Oldham, R. D. (1906). The constitution of the interior of the Earth, as revealed by earthquakes. *Quarterly Journal of the Geological Society* 62.
- Lehmann, I. (1936). P′. *Publications du Bureau Central Séismologique International* A14.
- Moffatt, H. K. and Shimomura, Y. (2002). Spinning eggs: a paradox resolved. *Nature* 416.

## 🔬 Checked science

- When both eggs are stopped and released, the hard-cooked egg stays still and the raw egg starts spinning again.[^1]
- The raw egg restarts because the liquid inside kept moving when the shell stopped, and it drags the shell along.[^2]
- Background, not on the card: earthquake shear waves are stopped by Earth's liquid outer core, which is how scientists know it is liquid.[^3] The egg only shows the idea that motion can reveal liquid, not how the core is built (simplified).
- A fresh egg with a clean, uncracked shell can still carry Salmonella.[^4]
- After touching raw egg, wash hands, tools and surfaces with hot, soapy water.[^5]

## 📐 Geometry

The [model](scripts/spinning_eggs.py) reads [centimetres](dimensions.yaml). The sizes are design estimates for a medium hen's egg, a dinner plate and a kitchen bowl, not measurements of one set of items. Running `make model spinning-eggs` measured:

| Check                             | Result                                        |
| --------------------------------- | --------------------------------------------- |
| Egg on plate                      | 5.7 cm long, 4.40 cm wide and high            |
| Contact with the plate well       | 0.000 cm gap (lies on the flat well)          |
| Spin circle of the egg            | 5.70 cm across                                |
| Clearance from spin circle to rim | 5.65 cm of flat well (required at least 2 cm) |
| Waiting egg in the bowl           | 1.13 cm closest approach to the bowl wall     |
| Bowl to plate                     | 2.8 cm apart                                  |
| Marker to plate                   | 5.0 cm apart                                  |
| Plate                             | 25 cm across                                  |

The egg is a Hügelschäffer egg lying on its side. Both eggs carry their dots on top. The checks establish static fit only. The spin, the liquid inside, whether the liquid restarts the shell, how long it keeps turning and completion by a child need a physical trial. No motion simulation or family results are recorded.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Geological core sample*. Set the suggested age to 7–12 instead of 5–12. Redraw the illustrations in the shared style. Revise the steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Mystery egg* and revise the trial instructions.
- **v1.0** — Introduce *Mystery egg* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Science of Eggs: Take an Egg for a Spin, Exploratorium. <https://annex.exploratorium.edu/cooking/eggs/activity-spin.html>. "The hard-cooked egg will remain stationary, but the raw egg will start spinning again." Fetched 2026-12-15.

[^2]: Science of Eggs: Take an Egg for a Spin, Exploratorium. <https://annex.exploratorium.edu/cooking/eggs/activity-spin.html>. "The moving liquid starts the shell moving again." Fetched 2026-12-15.

[^3]: Seismic Shadow Zones: S wave shadow zone, IRIS (Incorporated Research Institutions for Seismology). <https://www.iris.edu/hq/inclass/animation/206>. "S waves are stopped by the liquid outer core." Fetched 2026-12-15.

[^4]: Egg safety, Health Canada. <https://www.canada.ca/en/health-canada/services/meat-poultry-fish-seafood-safety/eggs.html>. "Salmonella can sometimes get inside an egg or it can already be inside an egg when it is laid." Fetched 2026-12-20.

[^5]: Eggs and Egg Products, University of Connecticut. <https://foodsafety.uconn.edu/eggs-and-egg-products/>. "Wash your hands and all utensils, counters and cutting boards with hot water and soap before and after preparing eggs." Fetched 2026-12-20.
