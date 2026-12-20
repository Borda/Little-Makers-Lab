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

[UCAR’s Sunshine and Shadows](https://scied.ucar.edu/activity/sunshine-shadows) has children trace a shadow at different times of day and links its movement to Earth’s rotation. This version marks only the shadow tip, uses a short pencil indoors and adds two intermediate readings. John Durham Peters’s [Calendar, Clock, Tower](https://web.mit.edu/comm-forum/legacy/mit6/subs/abstracts.html) explains why a sundial’s shadow in the northern hemisphere moves like a clock hand. UCAR’s activity also warns against looking directly at the Sun.

## 🔬 Checked science

- A shadow changes during the day because Earth spins and the Sun appears to move across the sky.[^1]
- The Sun does not move, Earth spins on its axis.[^2]
- In the northern hemisphere a pointer's shadow turns clockwise, like a clock hand.[^3] The source describes the northern hemisphere, where the clock-hand comparison on the card holds.
- Never look directly at the Sun.[^4]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Pencil sundial* and revise the trial instructions.

- **v1.1** — Link to the MIT paper on sundial shadow direction.

- **v1.1** — Replace the NASA reference with UCAR, clarify the shift measurement, and rewrite the Earth rotation reason.

- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.

- **v1.0** — Introduce *Pencil sundial* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Sunshine and Shadows, UCAR Center for Science Education. <https://scied.ucar.edu/activity/sunshine-shadows>. "Students learn how their shadow changes during the day as the Sun appears to move across the sky." Fetched 2026-12-15.

[^2]: Sunshine and Shadows, UCAR Center for Science Education. <https://scied.ucar.edu/activity/sunshine-shadows>. "Earth is moving. It’s spinning on its axis." Fetched 2026-12-15.

[^3]: John Durham Peters, Calendar, Clock, Tower, p. 7, linked from the MIT Communications Forum’s MiT6 abstracts. <https://web.mit.edu/comm-forum/legacy/mit6/subs/abstracts.html>. "in the northern hemisphere, the shadow on a sundial moves from west to north to east" Fetched 2026-12-15.

[^4]: Sunshine and Shadows, UCAR Center for Science Education. <https://scied.ucar.edu/activity/sunshine-shadows>. "Instruct students to never look directly at the Sun. The light can cause eye damage." Fetched 2026-12-15.
