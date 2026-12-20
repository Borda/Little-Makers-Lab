# 🧪 Catching rain

## 🔍 Trial design

Compare the volume caught under three equal sweeps, rotating bowl positions to sample uneven spray. Reused bowls are enough. Estimated consumables CZK 0–10. An existing watering can and jug are reusable. Read approximate openings from the ruler and label results by the actual sizes. Repeatable capture ratios require a physical test of the spray. This card uses tabletop tap water.

## 📚 Sources

The [National Weather Service description of a standard rain gauge](https://www.weather.gov/iwx/coop_8inch) relates catch area to collected volume and depth. The lab compares volumes from different openings and leaves calibration to the separate rain-gauge lab.

## 📐 Geometry

Run `make model rain-catcher` from the repository root. The model checked openings of 8, 12 and 16 cm at a common 4.5 cm height, with clearance in every rotated tray position.

## 🖨️ Czech proof

Checked the standalone illustrated and vector A4 pages in `build/labs/cs/rain-catcher.pdf` and `build/labs/vector/cs/rain-catcher.pdf`, including diagram labels, navigation and comparison panels. English was checked against the Czech source. Physical trials, printing and child trials remain pending.

## 🔬 Checked science

- A rain gauge catches rain over a known opening area, so a wider opening collects more water: a funnel of larger area than the measuring tube turns 1 inch of rain into 10 inches of depth.[^1] The card also assumes the spray falls equally thickly over the row; the NWS page does not test that, so the lab rotates the bowls.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Catching rain* and revise the trial instructions.
- **v1.1** — Shorten the card wording and add a checked rain-gauge source with adult roles.
- **v1.0** — Split drawing sources onto one element per line. Rendered artwork is unchanged.
- **v1.0** — Introduce *Catching rain* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 8 inch Rain Gage, National Weather Service. <https://www.weather.gov/iwx/coop_8inch>. "1 inch of rainfall fills the measuring tube to a depth of 10 inches." Fetched 2026-12-15.
