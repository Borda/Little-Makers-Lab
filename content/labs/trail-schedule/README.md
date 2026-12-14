# 🧪 Time for a hike

## 🔍 Trial design

Represent walking, rests and a fixed deadline with equal-width cells. For the fictional 09:00 departure and 09:50 deadline, the control holds travel times at 15 and 20 minutes. The 5-, 10- and 15-minute breaks leave 10, 5 and 0 minutes. This arithmetic model does not estimate terrain or walking speed. Reused paper and pencils cost an estimated CZK 0–20 per trial.

## 📚 Sources

The [National Park Service hiking guidance](https://home.nps.gov/articles/hiking-safety.htm) motivates planning in advance and agreeing on a turnaround time. The activity models an arrival deadline on paper with invented timings.

## 📐 Geometry

Run `make model trail-schedule` from the repository root. The model fitted 10 cells per row on the worksheet. The margins for 5, 10 and 15 minutes of rest were 10, 5 and 0 minutes.

## 🖨️ Czech proof

Checked the standalone illustrated and vector A4 pages in `build/labs/cs/trail-schedule.pdf` and `build/labs/vector/cs/trail-schedule.pdf`, including diagram labels, navigation and comparison panels. English was checked against the Czech source. Physical trials, printing and child trials remain pending.

## 📝 Changelog

- **v1.0** — Split drawing sources onto one element per line. Rendered artwork is unchanged.
- **v1.0** — Introduce *Time for a hike* with Czech and English instructions, printable illustrations and a 3D assembly model.
