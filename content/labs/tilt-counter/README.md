# 📐 Paper tilt counter

Count the starts of tilts using five double-sided paper readings. Every card shows one sampled position. The previous reading tells the counter whether a tilted position continues an existing tilt or starts a new one.

## 🧪 Trial

Start each row with a finger under the flat board on the paper strip and the dots of the last row crossed out. Compare the next card with the board above the finger. Draw a dot only when the finger is under flat and the card is tilted. Move the finger under the board shown on the card after every reading. Flip the same five cards to lay out the next row. Read every row from left to right with the same rule.

| Row | Cards, left to right (T tilted, F flat) | Tilt starts (points) | Tilted cards (count) |
| --- | --------------------------------------- | -------------------- | -------------------- |
| A   | T T T T T                               | 1                    | 5                    |
| B   | T F T F T                               | 3                    | 3                    |
| C   | T T F T T                               | 2                    | 4                    |

The points follow from the rule and are no trial results. The rows carry letters and stand out of order, so the row names give no hint. In the challenge for ages 7–9, F T T T T gives one point and T F T T T gives two. In the challenge for ages 10–12, a point for each return from tilted to flat gives zero, two and one point for rows A, B and C.

A child of 7 cuts straight lines in paper alone. An adult helps with the scissors as needed. Reused paper costs nothing. New paper is estimated at CZK 2–10, with a shared ruler, scissors and pencils at CZK 70–200. The 20 minutes allow about 12 for measuring, cutting and drawing and 8 for three rows.

For ages 10 and up, try the same idea with a borrowed micro:bit and its pitch reading in degrees.[^rotation] Start level. Check the absolute pitch repeatedly. Count once on entering a tilt of at least 20°, then wait for a return below 10° before counting again. The thresholds are example choices that leave a gap between count and reset. Hardware operation is unverified.

## 📐 Geometry

`make model tilt-counter` verified five two-sided 5 × 5 cm cards with 0.65 cm gaps. Both faces hold a 3.1 cm board mark, horizontal or inclined 29°. The scene shows row C and a 14 × 5 cm strip with both boards. Print, physical and child trials are pending.

## 🔬 Checked science

- Comparing the current and previous position counts a transition once even when the new position lasts several samples. A circuit can count a held button once using the same rule.[^tilt-transition]
- A device can count a long button press once.[^long-press]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Paper traffic lights*. Set the suggested age to 7–12 instead of 10–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Paper tilt counter* and revise the trial instructions.
- **v2.0** — Add a position tracker alongside the five cards to distinguish a new tilt from a held one.
- **v1.0** — Introduce *Paper tilt counter* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^rotation]: Micro:bit MakeCode, Rotation. <https://makecode.microbit.org/reference/input/rotation>. "This is a value in degrees between -180 to 180 in either the Rotation.Pitch or the Rotation.Roll direction of rotation." Fetched 2026-12-24.

[^tilt-transition]: EEC 180, section II, Edge Detection, Bevan Baas, University of California, Davis. <https://www.ece.ucdavis.edu/~bbaas/181/notes/Handout.interface.input.sigs.pdf>. "A circuit can look at both the current and previous value of a signal and output a single-cycle pulse on the desired edge(s)." Fetched 2026-12-20.

[^long-press]: EEC 180, section II, Edge Detection, Method 1, the same handout. <https://www.ece.ucdavis.edu/~bbaas/181/notes/Handout.interface.input.sigs.pdf>. "increments a counter only once when a key is pressed even though it may be pressed for 1000s of clock cycles". Fetched 2026-12-24.
