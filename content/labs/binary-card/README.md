# 🔢 Binary counting card

Which numbers can stay visible to make ten? In [binary search](../binary-search/README.md), visible values tell you where to look for one hidden number. On this card each visible value contributes to the sum. Allow 20 minutes for ages 7–12, both estimates.

## 🧪 Family trial

Use one 24 × 8 cm card and one opaque 10 × 12 cm sheet at a dry indoor table. An adult cuts both to size in advance. The child marks 6, 12 and 18 cm on both long sides, joins the marks and writes 8, 4, 2 and 1 from left to right in the four 6 cm fields. Folding the sheet in half both ways and cutting along the folds with children's scissors gives four 5 × 6 cm covers. If a cover slips, move it back over the whole number. If a number shows through, make new covers from darker or thicker paper. Estimated additional cost is CZK 0 with household paper and a borrowed ruler, pencil and scissors.

Use the same card and covers for all three targets. The child makes up the last one, from 0 to 15. Write a guess for the fields to leave visible before moving any covers. Add the values left showing. If the total misses the target, change the covers and check again. Remove every cover before the next target. The solutions of the given targets are

- **10** shows 8 and 2.
- **7** shows 4, 2 and 1.
- **0**, a possible own target, shows an empty row.

Each visible field contributes its value. Record 1 for visible and 0 for covered, in reading order. For example, 9 is 1001. The four fields have 16 cover arrangements, each with a distinct sum from 0 to 15. The illustration works through 6 so it leaves the given targets for the child.

## 📐 Geometry

The [model](scripts/binary_card.py) verifies the 24 × 8 cm board and the fit of each 5 × 6 cm cover inside its 6 cm field. The minimum edge clearance is 0.50 cm and the smallest overhang beyond any digit is 1.58 cm. It also checks the two loose covers rest clear of the board. The scene uses ideal flat paper. Opacity, print and child use need a physical trial.

## 📚 Sources

- [CS Unplugged, How binary digits work](https://www.csunplugged.org/en/topics/binary-numbers/how-binary-digits-work/) demonstrates doubling place values on separate two-state cards. Here a single marked card takes loose covers, keeping each position fixed during the test.
- Use age-appropriate craft materials under close supervision.

## 🔬 Checked science

- Each card is worth double the one before it: 1, 2, 4, 8.[^1]
- A binary digit is either on or off, so a card counts when it is visible and adds nothing when it is covered.[^2] Reading visible as 1 and covered as 0 gives 9 as 1001, which is 8 + 1. In the same way 6 is 0110, which is 4 + 2.
- Four cards (1, 2, 4, 8) can show 16 different totals, from 0 to 15.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Punched card*. Set the suggested age to 7–12 instead of 6–12. Set the time to 20 minutes instead of 15. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Binary counting card* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.2** — Add checked-science sources and replace the supply list with a ruler, pencil and scissors line.
- **v1.1** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Binary counting card* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: How binary digits work, CS Unplugged (University of Canterbury). <https://www.csunplugged.org/en/topics/binary-numbers/how-binary-digits-work/>. "each card is double the previous one" Fetched 2026-12-15.

[^2]: How binary digits work, CS Unplugged (University of Canterbury). <https://www.csunplugged.org/en/topics/binary-numbers/how-binary-digits-work/>. "The only rule is that their card is either completely visible, or not visible (i.e. flipped over)." Fetched 2026-12-15.

[^3]: How binary digits work, CS Unplugged (University of Canterbury). <https://www.csunplugged.org/en/topics/binary-numbers/how-binary-digits-work/>. "using 4 cards (1, 2, 4, 8) you can represent 16 different numbers (0-15)" Fetched 2026-12-15.
