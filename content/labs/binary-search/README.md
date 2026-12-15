# 🔢 Halving the search

How many cards do you turn over to find a number? In the [grid algorithm](../grid-algorithm/README.md), the next arrow is fixed from the start. In this activity the number on each card tells you where to look next.

## 🧪 Family trial

Use seven matching, opaque paper scraps and a pencil at an indoor table. The pictured cards measure 5 × 8 cm. Smaller scraps work if two digits fit and the backs hide the numbers. Choose a pencil intended for children, following the [CPSC Art and Craft Safety Guide, page 5](https://www.cpsc.gov/s3fs-public/blk_media_5015.pdf#page=5). Estimated extra cost is CZK 0 with scraps and a household pencil. Ages 7–12 and 15 minutes are estimates.

1. Write 1, 3, 4, 7, 10, 12 and 15 on separate cards. Sort them from left to right. Have an adult check the order. Turn each card face down in its own place. If the order gets mixed up, pause and rebuild the row.
2. Vary only the target. For each search, predict how many cards you will reveal. Always turn over the middle card of the remaining row, even if you remember the answer. Stop on a match. Otherwise keep just the side that can contain the target.
3. Count every reveal including the match. Exclude preparation and reset turns. Compare with the prediction, then restore all seven cards in order, face down.

The [NIST definition of binary search](https://xlinux.nist.gov/dads/HTML/binarySearch.html) supplies the comparison rule. Seven cards leave three after the first miss and one after a second miss. Each remaining group has a unique middle. The [drawing](drawings/halves.svg) uses a separate example. When searching for 10, revealing 7 rules out 7 and all three cards to its left.

| Target number | Expected cards revealed in order | Turns (count) |
| ------------- | -------------------------------- | ------------: |
| 3             | 7 → 3                            |             2 |
| 15            | 7 → 12 → 15                      |             3 |
| 7             | 7                                |             1 |

These are predictions from the rule. In the final challenge, keep the target at 15 and change only the search method. Starting at the left and checking one card at a time takes seven turns.

## 📐 Model

The [model](scripts/binary_search.py) checks one [starting arrangement](dimensions.yaml) shared by all three targets. The seven evaluated meshes measured 5 × 8 cm each and 0.035 cm thick, with 0.6 cm between neighbours. All seven rested on the table. The closest digit to an edge was on card 10, with 0.964 cm of clear paper. The pencil illustrates scale. The static check covers placement only. Paper opacity, handling, print clarity and a child following the search rule still need a family trial.

## 🔬 Checked science

- Binary search works on a sorted list and repeatedly halves the part that can still hold the target.[^1]
- Every doubling of the range costs one more question, so 7 cards need at most 3 turns because 7 is one less than 2 × 2 × 2.[^2] The source states the doubling rule for guessing a number; the count for exactly 7 cards follows from it by arithmetic.
- Searching a dictionary is a standard example of binary search, because its entries are sorted.[^3] The source says the search window is repeatedly halved; it does not claim every reader halves a printed book by hand.
- Adults supervise closely when children use art materials such as pencils.[^4]

## 📝 Changelog

- **v1.1** — Add checked-science sources and clarify the sorted-row reason and adult supervision.
- **v1.0** — Introduce *Halving the search* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: binary search, Dictionary of Algorithms and Data Structures, National Institute of Standards and Technology. <https://xlinux.nist.gov/dads/HTML/binarySearch.html>. "Search a sorted array by repeatedly dividing the search interval in half." Fetched 2026-12-15.

[^2]: Computer Science Unplugged, University of Canterbury. <https://classic.csunplugged.org/documents/books/english/CSUnplugged_OS_2015_v3.1.pdf>. "Every time the range doubles you just need one more question to find the answer." Fetched 2026-12-15.

[^3]: CS100M Lab 12: Binary Search / Dictionary Search, Cornell University. <https://www.cs.cornell.edu/courses/cs100m/2006sp/Exercises/L12/lab12.pdf>. "Binary Search (a.k.a. lexicographic or dictionary search)." Fetched 2026-12-15.

[^4]: Art and Craft Safety Guide, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/blk_media_5015.pdf>. "Supervise children closely to prevent unintended uses of art materials." Fetched 2026-12-15.
