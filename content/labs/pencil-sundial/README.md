# ☀️ Pencil sundial

How far does a pencil shadow’s tip move in half an hour? In [Day and night](../day-and-night/README.md) a child turns a ball in a torch beam. Here the pencil stays put and the child follows real sunlight on paper.

## 🧪 Family trial

1. On a clear day, choose a level table indoors by a closed window. Take the measurements from the side so your body casts no shadow across the pencil. Watch the paper only. Never look at the Sun. Stop if dazzled or if the shadow fades.
2. Press a ball of modelling clay near a short edge of an A4 sheet. Bury the pencil point and check the shaft stands straight. Aim the shadow along the paper, leaving spare room around the tip. If the shadow extends off the paper, try again when it is shorter. Secure the sheet with two strips of tape.
3. Predict three distances in millimetres. Trace the initial shadow and put a dot labelled 0 at the centre of its far end. Start the clock. At 10, 20 and 30 minutes mark that same feature and measure straight from the original dot each time. Keep the table, paper and pencil still. If the pencil leans or a mark falls off the sheet, restart on a fresh page.
4. Compare the last prediction with the 30-minute measurement. Try predicting the next position before extending the observation by 10 minutes. Record whether the child can distinguish successive marks and read the millimetres.

Allow an estimated 40 minutes including setup. Estimated additional cost is CZK 0 with a reused sheet, leftover tape, modelling clay and a short pencil. Use an existing or borrowed marker, ruler and clock. No purchase, print trial, physical build or child trial is recorded.

## 📐 Geometry

The [model](scripts/pencil_sundial.py) checks the [dimensions](dimensions.yaml) against the assembled meshes. The sheet measured 29.7 × 21 cm. The 8 cm pencil touches the sheet point down inside a clay base 4 cm across and 1.6 cm high. The three example dots measured 0.836, 1.644 and 2.453 cm from the first dot. The [comparison drawing](drawings/marks.svg) shows the starting point and the final distance schematically.

These positions illustrate how to measure. The scene uses a single directional light for the last shadow. Real spacing depends on the date, site and time of day. The marks track elapsed time during one session and do not provide a year-round clock.

## 💡 Science and precautions

[NASA’s Sun Tracking activity, page 24](https://eclipse2017.nasa.gov/static/img/other-education-resources/NASA_Eclipse_Activity_Guide.pdf#page=24) links shadow movement to Earth’s rotation and suggests marking the end of a shadow. This version uses a short pencil indoors and adds two intermediate readings. [NASA’s sundial explanation](https://spdf.gsfc.nasa.gov/pub/documents/archived_websites/pwg.gsfc.nasa.gov/stargaze/Sundial.htm) describes seasonal changes with a vertical pointer. [UCAR’s Sunshine and Shadows](https://scied.ucar.edu/activity/sunshine-shadows) explains why the light direction changes and warns against looking directly at the Sun.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Pencil sundial* with Czech and English instructions, printable illustrations and a 3D assembly model.
