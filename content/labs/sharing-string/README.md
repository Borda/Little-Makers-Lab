# 🧶 Sharing string in equal lengths

Cut two strings, 18 and 24 cm long, and tape them straight along one start line. Guess whether a paper gauge of 4, 6 or 9 cm leaves nothing on both. Step it along, mark each end in the colour of the gauge and measure what is left. A leftover of up to 3 mm counts as zero, because the wrong gauges leave at least 2 cm. This limit is a design choice that needs a family trial. Keep both strings uncut until the best gauge is known. One metre of string covers the two lengths and the challenge with 15 and 25 cm. Use string that does not stretch. Plan 0–30 CZK for string, paper and tape, using your own ruler, pens and scissors. The child cuts paper and string with round-ended scissors beside an adult.

## 📐 Geometry

The [model](scripts/sharing_string.py) measures both strings and the three gauges, each 2 cm wide. It verifies their contact with an A4 sheet and a shared start line for both strings. The strings lie at least 4 cm apart on the landscape sheet, so a 2 cm gauge fits between them. Four pieces of tape hold the strings 1.2 cm from their ends. At 4 cm the remainders are 2 and 0 cm. At 6 cm they are both zero with 3 and 4 pieces. At 9 cm they are 0 and 6 cm. Any equal piece length that divides both original strings must also divide their 6 cm difference. Thus a length greater than 6 cm cannot divide both. These are geometric and arithmetic checks. Cutting accuracy and physical, print and family trials are pending.

## 📚 Sources

- The [University of Waterloo CEMC lesson](https://courseware.cemc.uwaterloo.ca/27/assignments/538/5) uses a rope-cutting example to teach greatest common factors. This version uses shorter lengths and measures leftovers before cutting.
- An adult supervises cutting with round-ended scissors.

## 🔬 Checked science

- The longest length that divides both 18 and 24 exactly is their greatest common factor, 6. [^1] [^2]
- Any shorter common length, such as 1, 2 or 3, also fits both strings, and 4 and 9 do not fit both. [^2] The common factors of 18 and 24 are 1, 2, 3 and 6.
- A gauge that fits both strings must also fit their difference of 6 cm, so it cannot be longer than 6 cm. [^3]
- The largest square tile that covers a rectangle without cuts is found in the same way, from the common factors of its two sides. [^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Prime number sieve*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Add a picture guide of 4 steps. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Dividing strings* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.2** — Add checked-science sources on common divisors and change the gauges to 2 cm wide paper strips.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Dividing strings* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Lesson 7: The Greatest Common Factor, CEMC Open Courseware, University of Waterloo. <https://courseware.cemc.uwaterloo.ca/27/assignments/538/5>. "The greatest common factor (GCF) of a group of numbers is the largest positive integer that divides evenly into all the numbers in the group." Fetched 2026-12-15.

[^2]: Lesson 7: The Greatest Common Factor, CEMC Open Courseware, University of Waterloo. <https://courseware.cemc.uwaterloo.ca/27/assignments/538/5>. "we see that the common factors are 1, 2, 3, 6." (Displayed text; the page source writes the numbers inside math markup.) Fetched 2026-12-15.

[^3]: Section 3.3, The Euclidean Algorithm, Introduction to Higher Mathematics, Whitman College. <https://www.whitman.edu/mathematics/higher_math_online/section03.03.html>. "divides both a and b, then it also divides a-by" (Displayed text; the page source writes the letters inside math markup.) Fetched 2026-12-24.

[^4]: Lesson 7: The Greatest Common Factor, CEMC Open Courseware, University of Waterloo. <https://courseware.cemc.uwaterloo.ca/27/assignments/538/5>. "We see that the largest tile is the square tile with side length 4." (For a rectangle of 12 by 20 units. The page source writes the number inside math markup.) Fetched 2026-12-24.
