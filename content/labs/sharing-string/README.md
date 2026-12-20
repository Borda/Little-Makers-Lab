# 🧶 Sharing string in equal lengths

Try 4, 6 and 9 cm paper gauges against the same straight 18 and 24 cm strings. Start both measurements at the same end and leave the strings relaxed and straight. Guess whether each gauge will leave both remainders at zero, then move it one position at a time and measure what is left. Keep both strings uncut until the best gauge is known. Plan 0–10 CZK for short scrap yarn and paper, using your own ruler, pencil and scissors.

## 📐 Geometry

The [model](scripts/sharing_string.py) measures both strands and the three gauges. It verifies their contact with the sheet and a shared start line for both strands. At 4 cm the remainders are 2 and 0 cm. At 6 cm they are both zero with 3 and 4 pieces. At 9 cm they are 0 and 6 cm. Any equal piece length that divides both original strings must also divide their 6 cm difference. Thus a length greater than 6 cm cannot divide both. These are geometric and arithmetic checks. Cutting accuracy and physical, print and family trials are pending.

## 📚 Sources

- The [University of Waterloo CEMC lesson](https://courseware.cemc.uwaterloo.ca/27/assignments/538/5) uses a rope-cutting example to teach greatest common factors. This version uses shorter lengths and measures leftovers before cutting.
- An adult supervises cutting with round-ended scissors.

## 🔬 Checked science

- The longest length that divides both 18 and 24 exactly is their greatest common factor, 6. [^1] [^2]
- Any shorter common length, such as 1, 2 or 3, also fits both strings, and 4 and 9 do not fit both. [^2] The common factors of 18 and 24 are 1, 2, 3 and 6.
- No equal piece longer than 6 cm fits both strings, since the common factors of 18 and 24 stop at 6. [^2] The card’s second argument, through the 6 cm difference between the strings, is plain arithmetic: unable to verify against a source.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Dividing strings* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.2** — Add checked-science sources on common divisors and change the gauges to 2 cm wide paper strips.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Dividing strings* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Lesson 7: The Greatest Common Factor, CEMC Open Courseware, University of Waterloo. <https://courseware.cemc.uwaterloo.ca/27/assignments/538/5>. "The greatest common factor (GCF) of a group of numbers is the largest positive integer that divides evenly into all the numbers in the group." Fetched 2026-12-15.

[^2]: Lesson 7: The Greatest Common Factor, CEMC Open Courseware, University of Waterloo. <https://courseware.cemc.uwaterloo.ca/27/assignments/538/5>. "we see that the common factors are 1, 2, 3, 6." (Displayed text; the page source writes the numbers inside math markup.) Fetched 2026-12-15.
