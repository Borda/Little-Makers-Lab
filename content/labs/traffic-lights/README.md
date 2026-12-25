# 🚦 Paper traffic lights

Build a standing traffic light from two card tubes and a low box. A white column with four numbered faces stands inside a coloured cover, and the window shows one face at a time. The number in front stores the state. A press followed by a release turns the column by one face. The model cycles through red → red and yellow → green → yellow → red.

## 🧪 Trial

For ages 7–12. The child measures, cuts, folds and glues both tubes alone, writes the numbers 1–4 in blue and leaves the lights that are off uncoloured. The adult helps with measuring and cutting the cover if needed. No step needs a knife, because the window is open at the top and scissors reach it. The column strip uses the full 21 cm width of an A4 card. The button comes from the rest of the same sheet.

The column is wider across its corners than the cover, so it cannot turn inside. The child lifts it out, turns it until the next number is in front and slides it back. It then stays on that number. Face 1 follows face 4 without a separate rule, so one press leads from 1 to 2 and three presses lead from 2 to 1.

Put the column back on 1 before each trial, then compare one short press, one 3 s hold and two short presses. The rule predicts final numbers 2, 2 and 3. The second release in the last trial is the only additional event. Use the same column, box and starting number throughout. Use the model indoors on a clear table. The rule in the last challenge turns the column after release, once for every second of holding, so a 3 s hold from 1 ends on 4. The simpler start uses the column alone, turned on the table.

Allow about 35 minutes for the build and 10 for the tests. These times are estimates. A reused box costs nothing. Two sheets of card are estimated at CZK 5–15 and a shared set of markers, pencil, ruler, scissors, tape and glue stick at CZK 200–400.

For ages 10 and up, a borrowed micro:bit can show state numbers 1–4 on its LEDs. Start at 1 with button A released. In MakeCode, repeatedly read [button A's current state](https://makecode.microbit.org/reference/input/button-is-pressed). If A was down and is now up, advance once and update the LEDs, wrapping from 4 to 1. Save the current reading for the next check. Use short presses that can be detected and leave time for each LED update. Repeat the three trials and compare the display with the paper column. This optional translation to hardware has not been tested.

## 📐 Geometry

`make model traffic-lights` verified a 5 cm column with 0.38 cm of play in a 5.5 cm cover, lights at least 0.36 cm inside the window edge, a 13 cm lift that frees the column for a quarter turn, and flaps and button lying apart on an 18 × 11 cm lid. It also checks that the number row stands above the cover, that the column cannot turn inside it and that both strips fit an A4 sheet. The Blender scene shows the starting state. The model cannot show how firmly the glue and tape hold or how the column slides. Print, physical and child trials are pending.

## 🔬 Checked science

- The four faces match Czech road-safety teaching examples of vehicle signals showing red, red and yellow together, green, or yellow.[^1]
- A machine can remember its current state and change it with each input, like the number that stays in front.[^2] The source is a formal model with symbols; the paper column is an everyday picture of it.
- A click on a web page counts only after the mouse button is released, like the column that waits for the finger to lift.[^3]

## 📝 Changelog

- **v4.0** — Build the four states as a standing traffic light. A numbered column turns inside a cover with a window, on a box with the button. Add a four-step picture guide. Replace the arrow in the trials and challenges with the number in front. Update the model, illustrations, supplies and time. Set the time to 40–70 minutes.
- **v3.0** — Add a simpler start and a link to *Stair light*. Set the suggested age to 7–12 instead of 10–12. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Paper traffic lights* and revise the trial instructions.
- Source the four Czech vehicle signal patterns.
- **v1.2** — Add checked-science sources, flag the unchecked Czech signal law, and reword the press test.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Paper traffic lights* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Metodika jednotné výuky na dopravním hřišti, IV. ročník, díl 14, PDF page 68, Centrum dopravního výzkumu. <https://www.detivdoprave.cz/files/zs-iv-rocnik-mlady-cyklista-priprava-zaku-pro-ziskani-prukazu-cyklisty-2017.pdf>. "Tento signál se současně svítícím červeným světlem „Stůj!“ značí povinnost připravit se k jízdě." The same page lists "Signál s červeným světlem „Stůj!“ Signál se žlutým světlem „Pozor!“ Signál se zeleným světlem „Volno“". Fetched 2026-12-24.

[^2]: Computation Structures, 6.1 Annotated Slides, MIT OpenCourseWare. <https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c6/c6s1/>. "With these rules there will be exactly one transition selected for every combination of current state and input value." Fetched 2026-12-24.

[^3]: Element: click event, MDN Web Docs. <https://developer.mozilla.org/en-US/docs/Web/API/Element/click_event>. "click fires after both the mousedown and mouseup events have fired, in that order." Fetched 2026-12-24.
