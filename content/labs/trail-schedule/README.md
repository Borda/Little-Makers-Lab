# 🧪 Time for a hike

## 🔍 Trial design

A 20 × 2 cm paper time line holds ten equal boxes of 5 minutes from a fictional 9.00 departure to a 9.50 bus. Loose paper pieces stand for a first walk of 15 minutes (6 cm), a second walk of 20 minutes (8 cm) and up to three breaks of 5 minutes (2 cm each). The child keeps both walks fixed and adds one break at a time, so the second walk visibly slides later. Breaks of 5, 10 and 15 minutes leave 10, 5 and 0 minutes. The pictures never show these results. This arithmetic model does not estimate terrain or walking speed.

A child of 7 draws, colours and cuts the pieces alone. The adult only explains the first box. Allow about 5 minutes for the time line, 10 for the pieces and 5 for the three plans. Paper and pencils are usually at home.

## 📚 Sources

The [National Park Service hiking guidance](https://www.nps.gov/articles/hiking-safety.htm) motivates planning in advance and agreeing on a turnaround time. The activity models an arrival deadline on paper with invented timings.

## 📐 Geometry

Run `make model trail-schedule` from the repository root. The model checks that both walks fill whole boxes, that the 20 cm line fits a landscape A4 sheet and that three breaks still fit the line. It reports spare times of 10, 5 and 0 minutes for breaks of 5, 10 and 15 minutes.

## 🖨️ Czech proof

Checked the illustrated and vector A4 pages in `build/labs/cs/trail-schedule.pdf` and `build/labs/vector/cs/trail-schedule.pdf`. Physical trials, printing and child trials remain pending.

## 🔬 Checked science

- Hikers should set a turnaround time and stick to it, which is why the card works back from a fixed arrival time.[^1] The card uses invented times and simple arithmetic, so it does not estimate real walking speed or terrain.
- Watching the clock matters because a late finish can leave hikers outside in the dark.[^2] The 9.50 deadline on the card is fictional.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Can you make the connection?*. Set the time to 20 minutes instead of 15. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Time for a hike* and revise the trial instructions.
- **v1.2** — Show both walking sections before counting the spare time.
- **v1.1** — Add checked hiking-turnaround sources behind each claim.
- **v1.0** — Split drawing sources onto one element per line. Rendered artwork is unchanged.
- **v1.0** — Introduce *Time for a hike* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Hike Smart, U.S. National Park Service. <https://www.nps.gov/articles/hiking-safety.htm>. "Set a turn around time if your trip is taking longer than planned". Fetched 2026-12-20.

[^2]: Hike Smart, U.S. National Park Service. <https://www.nps.gov/articles/hiking-safety.htm>. "so you don’t get stuck outside in the dark." Fetched 2026-12-20.
