# 🧭 Drawing compass made from string

Make three concentric circles with one string on a peg board: two taped layers of corrugated card with a short skewer peg through their middle. Change the working length at the drawing pencil and measure each diameter through the hole the peg leaves. Predict the result before drawing, then compare the 4 and 8 cm settings. With a fixed centre the point travels at a constant radius, and a diameter contains two radii. [Circles, Fullerton College](https://math.libretexts.org/Courses/Fullerton_College/Math_100%3A_Liberal_Arts_Math_%28Claassen_and_Ikeda%29/02%3A_Geometry/2.07%3A_Circles)

## 🧪 Family trial

Use the same thin non-stretch string, peg, upright drawing pencil, sheet and gentle pull for every trial. The marks are measured from the peg with the loop already on it, so the size of the loop does not change the working length. The spare string after the taped mark hangs free. Reattach the tape at the same height each time. Use masking tape, which peels off the pencil and the string again, and round each diameter to whole centimetres. The creases of the sheet help to keep the ruler on the middle. The loop has to turn freely. A stuck loop winds the string round the peg, shortens the radius and leaves the line open. Repeat a trace if that happens or the string goes slack. The sheet may turn a little with the pencil. It turns about the peg, so the circle stays the same. Keep the string short and put it and the awl away from toddlers after use. [Health Canada guidance on cords and strings](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html)

The board is worth keeping. For a new drawing fold a fresh sheet the same way, poke a pencil through the crossing and put it over the peg. The bare version without a board stays as the simpler start: an adult presses the loop onto the paper with a pencil eraser and lets it turn with the string.

The 25–45 minute duration and 7–12 age range are estimates. An adult cuts the card, pierces the middle and trims the skewer, about 5 to 7 minutes. The child traces, tapes, makes the loop, marks, draws and measures, and no longer needs a second person at the centre. Using a parcel box, scrap A4 paper, string, tape and one skewer with borrowed tools costs an estimated CZK 0–10 extra. No purchases or timings are recorded.

## 📐 Geometry

The [Blender assembly](scripts/string_compass.py) uses the [dimensions in centimetres](dimensions.yaml). The model checks that the loop has 0.15 cm of play on the peg, that its tape ends before the first mark and that 15 cm of string is enough. It measures the centres of the cord's two ends and the width and height of each trace mesh. All traces fit on A4 and the sheet fits on the board. The opening shows only the 8 cm circle, so the answer stays hidden, with the pencil at rest on the sheet. The string is angled slightly upward and meets the side of the pencil, so the projected radius includes the distance from the attachment to the graphite point's axis.

| Working cord length (cm) | Projected tip radius (cm) | Trace diameter (cm) |
| ------------------------ | ------------------------- | ------------------- |
| 4.00                     | 4.14                      | 8.27                |
| 6.00                     | 6.14                      | 12.29               |
| 8.00                     | 8.15                      | 16.29               |

The model represents ideal traces and an upright peg. The family trial still needs to check whether the peg stays tight in the card, the loop turns freely, the tape grips through each rotation, and the child can draw with the pencil upright. Physical print and child trials are pending.

## 🔬 Checked science

- A circle is the set of points that lie at the same distance from one point, its centre, so a taut string with a fixed end draws one.[^1] The definition describes a flat circle. In our model the string meets the pencil above the tip, so the drawn radius is slightly longer than the marked string length (table above). Rounded to whole centimetres, the three diameters are 8, 12 and 16. The tip of a clock hand is our own everyday case of the same definition.
- A diameter is twice a radius.[^2]
- Cords can strangle young children, so the cord is kept short and put away from toddlers.[^3] The source stresses children under three.

## 📝 Changelog

- **v4.0** — Give the compass a taped board of two card layers with a skewer peg, so that one child can draw every circle. Put a taped loop on the string and mark the lengths from the peg. Replace all three building steps, both troubleshooting remedies and the simpler start. Set the time to 25–45 minutes.
- **v3.0** — Add a simpler start and a link to *Arm reach map*. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *String drawing compass* and revise the trial instructions.
- **v1.2** — Source the fixed radius and diameter relationship from Fullerton College.
- **v1.2** — Rename to String drawing compass, add checked-science sources, and shorten the reason text.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Drawing compass made from string* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: §2.7 Circles, Fullerton College, Mathematics LibreTexts. <https://math.libretexts.org/Courses/Fullerton_College/Math_100%3A_Liberal_Arts_Math_%28Claassen_and_Ikeda%29/02%3A_Geometry/2.07%3A_Circles>. "the same distance away from a fixed, middle point." Fetched 2026-12-20.

[^2]: §2.7 Circles, Fullerton College, Mathematics LibreTexts. <https://math.libretexts.org/Courses/Fullerton_College/Math_100%3A_Liberal_Arts_Math_%28Claassen_and_Ikeda%29/02%3A_Geometry/2.07%3A_Circles>. "The diameter of any circle is two times the length of that circle’s radius." Fetched 2026-12-20.

[^3]: Strings and Straps on Toys Can Strangle Young Children, US Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "CPSC also knows of strangulation deaths that resulted from necklaces, cords, or ribbons being wrapped around a child's neck." Fetched 2026-12-15.
