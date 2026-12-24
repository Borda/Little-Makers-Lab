# ☀️ Comparing dark and light surfaces

Which paper warms the thermometer underneath more when the same sunlight reaches both? The UCAR surface-albedo activity places thermometers under light and dark areas of a photograph and asks readers to avoid casting shadows.[^3] Our adaptation uses matched black and white paper squares in sunlight. The child compares paired readings.

## 🧪 Family trial

Use a flat indoor table where sunlight enters through a closed window. Keep clear of heaters. Start with two matte paper squares of equal size and thickness. The child cuts the white one and draws round it on the black paper, so both match. Tape only their top corners beside each other on one piece of cardboard. Wrap a strip of tape around each probe 5 cm from its tip. When the strip reaches the near edge of the paper, the tip lies at its centre. Keep both thermometers' sensing ends in contact with the centres of the undersides and leave the displays uncovered. Use the same thermometer model for both sides.

Allow about five minutes in shade. If a steady offset remains between the thermometers, note it and subtract it from the higher-reading one. Then move the cardboard into a patch of direct sunlight and time four minutes. Confirm that both papers receive the same light throughout. Read the displays without shading either paper. Return the setup to shade until the readings agree again, then repeat twice. Restart a trial if a shadow crosses either square, and postpone if the light is uneven. The challenge for ages 10–12 swaps the white square for a coloured one of the same size and measures the new gap. The 40 minutes cover about 10 minutes of preparation, three waits of about 5 minutes in shade and three four-minute runs. Record ties as observed. Paper finish, sensor contact and light conditions can affect the difference.

## 🧑 Safety and supplies

The child cuts, tapes, reads, times and records. An adult holds the thermometer while the child marks it, slides the probes in and handles any pointed ends. Look at the papers and displays. Follow the [RNIB advice to avoid looking directly at the sun](https://www.rnib.org.uk/your-eyes/how-to-keep-your-eyes-healthy/protect-your-eyes-from-the-sun/).

Reuse cardboard and borrow the probe thermometers. Paper and tape cost an estimated CZK 0–10 from household supplies. If suitable thermometers are unavailable, use the easier start on the card and compare how warm both papers feel after four minutes of equal sunlight indoors. An adult checks the samples before the child touches them. That version gives a qualitative observation.

## 📐 Model

The [geometry check](scripts/dark_surface.py) measured two 10 cm squares spaced 1.4 cm apart on a 24 × 18 cm board. The sensing tips touch the underside at each square's centre and each paper clears the matching display housing by 0.6 cm. The tape mark on each probe ends exactly at the near edge of its paper. The [dimensions](dimensions.yaml) describe the depicted setup. The model establishes fit. The four-minute response, physical setup, print proof and child-led trial remain to be tested.

## 🔬 Checked science

- Dark surfaces absorb most of the sunlight that reaches them and contribute to warming.[^1] The figure is for land surfaces, so it supports the direction of the effect, not the size of the difference between two paper squares.
- Light surfaces reflect most of the sunlight, so they absorb little.[^2] The figure is for ice and snow, so it is a guide for white paper, not a measured value for it.
- A roof that reflects more sunlight takes in less heat from the sun.[^4] The card uses this as its everyday case.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Solar water heater*. Set the time to 40 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Dark and light paper* and revise the trial instructions.
- **v1.2** — Explain how the paper test adapts UCAR’s surface temperature activity.
- **v1.2** — Cite the University of Alaska Museum of the North for comparing black and white surfaces.
- **v1.2** — Add checked-science sources for dark and light surface absorption.
- **v1.1** — Shorten the English title and copy to fit the printable layout.
- **v1.0** — Introduce *Comparing dark and light surfaces* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: Looking Into Surface Albedo, UCAR Center for Science Education, steps 5 and 9. <https://scied.ucar.edu/activity/looking-surface-albedo>. "One thermometer bulb should be under a section of light-colored ice and the other thermometer bulb under a section of dark red land." Fetched 2026-12-20.

[^1]: Looking Into Surface Albedo, UCAR Center for Science Education. <https://scied.ucar.edu/activity/looking-surface-albedo>. "Dark-colored land surfaces, are strongly absorptive and contribute to warming, reflecting only 10-20% of the incoming solar energy." Fetched 2026-12-15.

[^2]: Looking Into Surface Albedo, UCAR Center for Science Education. <https://scied.ucar.edu/activity/looking-surface-albedo>. "Light-colored ice and snow are very weakly absorptive, reflecting 80-90% of incoming solar energy." Fetched 2026-12-15.

[^4]: Using Cool Roofs to Reduce Heat Islands, US EPA. <https://www.epa.gov/heatislands/using-cool-roofs-reduce-heat-islands>. "A cool roof absorbs and transfers less heat from the sun to the building compared with a more conventional roof." Fetched 2026-12-24.
