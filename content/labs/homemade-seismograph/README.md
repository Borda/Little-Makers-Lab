# 🌍 Homemade seismograph

Pull paper strips A, B and C under the same hanging felt-tip pen while the board stays still, jolts 1 cm or jolts 2 cm. A helper pulls each strip from its first pencil line to its second, which is 10 cm, and counts to four. On each number the child jolts the board quickly along the taped ruler and back to zero. The jolt must be quick: a slow push lets the short pendulum follow the board and the trace shrinks. Compare each line's height from its lowest to its highest point in millimetres. A fourth strip serves the trial without clay. The drawn traces are examples.

## 🔎 Evidence and preparation

- A seismograph records relative motion between an anchored support and a suspended mass with inertia. The model uses a clay collar as its mass and draws on moving paper. It illustrates the method without giving calibrated ground motion or earthquake magnitude. [IRIS, Seismograph: Horizontal](https://www.iris.edu/hq/inclass/animation/seismograph_horizontal)
- A classroom seismograph with a cardboard frame and felt-tip pen similarly moves paper at steady speed across the direction of shaking. This version tapes the guides in an open-front box and hangs the pen directly. The child cuts paper and thin card. An adult snips the 15 mm slit in the corrugated roof. The string runs up through the slit and is taped on top, so a child can set the height from outside. An adult or a friend pulls the paper. Use a clear, stable table and stop if the box loosens. [Idaho National Laboratory, Build Your Own Seismograph](https://inl.gov/content/uploads/2024/11/Build-Your-Own-Seismograph.pdf)
- Check contact on a scrap of paper first. If the pen skips, lower it a little. If it drags the paper, raise it until the strip moves freely while still taking ink. The pictured box is about 20 × 14 × 17 cm. Use one tall enough to leave 3 to 4 cm of string over the chosen pen. The string is 10 cm: 3 cm taped to the pen, about 4 cm free and the rest on the roof. Typical consumables cost an estimated CZK 15–50 with a reused box and an existing felt-tip pen.

## 📐 Geometry

Run `make model homemade-seismograph` to check the marker reaches the paper and the guides clear the three modelled board positions. The guides open to 7.40 cm for 7 cm paper, a 2 mm gap on each side. The slit ends 1.5 cm behind the front edge, directly above the nib. The free string measures 3.79 cm. After the 10 cm pull, the strip still extends 1.50 cm behind the nib. At the largest jolt of 2 cm, the nib centre stays 1.50 cm inside the paper edge. The clay collar is 3 cm wide. Swinging of the pen, pen pressure and printed traces still need a physical trial.

## 🔬 Checked science

- In a seismograph the suspended mass stays at rest while the instrument moves.[^1] The source describes a spring and pivot, while the card hangs the pen on a string, so the pen stays only almost still.
- The pen fixed to the mass records the motion between itself and the rest of the instrument, which gives the wavy line.[^2] The card's millimetres are not calibrated ground motion.
- When the ground shakes, the frame of a seismograph moves with it while the hanging weight tends to stay still, and the difference is recorded.[^3] The card uses this as its real-world case. The source speaks of a weight on a spring. The card says "hardly moves" because the light pen on a short string does swing a little.

## 📝 Changelog

- **v3.0** — Replace sources that the link check cannot open and check the supporting notes.
- **v3.0** — Add a simpler start and a link to *Road across a fault*. Set the suggested age to 7–12 instead of 8–12. Set the time to 45 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Home seismograph* and revise the trial instructions.
- **v1.2** — Replace inaccessible sources for *Homemade seismograph* and update the supporting notes.
- **v1.2** — Rename to Home seismograph, add checked-science sources, and add a sideways slide step.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Homemade seismograph* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Seismograph: Horizontal, Incorporated Research Institutions for Seismology (IRIS). <https://www.iris.edu/hq/inclass/animation/seismograph_horizontal>. "The suspended mass remains at rest as the spring and pivoting knife absorb most of the motion during an earthquake." Fetched 2026-12-15.

[^2]: Seismograph: Horizontal, Incorporated Research Institutions for Seismology (IRIS). <https://www.iris.edu/hq/inclass/animation/seismograph_horizontal>. "records the relative motion between itself and the rest of the instrument, thus recording the ground motion." Fetched 2026-12-15.

[^3]: What is a seismograph and how does it work?, Incorporated Research Institutions for Seismology (IRIS). <https://www.iris.edu/hq/programs/epo/life_of_a_seismologist/its_instrumental/what_is_a_seismograph_and_how_does_it_work>. "relative motion between the weight and earth can be recorded" and "The weight thus tends to remain stationary while the frame and drum are moving." Fetched 2026-12-24.
