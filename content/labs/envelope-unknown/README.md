# ✉️ Mystery envelopes

Ages 7–12 with an adult, about 30 minutes, challenging. Can a friend work out how many cards hide in one envelope when told only the total, with two loose cards added? The child cuts 20 cards from one A4 sheet, fills three envelopes with the same secret number, adds two loose cards and says the total. The friend guesses before the envelopes are opened. The lab fills the early-algebra gap in the chapter: an unknown quantity is found by undoing what is known. The nearest labs differ. [Missing bead](../missing-bead/README.md) finds one hidden counter by checking odd rows and columns, and [sharing string](../sharing-string/README.md) asks about divisors. Here the hidden number is the same in three places and the child reasons from one total.

## 🧪 Family trial

Work at a table indoors. Provide three identical envelopes of at least 11 × 16 cm, one sheet of A4 paper, scissors, a 30 cm ruler and a pencil.

1. Mark 5 cm steps on all four edges of the A4 sheet, join them into four columns and five rows and cut out 20 cards. Two copies of the printed template give the same 20 cards.
2. The friend turns away. The hider deals one card at a time into the three envelopes, for 2 to 6 rounds, and leaves two cards outside. An adult hides when the child plays alone.
3. The hider counts all 20 or fewer cards, writes the total and says that number and that the envelopes match. The flaps stay unglued and the spare cards stay hidden.
4. The friend writes a guess for one envelope, then the envelopes are opened and counted.
5. Reset by collecting every card. Swap roles and repeat with another number. The variable is the secret share. The three envelopes, the two loose cards and the cards stay the same.

Records: the game, the total, and the guess next to the truth. The card does not say how to find the share. The reason names the cause: the loose cards are not in the envelopes, and what is left is three equal piles.

**Design.** The envelope game is an original design for this book. The arithmetic behind it is sourced under Checked science.

**Safety.** Paper edges can cut skin, so a child uses blunt-ended scissors with an adult nearby. Small paper pieces stay away from children under three.

**Estimated budget.** About CZK 0–20 if envelopes and paper are at home. Three envelopes cost a few crowns each. These are planning estimates, with no purchases or price survey.

**Optional route, not written into the card.** Balancing the envelopes against loose cards on the [hanger balance](../hanger-balance/README.md) would show equality physically. It needs a separate trial and a fixed fit, so the card uses counting only.

## 📐 Geometry

The [model](scripts/envelope_unknown.py) reads [centimetres](dimensions.yaml). Running `make model envelope-unknown` measured:

| Check                                     | Result                                                                 |
| ----------------------------------------- | ---------------------------------------------------------------------- |
| Grid of cards on A4                       | 4 × 5 cards of 5 cm use 20 × 25 cm of the 21 × 29.7 cm sheet, 20 cards |
| Card inside an envelope of 11.4 × 16.2 cm | Inner width 10.6 cm leaves 5.6 cm beside a 5 cm card                   |
| Totals with 3 envelopes and 2 loose cards | Shares 2, 3, 4, 5 and 6 give 8, 11, 14, 17 and 20, each total unique   |
| Envelope holding 4 cards                  | 0.072 cm thick, with a stack 0.048 cm thick                            |
| Row of three envelopes                    | 40.6 cm wide with 3.2 cm between envelopes                             |
| Two loose cards in front of the envelopes | 3.1 cm clear of the envelope row                                       |

The checks establish static fit and arithmetic. They do not establish how a child cuts, counts or reasons. A physical trial, a blind reading and a child following the instructions are pending. No family results are recorded.

## 🔬 Checked science

- Taking the same amount from both sides of a balanced sum keeps it balanced, so setting the two loose cards aside from the total leaves the envelope cards in balance.[^1]
- Dividing both sides of a balanced sum by the same non-zero number keeps it balanced, so the cards in the envelopes split into three equal piles.[^2] The same source teaches this with identical envelopes that hide equal numbers of counters.
- Small loose items, such as bits of paper cut from the cards, are kept away from children under three.[^5] The page speaks of small objects in general, not paper.
- The card used to say a receipt gives a roll's price. No source for that example was found, so it was replaced by plain arithmetic with invented prices: 14 − 2 = 12 crowns for three equal rolls, and 12 ÷ 3 = 4 crowns each. It makes no claim about real receipts or prices.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Cipher wheel*. Set the suggested age to 7–12 instead of 8–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Ten cards per copy* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Mystery envelopes* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.0** — Introduce *Mystery envelopes* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 2.1 Solve Equations Using the Subtraction and Addition Properties of Equality, Elementary Algebra 2e, OpenStax. <https://openstax.org/books/elementary-algebra-2e/pages/2-1-solve-equations-using-the-subtraction-and-addition-properties-of-equality>. "When you subtract the same quantity from both sides of an equation, you still have equality." Fetched 2026-12-15.

[^2]: 2.2 Solve Equations Using the Division and Multiplication Properties of Equality, Elementary Algebra 2e, OpenStax. <https://openstax.org/books/elementary-algebra-2e/pages/2-2-solve-equations-using-the-division-and-multiplication-properties-of-equality>. "When you divide both sides of an equation by any non-zero number, you still have equality." Fetched 2026-12-15.

[^5]: Small Parts and Choking Hazard Labeling FAQs, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs>. "prevents deaths and injuries to children under three from choking on, inhaling, or swallowing small objects." Fetched 2026-12-15.
