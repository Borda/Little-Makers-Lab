# ☀️ Pencil sundial

How far does a pencil shadow’s tip move in half an hour? In [Day and night](../day-and-night/README.md) a child turns a ball in a torch beam. Here the pencil stays put and the child follows real sunlight on paper.

## 🧪 Family trial

1. On a clear day, choose a level table by a closed window that will stay sunny for 40 minutes. An adult helps to find it. Watch the paper only. Never look at the Sun. Stop if the light dazzles or the shadow fades.
2. Press the clay near the middle of a shorter edge of the A4 sheet, bury the pencil point in it and check that the pencil stands straight. Turn the sheet with the pencil on it until the shadow lies along the longer side, with free space around its tip. Tape both shorter edges to the table.
3. Trace the shadow, dot the middle of its end, write 0 and start the clock. Draw a cross where the tip should be after 30 minutes and write three guesses in millimetres. The guess for 30 minutes is the distance from the dot to the cross.
4. At 10, 20 and 30 minutes, dot the middle of the end of the shadow. Measure straight from dot 0 each time. If the pencil tilts, start again on the clean side of the sheet.
5. Measure how far the last dot is from the cross. For an older child, repeat at another time of day on the clean side. Record whether the child can tell the dots apart and read the millimetres.

Setting up takes about 5 minutes, the test 30 and the last measurement 5. Estimated additional cost is CZK 0 with a reused sheet that has one clean side for each run, leftover tape, modelling clay and a short pencil. No print trial, physical build or child trial is recorded.

## 📐 Geometry

The [model](scripts/pencil_sundial.py) checks the [dimensions](dimensions.yaml) against the assembled meshes. The sheet measured 29.7 × 21 cm. The 8 cm pencil touches the sheet point down inside a clay base 4 cm across and 1.6 cm high. Three example dots at 0.836, 1.644 and 2.453 cm from dot 0 and the guess cross fit on the exposed paper.

Both openings show the start of the test: the first traced shadow, dot 0 and one guess cross. They leave out the later dots, because those are the child's result. Real spacing depends on the date, place and time of day. The [explanation drawing](drawings/marks.svg) exaggerates the change of direction. The dots track one session and do not make a year-round clock.

## 🔬 Checked science

- A shadow changes during the day because Earth spins and the Sun appears to move across the sky.[^1]
- The Sun does not move, Earth spins on its axis.[^2]
- In the northern hemisphere a pointer's shadow turns clockwise, like a clock hand.[^3] The drawings show this direction. The card does not name it.
- Never look directly at the Sun.[^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Seasons on Earth*. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v2.0** — Add family play and discovery tasks to *Pencil sundial* and revise the trial instructions.

- **v1.1** — Link to the MIT paper on sundial shadow direction.

- **v1.1** — Replace the NASA reference with UCAR, clarify the shift measurement, and rewrite the Earth rotation reason.

- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.

- **v1.0** — Introduce *Pencil sundial* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Sunshine and Shadows, UCAR Center for Science Education. <https://scied.ucar.edu/activity/sunshine-shadows>. "Students learn how their shadow changes during the day as the Sun appears to move across the sky." Fetched 2026-12-15.

[^2]: Sunshine and Shadows, UCAR Center for Science Education. <https://scied.ucar.edu/activity/sunshine-shadows>. "Earth is moving. It’s spinning on its axis." Fetched 2026-12-15.

[^3]: John Durham Peters, Calendar, Clock, Tower, p. 7, linked from the MIT Communications Forum’s MiT6 abstracts. <https://web.mit.edu/comm-forum/legacy/mit6/subs/abstracts.html>. "in the northern hemisphere, the shadow on a sundial moves from west to north to east" Fetched 2026-12-15.

[^4]: Sunshine and Shadows, UCAR Center for Science Education. <https://scied.ucar.edu/activity/sunshine-shadows>. "Instruct students to never look directly at the Sun. The light can cause eye damage." Fetched 2026-12-15.
