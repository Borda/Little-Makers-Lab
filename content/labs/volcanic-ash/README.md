# 🌋 Volcanic ash trail

Ages 7–12, about 20 minutes, no adult step beyond printing. After an eruption, ash fell on some villages around a volcano. Which way did the wind blow? The child colours the villages listed for each eruption, sees that they lie in one trail and draws a ruler line from the volcano through all three villages to read the wind direction from the numbers on the map rim. The friend game reverses the task: a friend circles villages for a secret wind and the child finds the number.

The closest labs are [sand dunes](../sand-dunes/README.md) in the same chapter and the wind-borne paper seeds in the plants chapter. Sand dunes compares how many paper grains settle behind an obstacle. The seeds compare how far a falling seed drifts. Here the child reads the direction of the wind from the shape of a deposit on a map, which neither of them asks.

## 🧪 Family trial

Work at a table. Print the map sheet (the last page of the PDF) at 100% and check that the square measures 5 × 5 cm. Provide red, blue and green coloured pencils, a ruler of at least 15 cm and a pencil.

1. Find only the first village of the red row on the map. Guess the rim number the wind blew towards and write the guess in the table. One village leaves the answer open; the other two test the guess.
2. Colour the villages in the red row.
3. Lay the ruler edge on the dot in the volcano and turn it until it crosses all three red villages. Draw a pencil line from the dot through the villages to the rim. Write down the nearest rim number. The line runs only towards the villages, so the opposite number cannot be read by mistake.
4. Repeat with the blue row and then the green row, always guessing first. Compare each guess with the number.

The three eruptions are three trials on the same map with the same volcano, villages, ruler and read-off rule; only the hidden wind changes. The rim numbers work like a clock face, so the directions need no compass letters and read the same in every language. The direction is where the wind blew *towards*, matching the outline sentence.

For the friend game, the friend secretly picks a rim number, lays the ruler towards it and draws three new villages in pencil along its edge. The child finds the number and the friend checks it. Erase the pencil villages to play again. The printed map has too few villages near the other numbers to circle existing ones, so the friend draws new ones.

The read-off is an angle, so any print scale or a copy traced against a window works; the 100% print and the square only keep the sheet the intended size. On a black-and-white print the three row dots look alike. The rows run top to bottom in the same order as the table: red, blue, green.

**Design choice.** The replacement notes suggested a physical flour or ash fall. It was not used: a fan blowing a falling powder sits close to sand dunes in the same chapter and adds mess, while the family-approved outline asks for a map, coloured pencils and a ruler. The map is fictional, with no real places or names. The family can add a physical fall as a later challenge if a trial shows the paper version feels like a worksheet.

**Why the trail forms.** Ash takes a long time to fall from an eruption cloud, and the wind carries it sideways during the fall, so deposits stretch downwind of the vent. The sources are listed below. The map leaves out the height of the eruption cloud, the size of the grains and wind that changes with height and time. Real deposits are thickest near the vent and thin with distance; the map only says whether ash fell on a village.

**Safety.** There is no physical hazard. Keep pencils away from children under three.

**Estimated budget.** About CZK 3 for one printed page. Coloured pencils, a ruler and a pencil are borrowed household tools. These are planning estimates with no purchases or price survey.

## 🔬 Checked science

- Wind direction and speed affect where ash from an eruption falls.[^1]
- Light, small ash fragments are blown farther by the wind than heavy ones.[^2]
- After the 1980 Mount St. Helens eruption the heaviest ash fell in a swath downwind of the volcano.[^3] The same page reports a second thick area about 195 miles away, so one straight trail is a simplified model.
- Smoke drift shows which way the wind blows, as the card says of chimney smoke.[^4]
- Wind speed and direction change with height and distance, so the flat map leaves out real wind.[^5]

## 📐 Geometry

The [model](scripts/volcanic_ash.py) reads [centimetres](dimensions.yaml) and checks the printed [map sheet](drawings/craft.svg) against the same numbers. The vector opening leaves out the village letters, which would be too small to read there. The [cause drawing](drawings/trail.svg) beside the explanation is a side view and not to scale. The printable SVG and the cover were drawn from `dimensions.yaml` at 1 cm = 10 mm. Running `make model volcanic-ash` measured:

| Eruption | Villages with ash | Mean bearing (degrees) | Rim number read off | Farthest village from volcano (cm) |
| -------- | ----------------- | ---------------------- | ------------------- | ---------------------------------- |
| Red      | B, G, K           | 59.7                   | 2                   | 5.0                                |
| Blue     | C, H, M           | 210.0                  | 7                   | 4.9                                |
| Green    | E, J, O           | 329.7                  | 11                  | 5.2                                |

- The map has 16 villages; the closest pair is 1.62 cm apart, above the 1.2 cm minimum for colouring and labels.
- A village counts as ash-covered when its bearing lies within 10 degrees of the wind bearing. No village lies between 10 and 25 degrees of any wind, so each trail is unambiguous. Rim numbers are 30 degrees apart, and every mean bearing lies within 0.3 degrees of its number.
- The three wind bearings are at least 60 degrees apart. A straight edge from the volcano dot to each rim number crosses all three villages of its trail.
- The sheet is 17 × 21.5 cm with the 6.2 cm rim, numbers at 7 cm, the eruption lists and the 5 × 5 cm calibration square. The villages and lists on the SVG match the model.

The checks establish that the map reads off correctly. Whether a seven-year-old can lay the ruler across all three villages, and whether the guesses differ from the read-off, needs a family trial.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Spreading sea floor*. Redraw the illustrations in the shared style. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Volcanic ash trail* and revise the trial instructions.
- **v1.0** — Introduce *Volcanic ash trail* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Preliminary Volcano-Hazard Assessment for Augustine Volcano, Alaska, U.S. Geological Survey, section "Volcanic Ash Fallout and Volcanic Bombs". <https://pubs.usgs.gov/of/1998/0106/report.pdf#page=20>. "wind direction and speed will control the movement of the ash plume" Fetched 2026-12-20.

[^2]: Impacts and Mitigation: Ash Particle Size, USGS Volcano Hazards Program. <https://volcanoes.usgs.gov/volcanic_ash/ash_particle_size.html>. "progressively lighter, smaller fragments are blown farther from the volcano by wind". Fetched 2026-12-15.

[^3]: Ash eruption and fallout (Mount St. Helens), U.S. Geological Survey. <https://pubs.usgs.gov/gip/msh/ash.html>. "The heaviest ash deposition occurred in a 60-mile-long swath immediately downwind of the volcano." Fetched 2026-12-15.

[^4]: Beaufort Wind Scale, National Weather Service Miami. <https://www.weather.gov/mfl/beaufort>. "Direction of wind shown by smoke drift, but not by wind vanes." Fetched 2026-12-15.

[^5]: Aviation Weather Handbook (FAA-H-8083-28A), Federal Aviation Administration, section 27.3.2.9.4. <https://www.faa.gov/sites/faa.gov/files/FAA-H-8083-28A_FAA_Web.pdf#page=430>. "a rapid change in horizontal wind speed and/or direction, with distance and/or a change in vertical wind speed and/or direction with height." Fetched 2026-12-20.
