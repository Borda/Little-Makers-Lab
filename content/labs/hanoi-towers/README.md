# 🗼 Towers of Hanoi

Compare one, two and three discs on a tabletop. Each trial starts at A, ends at B and may use C. Move only the top disc and keep larger discs underneath smaller ones. [NIST's puzzle and recursive strategy](https://xlinux.nist.gov/dads/HTML/towersOfHanoi.html) use posts. The marked stations and solid discs here preserve the same rules and make the board easier to build. The child records their actual move count. A shortest route is possible in 1, 3 or 7 moves, respectively.

Use flat reclaimed cardboard and paper. Allow an estimated CZK 0–10 in consumables and use existing scissors and a ruler. An adult cuts the discs. Clear a flat indoor table and pause if the mat slips or pieces are damaged. The 4 cm smallest disc avoids introducing pins or beads. Keep loose craft scraps away from toddlers. [CPSC toy safety guidance](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Toys)

## 📐 Geometry

The model checks spacing and seating for 4, 6 and 8 cm discs at three stations on a 29.7 × 12 cm mat. Measured station margin is 1.79 cm, the gap between outlines is 0.88 cm, and the three-disc stack is 0.60 cm high. The model also checks the shortest legal routes by enumerating the possible moves. Cut quality, print, prototype and child trials are pending.

## 🔬 Checked science

- The puzzle rule is to move one disc at a time without putting a larger disc on a smaller one.[^1] The source uses posts; the card uses marked spots.
- The shortest solution takes 2^n-1 moves for n discs (n is a superscript on the page), so 1, 3 and 7 moves for one, two and three discs.[^2]
- To free the bottom disc, first move the smaller tower aside, then move the bottom disc, then rebuild the smaller tower on top.[^3]

## 📝 Changelog

- **v2.1** — Add a crane operator role and tally moves around the largest disc.
- **v2.0** — Add family play and discovery tasks to *Towers of Hanoi* and revise the trial instructions.
- **v1.2** — Show disc preparation, a single legal move and the tally for each turn.
- **v1.1** — Add checked-science sources and specify disc sizes, tally-mark counting and the start spot.
- **v1.0** — Introduce *Towers of Hanoi* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: towers of Hanoi, Dictionary of Algorithms and Data Structures, NIST. <https://xlinux.nist.gov/dads/HTML/towersOfHanoi.html>. "move the disks from one post to another one at a time without putting a larger disk on a smaller one." Fetched 2026-12-15.

[^2]: towers of Hanoi, Dictionary of Algorithms and Data Structures, NIST. <https://xlinux.nist.gov/dads/HTML/towersOfHanoi.html>. "The minimum is 2^n-1 moves." Fetched 2026-12-15.

[^3]: towers of Hanoi, Dictionary of Algorithms and Data Structures, NIST. <https://xlinux.nist.gov/dads/HTML/towersOfHanoi.html>. "recursively move the top n-1 disks from post A to C, 2) move the nth disk from A to B." Fetched 2026-12-15.
