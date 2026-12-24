# 🔢 Prime number sieve

How many numbers survive each pass through the sieve? The [binary search](../binary-search/README.md) discards candidates until one target remains. On this card, each pass removes a group with a common factor, leaving all the primes. Allow 45 minutes for ages 7–12, both estimates.

## 🧪 Family trial

Use one A4 sheet, a 30 cm ruler and a pencil with an eraser at a dry indoor table. Turn the sheet sideways. The grid starts at the upper left corner of the sheet, so the paper edges serve as its first two sides and the zero of the ruler has an obvious place. Mark every 2 cm from 2 to 20 cm along the upper and lower edges and join the pairs. Mark the left edge and the last upright line in the same way and join those marks with 10 lines across. Fill in 1 through 100 row by row. Cross out 1, which has only one divisor. Circle one number to cheer for and write three guesses for the unmarked numbers left.

Count in equal jumps through the same grid, crossing out numbers after 2, 3, 5 and 7 in their respective sequences. Begin at 4, 6, 10 and 14. A number already marked still counts as a square in the jump and needs no second mark. If you lose your place, pause and write the multiples beside the grid before resuming. Each pass ends when the next multiple is above 100. Count the unmarked numbers after pass 2, after pass 3 and after all four, before starting the next pass.

| Completed passes | Expected numbers left (count) |
| ---------------- | ----------------------------: |
| 2                |                            50 |
| 2, 3             |                            34 |
| 2, 3, 5, 7       |                            25 |

The four passes eliminate 49, 16, 6 and 3 newly crossed cells. In any composite up to 100, at least one factor is at most 10. That factor has a prime divisor of 2, 3, 5 or 7, so one of those passes catches every composite. The difference asked for in the challenge for ages 7–9 is 49 − 16 = 33. Beyond 100, 121 survives these four passes and needs the pass for 11. The challenge for ages 10–12 lets the child find it among 101 to 130. The square of 13 is 169, so dividing by 11 settles every number left there.

The simpler start stops at 50, where 15 primes remain. The time covers about 15 minutes for the grid, 10 for the numbers and 20 for the passes and counts.

## 📐 Geometry

The [model](scripts/prime_sieve.py) checks that the 20 × 20 cm grid fits on landscape A4 from its upper left corner, with all 100 labels and the first crossings. The marks keep at least 0.07 cm of clearance inside their 2 cm cells, which is the circle around the chosen number, and 0.97 cm of paper stays free below the grid. The pencil rests on the spare strip on the right. The static scene checks placement. Drawing and child use need a physical trial.

The opening stops in the first row of pass 2, so it gives away no count. Both openings show the upper rows at a readable size. The model holds the whole sheet. Estimated additional cost is CZK 0 with household paper and a pencil.

## 📚 Sources

- [University of Houston, Sieve of Eratosthenes](https://www.math.uh.edu/~irina/MATH3336/3336Notes/3336S43.pdf#page=3) illustrates the hundred-square sieve and its successive passes. This card adds count predictions before three checkpoints.
- Use age-appropriate craft materials under close supervision.

## 🔬 Checked science

- A prime number is greater than 1 and has only two factors, 1 and itself.[^1]
- A number with more than two factors is composite, so it can be split into equal rows; seven pebbles cannot, so 7 stays.[^2]
- The number 1 is neither prime nor composite, which is why the sieve crosses it out first.[^3]
- A composite number has a prime divisor no bigger than its square root, so for numbers up to 100 the passes for 2, 3, 5 and 7 catch every composite.[^4] The source states the theorem; the step to 100 uses the square root of 100, which is 10. Beyond 100 the pass for 11 is needed, for example for 121.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Mystery envelopes*. Set the suggested age to 7–12 instead of 8–12. Set the time to 45 minutes instead of 35. Redraw the illustrations in the shared style. Add a picture guide of 4 steps and troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Prime number sieve* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Change the grid to 20 × 20 cm, add stage guesses, reword the challenge, and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Prime number sieve* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 2.4 Find Multiples and Factors, Prealgebra 2e, OpenStax (Rice University). <https://openstax.org/books/prealgebra-2e/pages/2-4-find-multiples-and-factors>. "A prime number is a counting number greater than 1 whose only factors are 1 and itself." Fetched 2026-12-15.

[^2]: 2.4 Find Multiples and Factors, Prealgebra 2e, OpenStax (Rice University). <https://openstax.org/books/prealgebra-2e/pages/2-4-find-multiples-and-factors>. "A number with more than two factors is called a composite number." Fetched 2026-12-15.

[^3]: 2.4 Find Multiples and Factors, Prealgebra 2e, OpenStax (Rice University). <https://openstax.org/books/prealgebra-2e/pages/2-4-find-multiples-and-factors>. "The number 1 is neither prime nor composite. It has only one factor, itself." Fetched 2026-12-15.

[^4]: Primes and Greatest Common Divisor, MATH 3336 Discrete Mathematics, University of Houston. <https://www.math.uh.edu/~irina/MATH3336/3336Notes/3336S43.pdf>. "If n is a composite integer, then n has a prime divisor less than or equal to √n." Fetched 2026-12-15.
