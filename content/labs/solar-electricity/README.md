# ☀️ Solar power station

Slide opaque cardboard across the photovoltaic strip of one closed, intact, solar-only calculator. Keep its position, light, viewing angle and five-second observation interval the same. Read a single digit with the strip uncovered, half covered and fully covered. If the starting digit fails to appear, find stable brighter daylight at the indoor table and begin again. Stop and restart if the light changes. Align the edge of the card with the midpoint using the ruler. Keep the display clear. The readable fraction depends on the device and lighting.

## 🧪 Family trial

Check the manual with an adult so a backup cell cannot keep the display on. Keep the calculator closed and dry by a closed window. Use ambient daylight and look at the display, away from the Sun. If a solar-only calculator is unavailable, predict first and then read the example drawings. The example is illustrative data for comparison, with no measured brightness threshold. Cardboard reused from packaging costs approximately CZK 0–10. Borrow a solar-only calculator and household pencil and ruler if available. No purchases recorded.

## 📐 Geometry

The [model](scripts/solar_electricity.py) represents a 7.60 × 11.60 cm calculator with a 4.00 cm photovoltaic strip. The mask covers lengths of 0.00, 2.00 and 4.00 cm and clears the display by 0.35 cm in all three trials. The opening shows the half-covered pose and one possible display result. Electrical performance, child use and print trials remain pending.

## 📚 Sources

- [Casio solar calculator manual](https://support.casio.com/pdf/004/fx82SOLAR_E.pdf) distinguishes solar-only from dual-power models and describes power from available light.
- [Family workshop guidance](../../guide/langs/en.md) covers safe preparation. The closed-case activity uses light as its only external energy source.

## 🔬 Checked science

- A solar cell converts light directly into electricity.[^1]
- The more light the cell gets, the more electricity it makes, and a panel with more cell area makes more.[^2][^3] Simplified model: the card treats a half-covered strip as half the light, and the source gives no threshold for when a calculator display fades, so the readable fraction depends on the device and lighting.
- Light that does not reach the cell, as under the cardboard, gives no energy to that part of the cell.[^4] Simplified model: the cardboard blocks light only over the covered part of the strip.
- A bigger solar panel makes more electricity, the everyday example on the card.[^3]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Solar power station* and revise the trial instructions.
- **v1.1** — Add checked-science sources, drop the ruler and replace the card steps with a folding method.
- **v1.0** — Introduce *Solar power station* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Photovoltaics and electricity, U.S. Energy Information Administration. <https://www.eia.gov/energyexplained/solar/photovoltaics-and-electricity.php>. "A photovoltaic (PV) cell, commonly called a solar cell, is a nonmechanical device that converts sunlight directly into electricity." Fetched 2026-12-15.

[^2]: Solar Photovoltaic Cell Basics, U.S. Department of Energy. <https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics>. "The amount of electricity produced from PV cells depends on the characteristics of the light (such as intensity and wavelength)" Fetched 2026-12-15.

[^3]: Photovoltaics and electricity, U.S. Energy Information Administration. <https://www.eia.gov/energyexplained/solar/photovoltaics-and-electricity.php>. "Electricity-generating capacity for PV panels increases with the number of cells in the panel or in the surface area of the panel." Fetched 2026-12-15.

[^4]: Photovoltaics and electricity, U.S. Energy Information Administration. <https://www.eia.gov/energyexplained/solar/photovoltaics-and-electricity.php>. "Only the photons that are absorbed provide energy to generate electricity." Fetched 2026-12-15.
