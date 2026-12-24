# 🁫 Chain reaction machine

Tip one domino and see whether the last one sets a light toy car rolling. Compare 2, 3 and 6 cm gaps between the same six upright dominoes. The car stands first, with tape on the floor beside one rear wheel. The row grows backwards from it, starting 1 cm behind the car. The tape brings the car back to the same place for every run. Keep the floor, alignment, starting nudge and car the same. Write a guess for all three gaps before the first run, then record whether the rear wheel left the tape.

## 🧪 Family trial

Use a smooth, level indoor floor away from foot traffic. Use a lightweight car with freely turning wheels and six matching dominoes, about 5 cm tall, or matching flat wooden blocks. Collect every piece after the trial. Keep pieces away from children under three. The activity suits ages 7–12, who can measure the gaps and set up the row alone. Younger children can play the easier version with three dominoes. Reused toys and tools cost nothing if available. Allow up to CZK 10 for tape and a pencil already in use, or borrow the toys if needed. These are supply estimates.

[J. M. J. van Leeuwen’s study](https://arxiv.org/pdf/physics/0401018) analyses the forces between falling dominoes.[^1] Here the child checks whether the final domino sets the car rolling.

## 📐 Model

The [geometry](dimensions.yaml) uses tiles 5 cm tall, 2.5 cm wide and 0.8 cm thick. The [model](scripts/domino_chain.py) compares the three measured face-to-face gaps and checks each setup against the reach of a falling tile rotating about its front bottom edge. It checks the fixed car clearance and measures wheel contact with the floor. The checked gaps are 2, 3 and 6 cm. In the front-edge pivot model the first two gaps allow contact above the middle of the next tile and a 6 cm gap is wider than the 5.06 cm maximum reach. The low car body sits 1 cm beyond the last tile, and all four tyres contact the floor. The opening shows the 3 cm setup before the first push.

> [!NOTE]
> Check whether the car actually rolls with the supplied pieces. The model establishes static placement and theoretical reach. A physical family trial is pending.

## 🔬 Checked science

- After a falling domino strikes the next one it keeps pushing on it, so the fall passes down the row.[^1]
- Only a window of gaps lets the chain run, so a chain with a gap outside it does not run.[^2] The window depends on how thick the dominoes are, so the card’s 2, 3 and 6 cm gaps are a test of the idea, not exact limits.
- The widest gap is the height of a domino, so a 6 cm gap between 5 cm dominoes is too wide.[^3] The source states the limit as the gap reaching the domino height h; the lab’s own 5.06 cm reach is a geometric estimate for these tiles, and the real limit is a little lower.
- Small pieces are a choking hazard for children under 3, so the dominoes, tape and car stay out of their reach.[^4]
- In an earthquake in 1989, library bookshelves toppled like dominoes.[^5] The card says “similarly” because the shaking ground tipped the shelves, not one push of a finger.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Chain over the rim*. Set the suggested age to 7–12 instead of 6–12. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Chain reaction machine* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Chain reaction machine* and update the supporting notes.
- **v1.1** — Add checked-science sources behind the domino spacing and chain claims.
- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Chain reaction machine* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The Domino Effect, J. M. J. van Leeuwen, Leiden University (arXiv physics/0401018). <https://arxiv.org/pdf/physics/0401018>. "the domino, after having struck the next one, keeps pushing on it." Fetched 2026-12-15.

[^2]: The Domino Effect, J. M. J. van Leeuwen, Leiden University (arXiv physics/0401018). <https://arxiv.org/pdf/physics/0401018>. "form a window of separations for the existence of the domino effect, which depends on the thickness d/h." Fetched 2026-12-15.

[^3]: The Domino Effect, J. M. J. van Leeuwen, Leiden University (arXiv physics/0401018). <https://arxiv.org/pdf/physics/0401018>. "approaches its maximum s = h." Fetched 2026-12-15.

[^4]: Small Parts Ban and Choking Hazard Labeling, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products>. "Children’s products that are intended for use by children under 3 that present a choking, aspiration, or ingestion hazard" Fetched 2026-12-15.

[^5]: Earthquake economics, Stanford University. <https://quake06.stanford.edu/7-earthquake-economics>. "During the 1989 Loma Prieta quake, bookshelves in libraries throughout the Stanford campus toppled like dominoes." Fetched 2026-12-24.
