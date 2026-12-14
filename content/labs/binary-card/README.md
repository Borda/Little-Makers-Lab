# 🔢 Binary counting card

Which numbers can stay visible to make ten? In [binary search](../binary-search/README.md), visible values tell you where to look for one hidden number. On this card each visible value contributes to the sum. Allow 15 minutes for ages 6–12, both estimates.

## 🧪 Family trial

Use one 24 × 8 cm card and four 5 × 6 cm opaque scraps at a dry indoor table. The adult prepares the scraps in advance. Divide the card into four 6 cm fields and write 8, 4, 2 and 1 from left to right with a pencil intended for children. If a cover slips or a number shows through, pause and reposition it or replace it with a stiffer scrap. Estimated additional cost is CZK 0 with household paper and a borrowed ruler and pencil.

Use the same card and covers for all three targets. Write a guess for the fields to leave visible before moving any covers. Add the values left showing. If the total misses the target, change the covers and check again. Remove every cover before the next target. The solutions are

- **10** shows 8 and 2.
- **7** shows 4, 2 and 1.
- **0** shows an empty row.

Each visible field contributes its value. Record 1 for visible and 0 for covered, in reading order. For example, 9 is 1001. The four fields have 16 cover arrangements, each with a distinct sum from 0 to 15. The illustration works through 6 so it leaves the three targets for the child.

## 📐 Geometry

The [model](scripts/binary_card.py) verifies the 24 × 8 cm board and the fit of each 5 × 6 cm cover inside its 6 cm field. The minimum edge clearance is 0.50 cm and the smallest overhang beyond any digit is 1.58 cm. It also checks the two loose covers rest clear of the board. The scene uses ideal flat paper. Opacity, print and child use need a physical trial.

## 📚 Sources

- [CS Unplugged, How binary digits work](https://www.csunplugged.org/en/topics/binary-numbers/how-binary-digits-work/) demonstrates doubling place values on separate two-state cards. Here a single marked card takes loose covers, keeping each position fixed during the test.
- [Health Canada, Arts and crafts safety](https://www.canada.ca/en/health-canada/services/home-garden-safety/use-arts-crafts-materials-safely.html) recommends age-appropriate craft materials and close supervision.

## 📝 Changelog

- **v1.1** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Binary counting card* with Czech and English instructions, printable illustrations and a 3D assembly model.
