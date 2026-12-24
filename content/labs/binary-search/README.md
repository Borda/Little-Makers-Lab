# 🔢 Halving the search

How many cards do you turn over to find a number? In the [grid algorithm](../grid-algorithm/README.md), the next arrow is fixed from the start. In this activity the number on each card tells you where to look next.

## 🧪 Family trial

An adult cuts seven cards of 5 × 8 cm from one opaque A4 sheet of card before the activity. The sheet yields up to ten. Seven matching blank cards work too if two digits fit and the backs hide the numbers. Choose a pencil intended for children. Estimated extra cost is CZK 0 with scraps and a household pencil. Ages 7–12 and 15 minutes are estimates.

1. Write 1, 3, 4, 7, 10, 12 and 15 on separate cards. Sort them from left to right. Have an adult check the order. Turn each card face down in its own place.
2. Write a guess for each of the three targets. Vary only the target. Always turn over the middle card of the remaining row, even if you remember the answer. Stop on a match. Otherwise leave just the side that can contain the target in the row. Slide the open card and the other side a little forwards, away from the child, so that every card keeps its place in the order.
3. Turned cards stay face up, so the child counts them at the end, including the match. Compare with the guess, then slide all seven cards back into one row, face down.

The comparison rule follows the NIST definition.[^1] Seven cards leave three after the first miss and one after a second miss. Each remaining group has a unique middle. The [explanation drawing](drawings/halves.svg) shows a target larger than 7, which rules out the three cards on the left. The [walkthrough](drawings/walkthrough.svg) shows a smaller target.

| Target number | Expected cards revealed in order | Turns (count) |
| ------------- | -------------------------------- | ------------: |
| 3             | 7 → 3                            |             2 |
| 15            | 7 → 12 → 15                      |             3 |
| 7             | 7                                |             1 |

These are predictions from the rule. In the first challenge, 1, 4, 10 and 15 take three turns, 12 takes two and 7 takes one. In the last challenge, keep the target at 15 and change only the search method. Starting at the left and checking one card at a time takes seven turns. In the easier start with cards 1, 3 and 4, number 4 takes two turns.

## 📐 Model

The [model](scripts/binary_search.py) checks one [starting arrangement](dimensions.yaml) shared by all three targets. The seven evaluated meshes measured 5 × 8 cm each and 0.035 cm thick, with 0.6 cm between neighbours. All seven rested on the table. The closest digit to an edge was on card 10, with 0.964 cm of clear paper. The pencil illustrates scale. The static check covers placement only. Paper opacity, handling, print clarity and a child following the search rule still need a family trial.

## 🔬 Checked science

- Binary search works on a sorted list. It compares the target with the middle item and repeatedly halves the part that can still hold the target.[^1]
- Every doubling of the range costs one more question, so 7 cards need at most 3 turns because 7 is one less than 2 × 2 × 2.[^2] The source states the doubling rule for guessing a number; the count for exactly 7 cards follows from it by arithmetic.
- Binary search is also called dictionary search.[^3] The source names the method; it does not claim that every reader halves a printed book by hand.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Mystery object*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Halving the search* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Add checked-science sources and clarify the sorted-row reason and adult supervision.
- **v1.0** — Introduce *Halving the search* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: binary search, Dictionary of Algorithms and Data Structures, National Institute of Standards and Technology. <https://xlinux.nist.gov/dads/HTML/binarySearch.html>. "If the value of the search key is less than the item in the middle of the interval, narrow the interval to the lower half." The page begins "Search a sorted array by repeatedly dividing the search interval in half." Fetched 2026-12-24.

[^2]: Computer Science Unplugged, University of Canterbury. <https://classic.csunplugged.org/documents/books/english/CSUnplugged_OS_2015_v3.1.pdf>. "Every time the range doubles you just need one more question to find the answer." Fetched 2026-12-15.

[^3]: CS100M Lab 12: Binary Search / Dictionary Search, Cornell University. <https://www.cs.cornell.edu/courses/cs100m/2006sp/Exercises/L12/lab12.pdf>. "Binary Search (a.k.a. lexicographic or dictionary search)." Fetched 2026-12-15.
