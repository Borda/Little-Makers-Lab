# 🧶 Sharing string in equal lengths

Try 4, 6 and 9 cm paper gauges against the same straight 18 and 24 cm strings. Start both measurements at the same end and leave the strings relaxed and straight. Guess whether each gauge will leave both remainders at zero, then move it one position at a time and measure what is left. Keep both strings uncut until the best gauge is known. Plan 0–10 CZK for short scrap yarn and paper, using your own ruler, pencil and scissors.

## 📐 Geometry

The [model](scripts/sharing_string.py) measures both strands and the three gauges. It verifies their contact with the sheet and a shared start line for both strands. At 4 cm the remainders are 2 and 0 cm. At 6 cm they are both zero with 3 and 4 pieces. At 9 cm they are 0 and 6 cm. Any equal piece length that divides both original strings must also divide their 6 cm difference. Thus a length greater than 6 cm cannot divide both. These are geometric and arithmetic checks. Cutting accuracy and physical, print and family trials are pending.

## 📚 Sources

- The [University of Waterloo CEMC lesson](https://courseware.cemc.uwaterloo.ca/27/assignments/538/5) uses a rope-cutting example to teach greatest common factors. This version uses shorter lengths and measures leftovers before cutting.
- An adult supervises cutting with round-ended scissors. [Bedfordshire and Luton Children’s Health](https://bedslutonchildrenshealth.nhs.uk/child-development-and-growing-up/hand-skills/scissor-skills/)

## 📝 Changelog

- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Dividing strings* with Czech and English instructions, printable illustrations and a 3D assembly model.
