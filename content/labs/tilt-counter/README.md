# 📐 Paper tilt counter

Count the starts of tilts using five double-sided paper readings. Every card shows one sampled position. The previous reading tells the counter whether a tilted position continues an existing tilt or starts a new one.

## 🧪 Trial

Start each row at zero with a level board in memory. Flip the same five cards to reproduce that row. Read every row from left to right with the same rule and five observations. One, two and three tilt starts produce one, two and three points. Counting every tilted reading instead would give five, four and three points. These are predictions from the rules. Use the cards indoors at a clear table. Help with scissors as needed and stop if cutting becomes difficult. Reused cardstock costs nothing. New paper used is estimated at CZK 2–10, with a shared ruler, pencil and scissors at CZK 70–200.

For ages 10 and up, try the same idea with a borrowed micro:bit and its [pitch reading in degrees](https://makecode.microbit.org/reference/input/rotation). Start level. Check the absolute pitch repeatedly. Count once on entering a tilt of at least 20°, then wait for a return below 10° before counting again. Tilt far enough and hold both positions long enough to register. The thresholds are example choices that leave a gap between count and reset. The paper diagrams show clear poses and do not determine the hardware thresholds. Hardware operation is unverified.

## 📐 Geometry

`make model tilt-counter` verified five two-sided 5 × 5 cm cards with 0.65 cm gaps. Both faces accommodate a 3.1 cm board mark, horizontal or inclined 29°, without crossing the 3.8 cm baseline. The scene shows row 2. Print, physical and child trials are pending.

## 📝 Changelog

- **v1.0** — Introduce *Paper tilt counter* with Czech and English instructions, printable illustrations and a 3D assembly model.
