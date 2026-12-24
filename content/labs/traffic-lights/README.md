# 🚦 Paper traffic lights

Use four paper states and a movable arrow to build a desktop program. The arrow shows the stored state and a press followed by a release moves it one place. The model cycles through red → red and yellow → green → yellow → red.

## 🧪 Trial

For ages 7–12. The child measures, cuts and colours the cards alone, writes the numbers 1–4 in blue and leaves the lights that are off uncoloured. The four cards fit side by side on a 20 × 8 cm strip of the A4 sheet. The sizes of the square and the arrow are free as long as the arrow is narrower than a card.

Reset to card 1 before each trial, then compare one short press, one 3 s hold and two short presses. The rule predicts final cards 2, 2 and 3. The second release in the last trial is the only additional event. Use the same cards, order and starting position throughout. Use the model indoors on a clear table. The rule in the last challenge moves the arrow after every second of holding, so a 3 s hold from card 1 ends on card 4. Allow about 20 minutes for the cards and 10 for the tests. Help with scissors as needed and stop if the child has trouble cutting the cards. Reused cardstock costs nothing. New paper used is estimated at CZK 2–10 and a shared set of markers, pencil, ruler and scissors at CZK 150–350.

For ages 10 and up, a borrowed micro:bit can show state numbers 1–4 on its LEDs. Start at 1 with button A released. In MakeCode, repeatedly read [button A's current state](https://makecode.microbit.org/reference/input/button-is-pressed). If A was down and is now up, advance once and update the LEDs, wrapping from 4 to 1. Save the current reading for the next check. Use short presses that can be detected and leave time for each LED update. Repeat the three trials and compare the display with the paper arrow. This optional translation to hardware has not been tested.

## 📐 Geometry

`make model traffic-lights` verified four 5 × 8 cm cards with 1 cm gaps, 1.65 cm circles within their boundaries, the 1.6 × 2 cm arrow centred below card 1 and clearance for the 4 cm button card. The Blender scene shows the starting state with the card numbers and uncoloured circles for lights that are off. Print, physical and child trials are pending.

## 🔬 Checked science

- The four cards match Czech road-safety teaching examples of vehicle signals showing red, red and yellow together, green, or yellow.[^1]
- A machine can remember its current state and change it with each input, like the arrow marking which card is on.[^2] The source is a formal model with symbols; the paper arrow is an everyday picture of it.
- A click on a web page counts only after the mouse button is released, like the arrow that waits for the finger to lift.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Stair light*. Set the suggested age to 7–12 instead of 10–12. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Paper traffic lights* and revise the trial instructions.
- Source the four Czech vehicle signal patterns.
- **v1.2** — Add checked-science sources, flag the unchecked Czech signal law, and reword the press test.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Paper traffic lights* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Metodika jednotné výuky na dopravním hřišti, IV. ročník, díl 14, PDF page 68, Centrum dopravního výzkumu. <https://www.detivdoprave.cz/files/zs-iv-rocnik-mlady-cyklista-priprava-zaku-pro-ziskani-prukazu-cyklisty-2017.pdf>. "Tento signál se současně svítícím červeným světlem „Stůj!“ značí povinnost připravit se k jízdě." The same page lists "Signál s červeným světlem „Stůj!“ Signál se žlutým světlem „Pozor!“ Signál se zeleným světlem „Volno“". Fetched 2026-12-24.

[^2]: Computation Structures, 6.1 Annotated Slides, MIT OpenCourseWare. <https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c6/c6s1/>. "With these rules there will be exactly one transition selected for every combination of current state and input value." Fetched 2026-12-24.

[^3]: Element: click event, MDN Web Docs. <https://developer.mozilla.org/en-US/docs/Web/API/Element/click_event>. "click fires after both the mousedown and mouseup events have fired, in that order." Fetched 2026-12-24.
