# 🔎 Missing bead puzzle

Can a child find a hidden change by counting? In this chapter 12 activity, row and column parity reveal where one flat paper counter has been removed. The nearby Missing Object activity uses observation and memory. Allow about 20 minutes for ages 7–12 and invite a partner to play. The next lab in the trail is *One-stroke drawing*, where odd counts show where to start.

## 🧪 Family trial

Use an indoor table. The child draws a 12 × 12 cm square on an A4 sheet, marks every 3 cm and joins the marks. The easier start folds the sheet into 16 boxes of about 5 × 7 cm instead. The adult cuts nine paper counters, sets the scissors aside and keeps one counter off the board for the addition challenge. The child labels columns A–D and rows 1–4. Begin as shown with two counters in every row and column. The partner hides a single counter while the solver looks away and remembers its place. The solver finds the row and the column with only one counter, writes the guess as a number and a letter and compares it with the partner's answer. Restore that counter and verify the even starting counts before the second and third rounds. The partner can choose a different position each time. Stop if a piece is lost or more than one has moved and restore the starting arrangement before continuing.

Adding one counter in an empty cell also changes exactly one row count and one column count from two to three. Removing two from the same row leaves that row even and changes two columns, so the two odd columns alone cannot tell you which row lost its counters. Removing two from different rows leaves two odd rows.

## 📐 Geometry

The [model](scripts/missing_bead.py) places a 12 × 12 cm grid in the middle of a whole A4 sheet, 29.7 × 21 cm. Each 3 cm cell holds one counter at most. Eight 2.1 cm counters rest flat with 0.45 cm from the counter edge to the nominal cell boundary. The checker verifies two counters per line at the start and the correct row and column clue for all eight possible single removals. The model establishes arrangement and fit. Family timing, a print trial and testing with children remain pending.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with a reused sheet, a 10 × 10 cm card offcut and household tools. No purchases or current prices were recorded.

- [CS Unplugged, Parity magic](https://www.csunplugged.org/en/topics/error-detection-and-correction/parity-magic-junior/) locates a turned card by the row and column with an odd number of marked cards. This version removes a paper counter and uses a prearranged four-by-four grid.
- The adult handles the cutting.
- [American Academy of Pediatrics, Home safety](https://www.healthychildren.org/English/safety-prevention/at-home/Pages/Home-Safety-Heres-How.aspx) advises keeping small objects such as beads out of reach of young children. Pick up all the counters after play.

## 🔬 Checked science

- A grid whose every row and column holds an even number of counters is the starting position for the trick. [^1]
- After one item changes, the only row and the only column with an odd count cross at that item. [^2] The source turns a card over and this card removes a counter, which changes the same one row count and one column count by one, so the finding rule is the same.
- Small objects such as beads can be swallowed and can cause choking, so count the counters back into storage after play. [^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *One-stroke drawing*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Missing bead puzzle* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Add checked-science sources, an adult cutting step and a clearer odd-count reason.
- **v1.0** — Introduce *Missing bead puzzle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Parity magic, CS Unplugged (Computer Science Education Research Group, University of Canterbury). <https://www.csunplugged.org/en/topics/error-detection-and-correction/parity-magic-junior/>. "make sure that the number of black sides showing in each row and column is an even number." Fetched 2026-12-15.

[^2]: Parity magic, CS Unplugged (Computer Science Education Research Group, University of Canterbury). <https://www.csunplugged.org/en/topics/error-detection-and-correction/parity-magic-junior/>. "the row with an odd number of black squares, and the column that has an odd number of black squares." Fetched 2026-12-15.

[^3]: Home Safety: Here’s How, American Academy of Pediatrics (HealthyChildren.org). <https://www.healthychildren.org/English/safety-prevention/at-home/Pages/Home-Safety-Heres-How.aspx>. "Check floors constantly for small objects that can be dangerous if a child swallows them. Examples include coins, beads, buttons, pins and pills." Fetched 2026-12-15.
