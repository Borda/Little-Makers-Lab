# 🖼️ Picture code by rows

Which of three equally sized pictures takes the fewest numbers to send? The [punched card](../punched-card/README.md) shows which individual positions let light through. Here, a number encodes a whole stretch of adjacent squares of the same colour. A friend rebuilds the picture from the numbers alone. Allow 30 minutes for ages 7–12. The timing and age range are estimates.

## 🧪 Family trial

1. Cut the picture card, the blank card and the yellow key out of the [template](drawings/craft.svg). Guess the order of pictures A, B and C from the fewest numbers to the most.
2. Write one line of numbers for each row. Count from the left, white first, then black, then white again. Write 0 first when the row starts with black. Each line must add up to six.
3. Hide the picture card. Give a friend the numbers, the key and the blank card. The friend colours each row from the left and starts the next row with white after six squares. A child playing alone colours the blank card from the numbers.
4. Compare the cards and count the numbers for each picture. The expected totals are 8, 10 and 19, zeroes included. The checkerboard needs more numbers than its 18 squares. The card asks for the totals and never prints them.

The example rows in the drawings differ from every row on the picture card. A child who starts with row one of picture B meets no zero. Every size for drawing the cards without a printer stands beside the template.

## 📐 Geometry

The [model](scripts/encoded_picture.py) uses [centimetres](dimensions.yaml). It shows the four paper parts before the first number is written. The two 8.3 × 14 cm cards, the key and the code paper keep a measured 0.500 cm minimum gap. Every filled square clears the grid ink by a measured 0.050 cm. The same rule restored all 18 squares of each picture. Family decoding and print checks remain pending.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with a printed page or squared paper, scissors and a black marker.

[CS Unplugged’s picture-compression activity](https://www.csunplugged.org/en/topics/image-representation/squeezing-pictures-into-less-space/) inspired the alternating white and black counts. The three 6 × 3 patterns, the cards and the comparison of their codes are original.

## 🔬 Checked science

- One number can stand for a whole stretch of squares because pictures tend to have runs of one colour.[^1]
- Every change of colour starts a new stretch and adds a number. This follows from the rule on the card, and the model counts it for all three pictures.
- An alternating picture is the one to try when looking for a long code.[^2]
- Starting every row with white, even at 0, still lets a row begin with a black square.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *A picture without stretching*. Set the suggested age to 7–12 instead of 8–12. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Picture code by rows* and revise the trial instructions.
- **v1.1** — Add checked-science sources and a solo-play option for the friend challenge.
- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Picture code by rows* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Squeezing pictures into less space, CS Unplugged (University of Canterbury). <https://www.csunplugged.org/en/topics/image-representation/squeezing-pictures-into-less-space/>. "run-length encoding works because images tend to have a pattern of clusters (runs) of black or white pixels." Fetched 2026-12-15.

[^2]: Squeezing pictures into less space, CS Unplugged (University of Canterbury). <https://www.csunplugged.org/en/topics/image-representation/squeezing-pictures-into-less-space/>. "You could guide them towards images that have alternating black and white pixels." Fetched 2026-12-15.

[^3]: Squeezing pictures into less space, CS Unplugged (University of Canterbury). <https://www.csunplugged.org/en/topics/image-representation/squeezing-pictures-into-less-space/>. "the assumption that each code line begins with white pixels does not prevent the first pixel from being black." Fetched 2026-12-15.
