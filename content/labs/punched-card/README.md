# 🔲 Punched card

What happens to a code made of holes when the card is turned over? The child chooses the holes, reads each row as 1 for light and 0 for solid card, predicts the reading from the other side and checks it. The [paper lock](../paper-lock/README.md) combines two conditions for one key. The reader samples three separate positions per row and preserves their left-to-right order.

## 🧪 Family trial

Use one cereal box or opaque cardstock on a dry indoor table. The child cuts out both parts, draws the cells and shades the squares. The adult cuts the 1 cm squares with a craft knife on a mat and puts it away before reading. Face a bright wall in indirect daylight, never the sun. If the strip catches, open the folds and fold them again with more space. The estimated cost for reused carton is CZK 0–10. The ruler, pencil, scissors, knife and mat are borrowed. Ages 7–12 and 30 minutes are estimates: about 10 minutes for cutting out and drawing, 5 for the adult, 5 for folding and 10 for both readings.

Each card row has one or two holes, so the child can always line up a whole hole with a window. Row 3 has a hole at just one edge, so at least one row changes when the card is turned over. A row with the same state at both edges reads the same from both sides. The pictures use the example rows 101, 010 and 110; the child’s own code will usually differ. The table keeps the guess and the reading for the turned card, and the first reading stays on paper for comparison.

## 📐 Model

The [model](scripts/punched_card.py) traced clear and blocked paths through the trial positions at offsets −3, 0 and +3 cm. The evaluated readouts were 101, 010 and 110, respectively. The reader is 11 cm long, so each folded end reaches only 0.8 cm behind the card and stays clear of the outer holes, which start 1 cm from the edge. The model checks this. The design has 0.20 cm total side clearance and 0.08 cm clearance through the folded guide. The camera shows row 2 with the pencil lines facing the child. Turning the card over about its long axis swaps the outer columns and keeps the row order. Brightness, stiffness, hand-cut tolerances and ease of use remain for a family trial.

## 🔬 Checked science

- Data can be stored as holes punched in different positions on a card.[^1]
- In punched cards each hole stood for one bit of data, which matches the card's 1 for a hole and 0 for solid card.[^2] The card here is a simplified visual reader: it uses light through the windows, and the source does not say how the old readers sensed the holes.
- Old machines read data from punched cards by taking each card into a punched card reader.[^3] The text calls the tabulating machine an old counting machine.
- The reversed reading and the thumb changing sides follow from turning an object over. The child sees both directly, so they need no outside source.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Picture code by rows*. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Punched card* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Add checked-science sources and make the adult cutting of holes explicit.
- **v1.0** — Introduce *Punched card* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: IBM history: the punched card, IBM. <https://www.ibm.com/history/punched-card>. "holes punched in different positions on a railway ticket to record traveler details." Fetched 2026-12-24.

[^2]: IBM history: the punched card, IBM. <https://www.ibm.com/history/punched-card>. "redesigned the cards using different sizes and greater numbers of holes with each representing a bit of data." Fetched 2026-12-24.

[^3]: IBM history: the punched card, IBM. <https://www.ibm.com/history/punched-card>. "each card would be inserted into a punched card reader to input data into a tabulating machine." Fetched 2026-12-24.
