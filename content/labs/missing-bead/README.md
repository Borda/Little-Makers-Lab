# 🔎 Missing bead puzzle

Can a child find a hidden change by counting? In this chapter 12 activity, row and column parity reveal where one flat paper counter has been removed. The nearby Missing Object activity uses observation and memory. Allow about 20 minutes for ages 7–12 and invite a partner to play.

## 🧪 Family trial

Use an indoor table. The adult cuts nine paper counters, sets the scissors aside and keeps one counter off the board for the addition challenge. Label columns A–D and rows 1–4. Begin as shown with two counters in every row and column. The partner hides a single counter while the solver looks away. The solver names the odd row and odd column, points to their crossing and compares with the partner's answer. Restore that counter and verify the even starting counts before the second and third rounds. The partner can choose a different position each time. Stop if a piece is lost or more than one has moved and restore the starting arrangement before continuing.

Adding one counter in an empty cell also changes exactly one row count and one column count from even to odd. Removing two from the same row leaves that row even and changes two columns, so the two odd columns alone cannot tell you which row lost its counters.

## 📐 Geometry

The [model](scripts/missing_bead.py) places a 12 × 12 cm grid on a 16 × 16 cm paper board. Each 3 cm cell holds one counter at most. Eight 2.1 cm counters rest flat with 0.45 cm from the counter edge to the nominal cell boundary. The checker verifies two counters per line at the start and the correct row and column clue for all eight possible single removals. The model establishes arrangement and fit. Family timing, a print trial and testing with children remain pending.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with a reused sheet, a card offcut and household tools. No purchases or current prices were recorded.

- [CS Unplugged, Parity magic](https://www.csunplugged.org/en/topics/error-detection-and-correction/parity-magic-junior/) locates a turned card by the row and column with an odd number of marked cards. This version removes a paper counter and uses a prearranged four-by-four grid.
- [Leicestershire Partnership NHS Trust, Let me cut with scissors](https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2) recommends safety supervision and putting down scissors before changing activities. Here the adult handles the cutting.
- [American Academy of Pediatrics, Home safety](https://www.healthychildren.org/English/safety-prevention/at-home/Pages/Home-Safety-Heres-How.aspx) advises keeping small objects such as beads out of reach of young children. Pick up all the counters after play.

## 🔬 Checked science

- A grid whose every row and column holds an even number of counters is the starting position for the trick. [^1]
- After one item changes, the only row and the only column with an odd count cross at that item. [^2] The source turns a card over and this card removes a counter, which changes the same one row count and one column count by one, so the finding rule is the same.
- Small objects such as beads can be swallowed and can cause choking, so count the counters back into storage after play. [^3]
- An adult supervises the scissors and puts them down before the next activity. [^4] [^5]

## 📝 Changelog

- **v1.1** — Add checked-science sources, an adult cutting step and a clearer odd-count reason.
- **v1.0** — Introduce *Missing bead puzzle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Parity magic, CS Unplugged (Computer Science Education Research Group, University of Canterbury). <https://www.csunplugged.org/en/topics/error-detection-and-correction/parity-magic-junior/>. "make sure that the number of black sides showing in each row and column is an even number." Fetched 2026-12-15.

[^2]: Parity magic, CS Unplugged (Computer Science Education Research Group, University of Canterbury). <https://www.csunplugged.org/en/topics/error-detection-and-correction/parity-magic-junior/>. "the row with an odd number of black squares, and the column that has an odd number of black squares." Fetched 2026-12-15.

[^3]: Home Safety: Here’s How, American Academy of Pediatrics (HealthyChildren.org). <https://www.healthychildren.org/English/safety-prevention/at-home/Pages/Home-Safety-Heres-How.aspx>. "Check floors constantly for small objects that can be dangerous if a child swallows them. Examples include coins, beads, buttons, pins and pills." Fetched 2026-12-15.

[^4]: Let me: cut with scissors, Leicestershire Partnership NHS Trust. <https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf>. "Children with scissors should be supervised at all times." Fetched 2026-12-15.

[^5]: Let me: cut with scissors, Leicestershire Partnership NHS Trust. <https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf>. "Scissors should be put down before moving onto the next activity." Fetched 2026-12-15.
