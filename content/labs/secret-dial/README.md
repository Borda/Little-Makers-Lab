# 🔐 Cipher wheel

Stack two card discs and turn the inner one so its D lines up with the outer A. Hold the shift at three and compare where W, X and Z land. To decode, start on the small disc and read the match on the big one. The child first marks the top, bottom and two sides, then adds six lines in each quarter across the edge of the small disc. The side dots fall halfway between two lines, so the gap next to a dot is half a step. One stroke marks both discs, so the 26 places match before any letter is written. Use the same 26 unaccented letters on both discs. Two traced bowls and paper cut-offs replace any printed wheel or fastener. An adult stays beside the child during cutting. A cereal box replaces the paper, because thicker card would need an adult to cut it. Plan 0–10 CZK for card, with bowls, pencil and scissors already at home.

## 📐 Geometry

The [model](scripts/secret_dial.py) measures the 18 cm and 12 cm discs, verifies card-on-card contact and checks A–D, W–Z, X–A and Z–C against the actual positions of the labels. The 3 cm outer rim leaves space between the two rows. The vector drawings show only a run of letters, because all 26 cannot be read on the small disc at the printed size. Test how easily the loose discs can be centred and turned with real card. The family, physical and print trials are pending.

## ✂️ Printable discs and message

The [optional sheet](drawings/craft.svg) uses 135 mm and 90 mm circles at the same 3:2 ratio as the hand-made pair. The circles and the 50 mm calibration square fit on one A4 sheet. Cutting the heavy outlines leaves a thin centring circle on the larger disc and a visible 22.5 mm rim. The marks share the same 26 equally spaced positions on both discs and every letter faces the middle, as on the hand-made pair. The discs keep these sizes because larger ones would not fit beside each other on the sheet. Use either pair of discs for the [message exercise](drawings/extension.svg). The sender reads from the outside in and the receiver reverses the lookup with the same setting. Alone, the reader covers the original before checking the round trip. The reading directions are adapted from the classroom exercise that uses a shared alphabet. [^1]

## 📚 Sources

- The wheel adapts the concentric alphabet rings and three-position shift from the [University of Glasgow cipher wheel](https://www.gla.ac.uk/media/Media_821715_smxx.pdf).
- Use round-ended child scissors with an adult supervising.

## 🔬 Checked science

- A Caesar cipher replaces each letter with one shifted a fixed number of places down the alphabet, and a shift of +3 turns A into D. [^1] [^2]
- Every letter moves by the same shift, which is what the turned inner disc does. [^1]
- The alphabet closes into a circle: with a shift of +3 the source table pairs W, X, Y and Z with Z, A, B and C. [^2] The wrap shown by the table is the only support for "A follows Z"; the page gives no sentence about it.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Missing bead puzzle*. Set the time to 35 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v3.0** — Add printable discs and illustrated alignment steps for sending and checking a coded message.
- **v2.0** — Add family play and discovery tasks to *Cipher wheel* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Rewrite the alphabet steps and add checked Caesar cipher sources.
- **v1.0** — Introduce *Cipher wheel* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Academic Pack, Part 1: Ciphers, University of Glasgow. <https://www.gla.ac.uk/media/Media_821715_smxx.pdf>. "replacing each letter of the text to be sent with one shifted a certain number of places down the alphabet." Fetched 2026-12-21.

[^2]: Academic Pack, Part 1: Ciphers, University of Glasgow. <https://www.gla.ac.uk/media/Media_821715_smxx.pdf>. "corresponding to a shift of +3 places." Fetched 2026-12-21.
