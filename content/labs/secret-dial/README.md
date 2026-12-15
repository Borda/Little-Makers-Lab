# 🔐 Cipher wheel

Stack two card discs and turn the inner one so its D lines up with the outer A. Hold the shift at three and compare where W, X and Z land. To decode, look inside first and read the outer match. Use the same 26 unaccented letters on both discs. Two traced bowls and paper cut-offs replace any printed wheel or fastener. A parent supervises cutting. Plan 0–10 CZK for card, with bowls, pencil and scissors already at home.

## 📐 Geometry

The [model](scripts/secret_dial.py) measures the 18 cm and 12 cm discs, verifies card-on-card contact and checks A–D, W–Z, X–A and Z–C against the actual positions of the labels. The 3 cm outer rim leaves space between the two rows. Test how easily the loose discs can be centred and turned with real card. The family, physical and print trials are pending.

## 📚 Sources

- The wheel adapts the concentric alphabet rings and three-position shift from the [University of Glasgow cipher wheel](https://www.gla.ac.uk/media/Media_821715_smxx.pdf).
- Use round-ended child scissors with an adult supervising. [Bedfordshire and Luton Children’s Health](https://bedslutonchildrenshealth.nhs.uk/child-development-and-growing-up/hand-skills/scissor-skills/)

## 🔬 Checked science

- A Caesar cipher replaces each letter with one shifted a fixed number of places down the alphabet, and a shift of +3 turns A into D. [^1] [^2]
- Every letter moves by the same shift, which is what the turned inner disc does. [^3]
- The alphabet closes into a circle: with a shift of +3 the source table pairs W, X, Y and Z with Z, A, B and C. [^2] The wrap shown by the table is the only support for "A follows Z"; the page gives no sentence about it.
- An adult supervises the cutting. [^4]

## 📝 Changelog

- **v1.1** — Rewrite the alphabet steps and add checked Caesar cipher sources.
- **v1.0** — Introduce *Cipher wheel* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Academic Pack, Part 1: Ciphers, University of Glasgow. <https://www.gla.ac.uk/media/Media_821715_smxx.pdf>. "replacing each letter of the text to be sent with one shifted a certain number of places down the alphabet." Fetched 2026-12-15.

[^2]: Academic Pack, Part 1: Ciphers, University of Glasgow. <https://www.gla.ac.uk/media/Media_821715_smxx.pdf>. "corresponding to a shift of +3 places." Fetched 2026-12-15.

[^3]: Academic Pack, Part 1: Ciphers, University of Glasgow. <https://www.gla.ac.uk/media/Media_821715_smxx.pdf>. "we don’t apply the same shift to each letter." Fetched 2026-12-15.

[^4]: Scissor skills, Bedfordshire and Luton Children’s Health (NHS). <https://bedslutonchildrenshealth.nhs.uk/child-development-and-growing-up/hand-skills/scissor-skills/>. "Remember children need supervision when using scissors." Fetched 2026-12-15.
