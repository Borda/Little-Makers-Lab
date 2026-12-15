# 🔲 Punched card

Which windows look bright at each stop? A child assigns 1 to an open position and 0 to a covered one. The [paper lock](../paper-lock/README.md) combines two conditions for one key. The reader samples three separate positions per row and preserves their left-to-right order.

## 🧪 Family trial

Use one cereal box or opaque cardstock on a dry indoor table. The adult cuts the 1 cm squares with a craft knife on a mat and puts it away before reading, following the [CPSC Art and Craft Safety Guide](https://www.cpsc.gov/s3fs-public/blk_media_5015.pdf) on adult assistance with cutting and supervision. Face a bright wall in indirect daylight and keep the viewing side and direction steady. If little light comes through or the strip catches, pause. Check that the rows line up and the folds slide freely. The estimated cost for reused carton is CZK 0–10. The ruler, pencil, knife and mat are borrowed. Ages 7–12 and 25 minutes are estimates.

The starting pattern has rows 101, 010 and 110. Predict before sliding to each row and record all three positions in order. Change just one hole for the final challenge. For a real example of data stored through the positions of holes, see [IBM’s punched-card history](https://www.ibm.com/history/punched-card). The card in this lab is a simplified visual reader.

## 📐 Model

The [model](scripts/punched_card.py) traced clear and blocked paths through the trial positions at offsets −3, 0 and +3 cm. The evaluated readouts were 101, 010 and 110, respectively. The design has 0.20 cm total side clearance and 0.08 cm clearance through the folded guide. The camera shows row 2. Brightness, stiffness, hand-cut tolerances and ease of use remain for a family trial.

## 🔬 Checked science

- Data can be stored as holes punched in different positions on a card.[^1]
- In punched cards each hole stood for one bit of data, which matches the card's 1 for a hole and 0 for solid card.[^2] The card here is a simplified visual reader: it uses light through the windows, and the source does not say how the old readers sensed the holes.
- Old computers read data from punched cards by putting each card into a punched card reader.[^3] This is the card's "similar way" example; the lab itself shows only the hole-as-1 idea.
- Children using craft materials need close adult supervision.[^4] This general guide does not mention craft knives, so the adult-only cutting step is a design choice of this lab.
- Unable to verify: that a shop barcode scanner reads light and dark stripes. No allowed source was found in four attempts, so the card no longer says it.

## 📝 Changelog

- **v1.1** — Add checked-science sources and make the adult cutting of holes explicit.
- **v1.0** — Introduce *Punched card* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: IBM history: the punched card, IBM. <https://www.ibm.com/history/punched-card>. "holes punched in different positions on a railway ticket to record traveler details." Fetched 2026-12-15.

[^2]: IBM history: the punched card, IBM. <https://www.ibm.com/history/punched-card>. "redesigned the cards using different sizes and greater numbers of holes with each representing a bit of data." Fetched 2026-12-15.

[^3]: IBM history: the punched card, IBM. <https://www.ibm.com/history/punched-card>. "each card would be inserted into a punched card reader to input data into a tabulating machine." Fetched 2026-12-15.

[^4]: Art and Craft Safety Guide, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/blk_media_5015.pdf>. "Supervise children closely to prevent unintended uses of art materials." Fetched 2026-12-15.
