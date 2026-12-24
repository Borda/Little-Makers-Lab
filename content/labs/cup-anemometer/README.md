# 🍃 Cup anemometer

How often does the red cup come back in one minute? Ages 7–12, about 40 minutes. An adult cuts the two card strips, pins the cross and chooses the outdoor place; the child does the rest. The crossed cups let the child compare counts in a sheltered and an exposed spot. The [weather vane](../wind-vane/README.md) then shows where the air comes from.

## 🧪 Family trial

Use four clean, matching paper cups 5 cm across and 5 cm deep, two corrugated card strips of 20 × 2 cm, clear tape, a blunt eraser pencil about 14 cm long, a 15 mm pin and 200 g of modelling clay. Dot each strip in the middle and 2 cm from both ends. Clear tape keeps the middle dot in view for the pin. Tape each cup on its side over an outer dot with the rim lined up with the edge of the arm. Turn an empty arm away from you each time, so every opening faces the same way round. One cup is coloured red as the racer. An adult pierces the centre, widens the hole a little by circling the pin, buries the tip in the eraser and leaves about 1 mm under the head. Turn the rotor by hand before testing and stop if a cup or the pin loosens. Remove the pin for storage.

Choose one spot sheltered by a wall or bush and one open spot. Stand the rotor on the same chair or stool each time and keep your body out of the airflow. Hold the racer in front of you with one finger, start the stopwatch and let go. Count every return during one minute, including zero if the cup stays still. Compare the open spot between two sheltered readings. A difference between the two runs in shelter can show that the air itself changed. If the racer turns too fast to count, count for 10 seconds in all three rows.

Check the site and [ČHMÚ weather warnings](https://www.chmi.cz/-/jak-poznam-ze-se-blizi-bourka-povoden-nebo-vichrice) with an adult. Choose the indoor version early in strong wind or when storms are expected. If you hear thunder, go inside immediately and leave the rotor until weather is safe. For the indoor variant and the fanning challenge use the same position and height in all three trials. Have a partner use a large piece of card to fan the cups only during the middle minute. Keep the card clear of the rotor and keep objects away from the cups. See also [National Weather Service lightning guidance](https://www.weather.gov/safety/lightning-safety-overview).

This adapts the [National Weather Service four-cup build](https://www.weather.gov/media/ohx/PDF/Anemometer.pdf) with crossed card strips, taped cups and an eraser bearing. Air pushes more strongly on the open side of the cup. With cups arranged around the cross, that difference drives the turn. The [US Department of Energy activity](https://www.arm.gov/resources/outreach/lessonplans/build_an_anemometer_instructions.pdf) also counts one marked cup for one minute. Counts from the same rotor compare local movement. A wind speed in m/s requires measurement against a calibrated instrument.

**Estimated budget.** CZK 0–40 with reused card and paper cups. Borrow scissors, marker and stopwatch. No purchases or current prices recorded.

## 📐 Geometry

The [model](scripts/cup_anemometer.py) uses [centimetres](dimensions.yaml) and checks each rim on its matching arm, open bores in both arms and room for the four cups as the rotor turns. It measured 4.60 cm minimum separation between cup bounding rectangles, 0.80 cm of pin embedment and 0.10 cm head slack. The model fixes cup sizes and represents the tape as bands. The adult widens the pin hole, which is 1.2 mm in the model. Cup attachment, pencil bearing friction, turning in a light breeze, print readability and usability still need a family trial.

## 🔬 Checked science

- Wind blowing into the cups turns the rotor.[^1] A cup has a separate drag coefficient for its hollow side and its rounded side, which is why the openings are pushed harder than the bases.[^2] The sources give the cause as a formula, not a plain sentence, so the card's "openings push harder than bases" is a simplified model.
- A faster wind spins the rotor faster.[^3] Only a calibrated standard instrument has a rotation rate in a fixed ratio to wind speed.[^4] A paper-cup cross from card compares places and never gives metres per second.
- Cup anemometers stand at the top of a mast.[^7]
- Counting the turns of one marked cup for one minute is a standard classroom way to compare wind.[^5]
- When you hear thunder, go inside at once.[^6]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Weather vane*. Set the suggested age to 7–12 instead of 8–12. Set the time to 40 minutes instead of 30. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Centre the cross and line up the cups* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Cup anemometer* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.2** — Shorten the English text, clarify the wind reason and add checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cup anemometer* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: How we measure wind, Met Office. <https://weather.metoffice.gov.uk/guides/observations/how-we-measure-wind>. "The wind blowing into the cups causes the spindle to rotate." Fetched 2026-12-24.

[^2]: The Cup Anemometer, a Fundamental Meteorological Instrument for the Wind Energy Industry. Research at the IDR/UPM Institute, Sensors (Basel) 2012;12:6198-6217, Universidad Politécnica de Madrid, hosted by PubMed Central. <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4279541/>. "c D 1 (concave side) and c D 2 (convex side) are the aerodynamic drag force coefficients of the cups" (symbols spaced as on the page). Fetched 2026-12-15.

[^3]: Building Your Own Anemometer, National Weather Service. <https://www.weather.gov/media/ohx/PDF/Anemometer.pdf>. "Simply put, the faster an anemometer spins, the faster the wind is." Fetched 2026-12-15.

[^4]: How we measure wind, Met Office. <https://weather.metoffice.gov.uk/guides/observations/how-we-measure-wind>. "the rate of rotation is proportional to the speed of the wind to a sufficiently close approximation" Fetched 2026-12-24.

[^7]: How we measure wind, Met Office. <https://weather.metoffice.gov.uk/guides/observations/how-we-measure-wind>. "The anemometer and wind vane are each attached to a horizontal supporting arm at the top of a 10 m mast." Fetched 2026-12-24.

[^5]: Build an Anemometer, Atmospheric Radiation Measurement (ARM) user facility, US Department of Energy. <https://www.arm.gov/resources/outreach/lessonplans/build_an_anemometer_instructions.pdf>. "the other counts how many times the red colored cup goes by in one minute." Fetched 2026-12-15.

[^6]: Overview: Lightning Safety, National Weather Service. <https://www.weather.gov/safety/lightning-safety-overview>. "If the sky looks threatening or if you hear thunder, get inside a safe place immediately." Fetched 2026-12-15.
