# 🔲 Punched card

Which windows look bright at each stop? A child assigns 1 to an open position and 0 to a covered one. The [paper lock](../paper-lock/README.md) combines two conditions for one key. The reader samples three separate positions per row and preserves their left-to-right order.

## 🧪 Family trial

Use one cereal box or opaque cardstock on a dry indoor table. The adult cuts the 1 cm squares with a craft knife on a mat and puts it away before reading, following the [CPSC Art and Craft Safety Guide](https://www.cpsc.gov/s3fs-public/blk_media_5015.pdf) on adult assistance with cutting and supervision. Face a bright wall in indirect daylight and keep the viewing side and direction steady. If little light comes through or the strip catches, pause. Check that the rows line up and the folds slide freely. The estimated cost for reused carton is CZK 0–10. The ruler, pencil, knife and mat are borrowed. Ages 7–12 and 25 minutes are estimates.

The starting pattern has rows 101, 010 and 110. Predict before sliding to each row and record all three positions in order. Change just one hole for the final challenge. For a real example of data stored through the positions of holes, see [IBM’s punched-card history](https://www.ibm.com/history/punched-card). The card in this lab is a simplified visual reader.

## 📐 Model

The [model](scripts/punched_card.py) traced clear and blocked paths through the trial positions at offsets −3, 0 and +3 cm. The evaluated readouts were 101, 010 and 110, respectively. The design has 0.20 cm total side clearance and 0.08 cm clearance through the folded guide. The camera shows row 2. Brightness, stiffness, hand-cut tolerances and ease of use remain for a family trial.

## 📝 Changelog

- **v1.0** — Introduce *Punched card* with Czech and English instructions, printable illustrations and a 3D assembly model.
