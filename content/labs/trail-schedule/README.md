# 🧪 Time for a hike

## 🔍 Trial design

Represent walking, rests and a fixed deadline with equal-width cells. For the fictional 09:00 departure and 09:50 deadline, the control holds travel times at 15 and 20 minutes. The 5-, 10- and 15-minute breaks leave 10, 5 and 0 minutes. This arithmetic model does not estimate terrain or walking speed. Reused paper and pencils cost an estimated CZK 0–20 per trial.

## 📚 Sources

The [National Park Service hiking guidance](https://www.nps.gov/articles/hiking-safety.htm) motivates planning in advance and agreeing on a turnaround time. The activity models an arrival deadline on paper with invented timings.

## 📐 Geometry

Run `make model trail-schedule` from the repository root. The model fitted 10 cells per row on the worksheet. The margins for 5, 10 and 15 minutes of rest were 10, 5 and 0 minutes.

## 🖨️ Czech proof

Checked the standalone illustrated and vector A4 pages in `build/labs/cs/trail-schedule.pdf` and `build/labs/vector/cs/trail-schedule.pdf`, including diagram labels, navigation and comparison panels. English was checked against the Czech source. Physical trials, printing and child trials remain pending.

## 🔬 Checked science

- Hikers should set a turnaround time and stick to it, which is why the card works back from a fixed arrival time.[^1] The card uses invented times and simple arithmetic, so it does not estimate real walking speed or terrain.
- Watching the clock matters because a late finish can leave hikers outside in the dark.[^2] The 09:50 deadline on the card is fictional.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Time for a hike* and revise the trial instructions.
- **v1.2** — Show both walking sections before counting the spare time.
- **v1.1** — Add checked hiking-turnaround sources behind each claim.
- **v1.0** — Split drawing sources onto one element per line. Rendered artwork is unchanged.
- **v1.0** — Introduce *Time for a hike* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Hike Smart, U.S. National Park Service. <https://www.nps.gov/articles/hiking-safety.htm>. "Set a turn around time if your trip is taking longer than planned". Fetched 2026-12-20.

[^2]: Hike Smart, U.S. National Park Service. <https://www.nps.gov/articles/hiking-safety.htm>. "so you don’t get stuck outside in the dark." Fetched 2026-12-20.
