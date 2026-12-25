# ☀️ Pencil sundial

How far does a pencil shadow’s tip move in half an hour? In [Day and night](../day-and-night/README.md) a child turns a ball in a torch beam. Here the pencil stays put and the child follows real sunlight on paper.

## 🧪 Family trial

1. Cut a 20 × 6 cm strip from the shoebox. Press a 4 cm ball of clay inside the lid, 6 cm from a shorter rim and halfway across. Press the strip over it until it is level with the rims and tape both ends over the rim onto the side of the lid. Check that the clay stays in when the lid is turned over.
2. Tape the A4 sheet to the top of the lid. Twist and push the pencil through paper and lid, 5 cm from the shorter edge of the paper above the clay, until the point meets the strip. Look from two sides and check that it stands straight.
3. On a clear day, choose a level table by a closed window that will stay sunny for 40 minutes. An adult helps to find it. Watch the paper only. Never look at the Sun. Stop if the light dazzles or the shadow fades.
4. Turn the whole lid until the shadow lies along the longer side, with free space around its tip. Tape both shorter sides of the lid to the table.
5. Trace the shadow, dot the middle of its end, write 0 and start the clock. Draw a cross where the tip should be after 30 minutes and write three guesses in millimetres. The guess for 30 minutes is the distance from the dot to the cross.
6. At 10, 20 and 30 minutes, dot the middle of the end of the shadow. Measure straight from dot 0 each time. If the pencil tilts, start again on the clean side of the sheet.
7. Measure how far the last dot is from the cross. For an older child, repeat at another time of day on the clean side. Record whether the child can tell the dots apart and read the millimetres.
8. Keep the sundial. Write the starting time beside dot 0, leave the tape on the table and put the lid back there on the next clear day. Record how far the clock is from that time when the shadow reaches dot 0.

The lid can stand outdoors only on a dry, still day. The tape on the table holds it in a light breeze. The card and the paper dial are not waterproof, so take the sundial in before rain or dew.

Printed time is 50–70 minutes. A quick 12-year-old builds in about 10 minutes, places and traces in 5, tests for 30 and measures and clears up in 5. A slow 7-year-old needs about 20, 12, 30 and 8 minutes. Estimated additional cost is CZK 0 with a shoebox, a reused sheet that has one clean side for each run, leftover tape, modelling clay and a used pencil. No print trial, physical build or child trial is recorded.

## 📐 Geometry

The [model](scripts/pencil_sundial.py) checks the [dimensions](dimensions.yaml) against the assembled meshes. The lid measured 33 × 22 × 3 cm and the sheet 29.7 × 21 cm. The 11 cm pencil passes through the lid and stands point down on the strip, with 8.28 cm above the dial. Lid and strip hold it at two heights 2.7 cm apart. Play of 0.5 mm in the lid leans it by about 1.1 degrees. The pressed clay is 4.1 cm across and leaves at least 1.28 cm around the pencil. The 20 cm strip leaves a gap of 0.8 cm at each rim, which the tape bridges. Three example dots at 0.836, 1.644 and 2.453 cm from dot 0 and the guess cross fit on the exposed paper. The shadow fits along the sheet while the Sun is more than 19 degrees high.

Both openings show the start of the test: the first traced shadow, dot 0 and one guess cross. They leave out the later dots, because those are the child's result. Real spacing depends on the date, place and time of day. The [explanation drawing](drawings/marks.svg) exaggerates the change of direction. Dot 0 shows the same clock time again only for the next few days and in the same place. It does not make a year-round clock.

## 🔬 Checked science

- A shadow changes during the day because Earth spins and the Sun appears to move across the sky.[^1]
- The Sun does not move, Earth spins on its axis.[^2]
- In the northern hemisphere a pointer's shadow turns clockwise, like a clock hand.[^3] The drawings show this direction. The card does not name it.
- Never look directly at the Sun.[^4]
- A shadow marked on one day helps to estimate the time on another day in the same week.[^5]

## 📝 Changelog

- **v4.0** — Rebuild *Pencil sundial* on a shoebox lid. Hold the pencil in clay closed inside the lid and use a replaceable paper dial. Tell how to use dot 0 as a clock the next day. Extend the picture guide to 6 steps and set the time to 50–70 minutes.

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

[^5]: Activity: Making a Sundial, step 9, NASA. <https://www.nasa.gov/wp-content/uploads/2024/10/activity-one-making-a-sundial-508-fs-10072024-accreport-review.pdf?emrc=40d283>. "Have the participants look at the shadow being cast by the pole and estimate from their tables what the time on their watches will be." Fetched 2026-12-25.
