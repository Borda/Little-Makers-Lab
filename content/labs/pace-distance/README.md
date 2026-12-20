# 👣 Distance by footsteps

Measure a 5 m calibration stretch on a dry, level permitted site. A clear hallway works when there is room to walk past both ends. Check local rules and weather. Choose a place away from traffic, water and trip hazards. If conditions change, stop and go indoors. Remove the tape or chalk marks after the activity. Estimated cost for reused paper and removable tape is CZK 0–20. Borrow a tape measure that reaches both stretches or mark the test stretch so the one at hand will reach.

## 🧪 Calibrate and repeat

For both calibration walks and all test trials, start with toes at the line. Count the first landing after the start as one and include the first footfall at or beyond the finish. Natural steps help keep the conversion comparable. An adult can help divide 10 m by the total calibration count. If the total is 20 steps, for example, use 0.50 m per step. Walk the same test stretch three times and record each estimated distance before measuring that stretch with the tape. A count to the first footfall beyond the line rounds the result to a whole step.

## 📐 Geometry

The [model](scripts/pace_distance.py) includes two lanes scaled 1:20. Start and finish tape marks span 25 cm and 30 cm for an example 5 m calibration and 6 m test. The mesh checks measure both spans and confirm that each demonstration step is off the previous footprint, every footprint stays inside its lane and the final footfalls reach the line. The scene displays the 10-step calibration and 12-step example only. Real step lengths, accuracy, print and child trials are pending.

## 📚 Sources

- [NC State Extension’s pacing exercise](https://content.ces.ncsu.edu/using-a-compass-and-pacing) counts a pair of steps as one pace. The family trial uses a shorter, level course and counts each footfall.
- Site checks follow the [project's outdoor instructions](../../guide/langs/en.md#-taking-the-workshop-outside).

## 🔬 Checked science

- Step length equals a known distance divided by the number of steps, and distance equals steps times step length.[^1] The calculation uses the same unit for calibration and measurement.
- A walker can estimate an unknown distance by counting their steps after measuring a representative step length on a known route.[^2] The source defines a pace as two steps. The card counts each step and uses the matching step length.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Distance by footsteps* and revise the trial instructions.
- Source step calibration for estimating distance.
- **v1.2** — Replace inaccessible sources for *Distance by footsteps* and update the supporting notes.
- **v1.2** — Switch the pace estimates to centimetres and add checked-science notes.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Distance by footsteps* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Using a Compass and Pacing, NC State Extension. <https://content.ces.ncsu.edu/using-a-compass-and-pacing>. "Record the number of paces, and then multiply by the length of your pace." Fetched 2026-12-15.

[^2]: Using a Compass and Pacing, NC State Extension. <https://content.ces.ncsu.edu/using-a-compass-and-pacing>. "pacing is a simple means of measuring linear distance by walking." Fetched 2026-12-16.
