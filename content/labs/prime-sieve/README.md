# 🔢 Prime number sieve

How many numbers survive each pass through the sieve? The [binary search](../binary-search/README.md) discards candidates until one target remains. On this card, each pass removes a group with a common factor, leaving all the primes. Allow 35 minutes for ages 8–12, both estimates.

## 🧪 Family trial

Use one A4 sheet, a ruler and child-appropriate pencils at a dry indoor table. Turn the sheet sideways so the square and notes fit side by side. Make 100 cells by drawing a 10 × 10 grid with 2 cm sides as pictured. Fill in 1 through 100 row by row. Cross out 1, which has only one divisor. Predict how many unmarked numbers will remain after the passes for 2, 3 and 7.

Count in equal jumps through the same grid, crossing out numbers after 2, 3, 5 and 7 in their respective sequences. Begin at 4, 6, 10 and 14. A number already marked stays marked. If you lose your place, pause and write the multiples beside the grid before resuming. Each pass ends when the next multiple is above 100. Record the unmarked count at the three checkpoints and compare it with your guess.

| Completed passes | Expected numbers left (count) |
| ---------------- | ----------------------------: |
| 2                |                            50 |
| 2, 3             |                            34 |
| 2, 3, 5, 7       |                            25 |

The four passes eliminate 49, 16, 6 and 3 newly crossed cells. In any composite up to 100, at least one factor is at most 10. That factor has a prime divisor of 2, 3, 5 or 7, so one of those passes catches every composite. Within a larger square, 121 survives these four passes and needs the pass for 11.

## 📐 Geometry

The [model](scripts/prime_sieve.py) checks that the 20 × 20 cm grid fits on landscape A4, with all 100 labels and the first pass marked. Each number and crossing fits its 2 cm cell, with at least 0.24 cm of clearance at the displayed precision. The square sits approximately 0.47 cm from the paper edge. The static scene checks placement. Printing and child use need a physical trial.

Estimated additional cost is CZK 0 with household paper and pencils. Use an ordinary pencil for the crossings if a coloured pencil is unavailable. The red pencil marks on the model make the completed pass visible.

## 📚 Sources

- [University of Houston, Sieve of Eratosthenes](https://www.math.uh.edu/~irina/MATH3336/3336Notes/3336S43.pdf#page=3) illustrates the hundred-square sieve and its successive passes. This card adds count predictions before three checkpoints.
- Use age-appropriate craft materials under close supervision.

## 🔬 Checked science

- A prime number is greater than 1 and has only two factors, 1 and itself.[^1]
- A number with more than two factors is composite, so it can be split into equal rows; seven pebbles cannot, so 7 stays.[^2]
- The number 1 is neither prime nor composite, which is why the sieve crosses it out first.[^3]
- A composite number has a prime divisor no bigger than its square root, so for numbers up to 100 the passes for 2, 3, 5 and 7 catch every composite.[^4] The source states the theorem; the step to 100 uses the square root of 100, which is 10. Beyond 100 the pass for 11 is needed, for example for 121.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Prime number sieve* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Change the grid to 20 × 20 cm, add stage guesses, reword the challenge, and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Prime number sieve* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 2.4 Find Multiples and Factors, Prealgebra 2e, OpenStax (Rice University). <https://openstax.org/books/prealgebra-2e/pages/2-4-find-multiples-and-factors>. "A prime number is a counting number greater than 1 whose only factors are 1 and itself." Fetched 2026-12-15.

[^2]: 2.4 Find Multiples and Factors, Prealgebra 2e, OpenStax (Rice University). <https://openstax.org/books/prealgebra-2e/pages/2-4-find-multiples-and-factors>. "A number with more than two factors is called a composite number." Fetched 2026-12-15.

[^3]: 2.4 Find Multiples and Factors, Prealgebra 2e, OpenStax (Rice University). <https://openstax.org/books/prealgebra-2e/pages/2-4-find-multiples-and-factors>. "The number 1 is neither prime nor composite. It has only one factor, itself." Fetched 2026-12-15.

[^4]: Primes and Greatest Common Divisor, MATH 3336 Discrete Mathematics, University of Houston. <https://www.math.uh.edu/~irina/MATH3336/3336Notes/3336S43.pdf>. "If n is a composite integer, then n has a prime divisor less than or equal to √n." Fetched 2026-12-15.
