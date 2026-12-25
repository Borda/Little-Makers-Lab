# 🔐 Cipher wheel

Pin two card discs together at their centres and turn the small one by its tab so its D lines up with the outer A. Hold the shift at three and compare where W, X and Z land. To decode, start on the small disc and read the match on the big one. The finished wheel is a toy to keep: the pin is meant to hold the setting while the child writes, and lining up both As resets it.

The child traces two bowls on an opened cereal box and the smaller bowl on coloured paper as well. Two folds in the paper circle find its centre and its quarters. Glued on the small disc, the paper tells the discs apart and adds a layer around the hole. An adult pierces both discs at once over modelling clay, opens the legs of the split pin and tapes them down. The child then draws the lines across the edge of the pinned disc, so the 26 places match around the real pivot before any letter is written. The top and bottom folds carry a line. The side folds fall halfway between two lines, so the gap next to the dot and the tab is half a step. Use the same 26 unaccented letters on both discs.

The tab stands at a side fold. It therefore never covers a line or a letter in any whole step. The simpler start keeps the earlier loose version: two lettered template discs laid on each other. An adult stays beside the child during cutting. Plan 20–40 CZK for the paper and a split pin, with the box, bowls, pencil, scissors, glue, tape and clay already at home.

## 📐 Geometry

The [model](scripts/secret_dial.py) measures the 18 cm and 12 cm discs, verifies card-on-card contact and checks A–D, W–Z, X–A and Z–C against the actual positions of the labels. The 3 cm outer rim leaves space between the two rows. The folded tab stands 0.19 cm from the nearest line and 1.74 cm inside the outer letters. The pin has 0.03 cm of play, and 4 cm of tape covers both legs. A hole 0.3 cm from the middle moves the lines apart by 0.21 cm at the test shift and by 0.60 cm at most, less than the 0.72 cm to the middle of a gap, so each line still points to its own letter.

The vector drawings show only a run of letters, because all 26 cannot be read on the small disc at the printed size. The build changed from loose to pinned discs and only its geometry has been checked. Test with real card how easily the wheel turns, whether it keeps its setting and whether a child of seven can cut the discs. The family, physical and print trials are pending.

## ✂️ Printable discs and message

The [optional sheet](drawings/craft.svg) uses 135 mm and 90 mm circles at the same 3:2 ratio as the hand-made pair. The circles, the 8 × 20 mm tab and the 50 mm calibration square fit on one A4 sheet. The tab is narrower than the hand-made one, because the lines sit closer together on the smaller disc. Glue the sheet onto cereal card before cutting. Cutting the heavy outlines leaves a thin centring circle on the larger disc and a visible 22.5 mm rim. A cross marks each centre for the pin. The marks share the same 26 equally spaced positions on both discs and every letter faces the middle, as on the hand-made pair. The discs keep these sizes because larger ones would not fit beside each other on the sheet. Use either pair of discs for the [message exercise](drawings/extension.svg). The sender reads from the outside in and the receiver reverses the lookup with the same setting. Alone, the reader covers the original before checking the round trip. The reading directions are adapted from the classroom exercise that uses a shared alphabet. [^1]

## 📚 Sources

- The wheel adapts the concentric alphabet rings and three-position shift from the [University of Glasgow cipher wheel](https://www.gla.ac.uk/media/Media_821715_smxx.pdf).
- Use round-ended child scissors with an adult supervising.

## 🔬 Checked science

- A Caesar cipher replaces each letter with one shifted a fixed number of places down the alphabet, and a shift of +3 turns A into D. [^1] [^2]
- Every letter moves by the same shift, which is what the turned inner disc does. [^1]
- The alphabet closes into a circle: with a shift of +3 the source table pairs W, X, Y and Z with Z, A, B and C. [^2] The wrap shown by the table is the only support for "A follows Z"; the page gives no sentence about it.

## 📝 Changelog

- **v5.0** — Pin the two discs together with a split pin and turn the small one by a folded tab. Cut them from a cereal box, find the centre with a folded paper circle and draw the lines after joining. Extend the picture guide to 8 steps, replace the slipped-disc remedy and add centre marks and a tab to the template. Set the time to 35–60 minutes.
- **v4.0** — Add a simpler start and a link to *Missing bead puzzle*. Set the time to 35 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v3.0** — Add printable discs and illustrated alignment steps for sending and checking a coded message.
- **v2.0** — Add family play and discovery tasks to *Cipher wheel* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Rewrite the alphabet steps and add checked Caesar cipher sources.
- **v1.0** — Introduce *Cipher wheel* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Academic Pack, Part 1: Ciphers, University of Glasgow. <https://www.gla.ac.uk/media/Media_821715_smxx.pdf>. "replacing each letter of the text to be sent with one shifted a certain number of places down the alphabet." Fetched 2026-12-21.

[^2]: Academic Pack, Part 1: Ciphers, University of Glasgow. <https://www.gla.ac.uk/media/Media_821715_smxx.pdf>. "corresponding to a shift of +3 places." Fetched 2026-12-21.
