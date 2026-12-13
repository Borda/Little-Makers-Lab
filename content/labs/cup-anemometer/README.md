# 🍃 Cup anemometer

Where does a marked cup complete more turns in one minute? Ages 8–12 with an adult, about 30 minutes. The [weather vane](../wind-vane/README.md) indicates where the air comes from. The crossed cups let the child compare rotation rates at different sheltered and exposed spots.

## 🧪 Family trial

Use four clean, matching paper cups about 5 cm across and 5 cm deep, two sturdy corrugated card strips, tape, a blunt eraser pencil, a short straight pin and modelling clay. Make a right-angled cross and tape a cup onto each end with the rim resting on the arm. Follow the top-view drawing so all mouths face around the pivot in the same sense. Put the dark mark on the outer side of one cup where it is visible from above. An adult makes a straight hole through the centre, holds the pin and buries the tip in the eraser. Keep about 1 mm slack between the pin head and upper arm. Turn the rotor by hand before testing and stop if a cup or the pin loosens. Remove the pin for storage. See the [CPSC craft guidance](https://www.cpsc.gov/s3fs-public/pdfs/5015.pdf#page=5).

Build on an indoor table, then take the rotor to an adult-approved garden. Choose one open spot and one spot sheltered by a wall or hedge. Use the same height and a stable, level surface such as the same portable stool at each site. Keep your body out of the airflow. Put the marked cup facing your counting position before starting. Count every return to that position during one minute, including zero if the cup stays still. Compare the open spot between two sheltered readings. Take the instrument home after the trial. A difference between the two runs in shelter can show that the air itself changed during the comparison.

Check the site and [ČHMÚ weather warnings](https://www.chmi.cz/-/jak-poznam-ze-se-blizi-bourka-povoden-nebo-vichrice) with an adult. Choose the indoor version early in strong wind or when storms are expected. If you hear thunder, go inside immediately and leave the rotor until weather is safe. For the indoor variant use the same position and height in all three trials. Have a partner use a large piece of card to fan the cups only during the middle minute. Keep the card clear of the rotor and keep objects away from the cups. See also [National Weather Service lightning guidance](https://www.weather.gov/safety/lightning-safety-overview).

This adapts the [National Weather Service four-cup build](https://www.weather.gov/media/ohx/PDF/Anemometer.pdf) with crossed cardboard strips, taped cups and an eraser bearing. Air pushes more strongly on the open side of the cup. With cups arranged around the cross, that difference drives the turn. The [US Department of Energy activity](https://www.arm.gov/resources/outreach/lessonplans/build_an_anemometer_instructions.pdf) also counts one marked cup for one minute. Counts from the same rotor compare local movement. A wind speed in m/s requires measurement against a calibrated instrument.

**Estimated budget.** CZK 0–40 with reused card and paper cups. Borrow scissors, marker and stopwatch. No purchases or current prices recorded.

## 📐 Geometry

The [model](scripts/cup_anemometer.py) uses [centimetres](dimensions.yaml) and checks each rim on its matching arm, open bores in both arms and room for the four cups as the rotor turns. It measured 4.85 cm minimum separation between cup bounding rectangles, 0.80 cm of pin embedment and 0.10 cm head slack. The model fixes cup sizes and represents the tape as bands. Cup attachment, pencil bearing friction, turning in a light breeze, print readability and usability still need a family trial.

## 📝 Changelog

- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cup anemometer* with Czech and English instructions, printable illustrations and a 3D assembly model.
