# 🌍 Homemade seismograph

Pull three paper strips under the same hanging felt-tip pen while the board stays still, shakes gently or shakes more strongly. Move the board side to side without lifting it, perpendicular to the pull. Count four complete back-and-forth cycles over each moving run. Keep the 10 cm pull, four-second pace, marker and paper constant. Compare each line's vertical span from its highest to lowest point in millimetres. The illustrations are example traces.

## 🔎 Evidence and preparation

- A seismograph records relative motion between an anchored support and a suspended mass with inertia. The model uses a clay collar as its mass and draws on moving paper. It illustrates the method without giving calibrated ground motion or earthquake magnitude. [IRIS, Seismograph: Horizontal](https://www.iris.edu/hq/inclass/animation/seismograph_horizontal)
- A classroom seismograph with a cardboard frame and felt-tip pen similarly moves paper at steady speed across the direction of shaking. This version tapes the guides in an open-front box and hangs the pen directly. Have an adult cut the paper and pull it. Use a clear, stable table and stop if the frame loosens. [Idaho National Laboratory, Build Your Own Seismograph](https://inl.gov/content/uploads/2024/11/Build-Your-Own-Seismograph.pdf)
- Check contact on a scrap of paper first. If the pen skips, lower it a little. If it drags the paper, raise it until the strip moves freely while still taking ink. The pictured box is about 20 × 14 × 17 cm. Use one tall enough to leave several centimetres of string over the chosen pen. Typical consumables cost an estimated CZK 15–50 with a reused box and an existing felt-tip pen.

## 📐 Geometry

Run `make model homemade-seismograph` to check the marker reaches the paper and the guides clear the three modelled board positions. The guides open to 5.30 cm for 5 cm paper and the free string measures 3.55 cm. After the 10 cm pull, the strip still extends 2.10 cm behind the nib. At the maximum modelled shake offset of 1 cm, the nib centre stays 1.50 cm inside the paper edge. Suspension dynamics and printed traces still need physical testing.

## 🔬 Checked science

- In a seismograph the suspended mass stays at rest while the instrument moves.[^1] The source describes a spring and pivot, while the card hangs the pen on a string, so the pen stays only almost still.
- The pen fixed to the mass records the motion between itself and the rest of the instrument, which gives the wavy line.[^2] The card's millimetres are not calibrated ground motion.
- The card compares the pen to a bus pulling away and swaying you backwards: unable to verify. No allowed source was found for that comparison.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Home seismograph* and revise the trial instructions.
- **v1.2** — Replace inaccessible sources for *Homemade seismograph* and update the supporting notes.
- **v1.2** — Rename to Home seismograph, add checked-science sources, and add a sideways slide step.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Homemade seismograph* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Seismograph: Horizontal, Incorporated Research Institutions for Seismology (IRIS). <https://www.iris.edu/hq/inclass/animation/seismograph_horizontal>. "The suspended mass remains at rest as the spring and pivoting knife absorb most of the motion during an earthquake." Fetched 2026-12-15.

[^2]: Seismograph: Horizontal, Incorporated Research Institutions for Seismology (IRIS). <https://www.iris.edu/hq/inclass/animation/seismograph_horizontal>. "records the relative motion between itself and the rest of the instrument, thus recording the ground motion." Fetched 2026-12-15.
