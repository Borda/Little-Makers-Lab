# 🔲 Punched card

What happens to a code made of holes when the card is turned over? The child builds a small reader that stands on its own base, chooses the holes, reads each row as 1 for light and 0 for solid card, predicts the reading from the other side and checks it. The [paper lock](../paper-lock/README.md) combines two conditions for one key. The reader samples three separate positions per row and preserves their left-to-right order.

## 🧪 Family trial

Use one cereal box and a piece of corrugated cardboard from a parcel on a dry indoor table. The child cuts out all the parts and the open notch with scissors, draws the cells, shades the squares, glues the reader and folds its feet. The adult cuts only the 1 cm squares with a craft knife on a mat and puts it away before reading. Stand the reader in front of a bright wall in indirect daylight, never the sun, and look with the eyes level with the windows. The estimated cost for reused carton is CZK 0–10. The ruler, pencil, scissors, glue stick, knife and mat are borrowed. Ages 7–12 and 30–65 minutes are estimates. An earlier desk estimate was shorter: about 20 minutes for drawing and cutting out, 5 for the adult, 10 for gluing and 10 for both readings.

The base stops the card at row 1. Pulling the card up by one cell brings row 2 and then row 3 into the windows, and each finished row comes out above the reader. The card has the same 3 cm strip above and below its cells, so the stop also works when it is turned over or upside down. The sun with 1 and the moon with 0 on the front are the key for writing the code.

Each card row has one or two holes, so the child can always line up a whole hole with a window. Row 3 has a hole at just one edge, so at least one row changes when the card is turned over. A row with the same state at both edges reads the same from both sides. The pictures use the example rows 101, 010 and 110; the child’s own code will usually differ. The table keeps the guess and the reading for the turned card, and the first reading stays on paper for comparison.

The simple version needs no glue. The child lays just the front with its three windows on the card and reads the same rows.

## 📐 Model

The [model](scripts/punched_card.py) builds the base, front, notched back, two rails and the card. It sends rays through whole windows with the card 0, 3 and 6 cm above the base. The readouts are 101, 010 and 110 with the lines facing the child, 101, 010 and 011 with the card turned over, and 011, 010 and 101 with the card upside down. The slot leaves 1 mm on each side of the card and 0.26 cm through its thickness. The reader holds 12 cm of the card at row 1 and 6 cm at row 3. The open notch in the back is 8 cm wide. It clears the outer holes, and the back still covers both edges of the card. The camera shows row 2 with the pencil lines facing the child.

This build with a base, rails and a back has not been tried by hand. Glue strength, the stiffness of the feet, hand-cut tolerances, brightness and the time remain for a family trial.

## 🔬 Checked science

- Data can be stored as holes punched in different positions on a card.[^1]
- In punched cards each hole stood for one bit of data, which matches the card's 1 for a hole and 0 for solid card.[^2] The card here is a simplified visual reader: it uses light through the windows, and the source does not say how the old readers sensed the holes.
- Old machines read data from punched cards by taking each card into a punched card reader.[^3] The text calls the tabulating machine an old counting machine.
- The reversed reading and the thumb changing sides follow from turning an object over. The child sees both directly, so they need no outside source.

## 📝 Changelog

- **v4.0** — Build a reader that stands on its own base, with a front, a notched back and two rails. The base stops the card at row 1. Add a key for 1 and 0 on the front and a simple start without glue. Set the time to 30–65 minutes. Update the model, illustrations and both languages.
- **v3.0** — Add a simpler start and a link to *Picture code by rows*. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Punched card* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Add checked-science sources and make the adult cutting of holes explicit.
- **v1.0** — Introduce *Punched card* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: IBM history: the punched card, IBM. <https://www.ibm.com/history/punched-card>. "holes punched in different positions on a railway ticket to record traveler details." Fetched 2026-12-24.

[^2]: IBM history: the punched card, IBM. <https://www.ibm.com/history/punched-card>. "redesigned the cards using different sizes and greater numbers of holes with each representing a bit of data." Fetched 2026-12-24.

[^3]: IBM history: the punched card, IBM. <https://www.ibm.com/history/punched-card>. "each card would be inserted into a punched card reader to input data into a tabulating machine." Fetched 2026-12-24.
