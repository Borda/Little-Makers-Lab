# 📐 Paper tilt counter

Count the starts of tilts using five double-sided paper readings. Every card shows one sampled position. The previous reading tells the counter whether a tilted position continues an existing tilt or starts a new one.

## 🧪 Trial

Start each row at zero with a finger on the level mark on the paper strip. Compare the next sample to the marked position. Count only level to tilted. Update the marker to the card position and record the accumulated score after each sample. Flip the same five cards to reproduce that row. Read every row from left to right with the same rule and five observations. One, two and three tilt starts produce one, two and three points. Counting every tilted reading instead would give five, four and three points. These are predictions from the rules. Use the cards indoors at a clear table. Help with scissors as needed and stop if cutting becomes difficult. Reused cardstock costs nothing. New paper used is estimated at CZK 2–10, with a shared ruler, pencil and scissors at CZK 70–200.

For ages 10 and up, try the same idea with a borrowed micro:bit and its [pitch reading in degrees](https://makecode.microbit.org/reference/input/rotation). Start level. Check the absolute pitch repeatedly. Count once on entering a tilt of at least 20°, then wait for a return below 10° before counting again. Tilt far enough and hold both positions long enough to register. The thresholds are example choices that leave a gap between count and reset. The paper diagrams show clear poses and do not determine the hardware thresholds. Hardware operation is unverified.

## 📐 Geometry

`make model tilt-counter` verified five two-sided 5 × 5 cm cards with 0.65 cm gaps. Both faces accommodate a 3.1 cm board mark, horizontal or inclined 29°, without crossing the 3.8 cm baseline. The scene shows row 2 and a 14 × 4 cm score strip with both reference positions. Print, physical and child trials are pending.

## 🔬 Checked science

- Comparing the current and previous position counts a transition once even when the new position lasts several samples. A circuit can count a held button once using the same rule.[^tilt-transition]

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Paper tilt counter* and revise the trial instructions.
- **v2.0** — Add a position tracker alongside the five cards to distinguish a new tilt from a held one.
- **v1.0** — Introduce *Paper tilt counter* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^tilt-transition]: EEC 180, section II, Edge Detection, Bevan Baas, University of California, Davis. <https://www.ece.ucdavis.edu/~bbaas/181/notes/Handout.interface.input.sigs.pdf>. "A circuit can look at both the current and previous value of a signal and output a single-cycle pulse on the desired edge(s)." Fetched 2026-12-20.
