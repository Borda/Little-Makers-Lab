# 👕 Paper doll outfits

How many different outfits can one paper doll wear? This card with a construction page for ages 4–12 takes an estimated 30 minutes. The child draws and cuts a set of clothing cards, predicts the total and checks for missing or repeated pairs in a grid.

## 🧪 Family trial

1. Lay an A4 sheet with a blank side sideways. Starting in the top left corner, rule three columns 6 cm wide and three rows 5 cm tall. An adult does this for the youngest. Older children can rule the grid alone.
2. The first column is the doll, with the head, body and legs one below another. Three boxes hold the shirts and two the trousers. The ninth box stays blank for the last challenge. The [construction pictures](drawings/build-1.svg) show the sizes.
3. The child cuts only straight lines. The empty edges go first, then the whole doll column, then the six cards. The offcut serves for the guess, one dot for each outfit.
4. Keep the circle shirt on the doll while swapping plain and striped trousers. Mark the matching cell for each change. Repeat with the triangle and square shirts. An empty cell identifies an untried outfit. A second visit to the same cell adds nothing.
5. Ask the child to show how the grid supports the count. Each of three shirts goes with two pairs of trousers, giving six different outfits. The blank card can become a fourth shirt, which adds two outfits, or a third pair of trousers, which adds three. Record whether the child spots an empty cell and which steps need help.

The clothes are rectangular cards as wide as the doll. Cards line up by their edges, so a young child needs no curved or inward cuts and no waist measurement.

## 📐 Geometry

The [model](scripts/paper_wardrobe.py) checked all six pairings on the 6 × 15 cm strip using the [dimensions](dimensions.yaml). Every card is 6 cm wide and 5 cm tall, and its sides match the strip. The shirt and trouser cards meet with a measured gap of 0 cm. The trouser card ends at the lower edge of the strip, leaving 5 cm above the shirt for the face. The whole 18 × 15 cm grid fits on a sheet of 29.7 × 21 cm.

Only geometry is verified. The illustration shows the circle shirt and plain trousers. Cutting accuracy, timing and a child-led trial remain to be checked.

## ✂️ Supplies and safety

Use a table indoors. Sit beside the child and supervise cutting with round-tipped scissors. If the paper slips, have the child set down the scissors. An adult can finish cutting while the child chooses the next outfit. With scrap paper and borrowed scissors, ruler and pencils, the estimated extra cost is CZK 0. No purchase is assumed.

## 📚 Sources

- [NRICH, The School Trip](https://nrich.maths.org/problems/school-trip) uses clothing choices to practise systematic counting. This version follows the book outline’s three shirts and two pairs of trousers. Shapes and stripes identify pairs without relying on colour.
- Use rounded tips, a stable seat and supervision. Handing the cutting to the adult if paper slips is a precaution for this activity.

## 🔬 Checked science

- Three shirts with two pairs of trousers make 3 × 2 = 6 outfits, because the number of combinations is the product of the numbers of choices.[^1]
- A fourth shirt makes 4 × 2 = 8 outfits, two more than before, by the same rule.[^2] The 8 is our own arithmetic from the rule. A third pair of trousers with three shirts makes 3 × 3 = 9 outfits, three more, by the same arithmetic.

## 📝 Changelog

- **v3.1** — Redraw the walkthrough and building picture 3.
- **v3.0** — Add a simpler start and a link to *Missing bead puzzle*. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Paper doll outfits* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Add an adult cutting step and checked-science sources, and rewrite the outfit reason.
- **v1.0** — Introduce *Paper doll outfits* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 11.5 Counting Principles, Precalculus, OpenStax. <https://openstax.org/books/precalculus/pages/11-5-counting-principles>. "We can also find the total number of possible dinners by multiplying." Fetched 2026-12-15.

[^2]: 11.5 Counting Principles, Precalculus, OpenStax. <https://openstax.org/books/precalculus/pages/11-5-counting-principles>. "there are a total of 12 possible choices of one each." Fetched 2026-12-15.
