# 🧭 Drawing compass made from string

Make three concentric circles with one length of string, one centre and two pencils. Change the working length at the drawing pencil and measure each diameter through the marked centre. Predict the result before drawing, then compare the 4 and 8 cm settings. With a fixed centre the point travels at a constant radius, and a diameter contains two radii. [Circles, Fullerton College](https://math.libretexts.org/Courses/Fullerton_College/Math_100%3A_Liberal_Arts_Math_%28Claassen_and_Ikeda%29/02%3A_Geometry/2.07%3A_Circles)

## 🧪 Family trial

Use the same thin non-stretch string, upright drawing pencil, sheet, marked centre and gentle pull for every trial. The spare cord after the taped mark hangs free. Reattach the tape at the same height each time. Use masking tape, which peels off the pencil and the string again, and round each diameter to whole centimetres. Use the same line through the centre for each diameter. The adult turns the pivot pencil with the cord. A still eraser would let the cord wrap around it, shorten the radius and leave the line open. Repeat a trace if the anchor slips or the cord goes slack. A pencil eraser provides a blunt pivot that an adult can hold on the centre dot at a clear indoor table. Keep the cord short and put it away from toddlers after use. [Health Canada guidance on cords and strings](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html)

The 20 minute duration and 7–12 age range are estimates. An adult holds the centre, because the child needs a hand free to guide the pencil all the way round. The child marks, tapes, draws, moves the tape and measures. Using scrap A4 paper, string and tape with borrowed pencils, marker and ruler costs an estimated CZK 0 extra. No purchases or timings are recorded.

## 📐 Geometry

The [Blender assembly](scripts/string_compass.py) uses the [dimensions in centimetres](dimensions.yaml). The model measures the centres of the cord's two end rings and the width and height of each trace mesh. All traces fit on A4. The opening shows only the 8 cm circle, so the answer stays hidden, with both pencils at rest on the sheet. The string is angled slightly upward and meets the side of the pencil, so the projected radius includes the distance from the attachment to the graphite point's axis.

| Working cord length (cm) | Projected tip radius (cm) | Trace diameter (cm) |
| ------------------------ | ------------------------- | ------------------- |
| 4.00                     | 4.14                      | 8.27                |
| 6.00                     | 6.14                      | 12.29               |
| 8.00                     | 8.15                      | 16.29               |

The model represents ideal traces and a stationary pivot. The family trial still needs to check whether the eraser stays put, the tape grips through each rotation, and the child can draw with the pencil upright. Physical print and child trials are pending.

## 🔬 Checked science

- A circle is the set of points that lie at the same distance from one point, its centre, so a taut string with a fixed end draws one.[^1] The definition describes a flat circle. In our model the string meets the pencil above the tip, so the drawn radius is slightly longer than the marked string length (table above). Rounded to whole centimetres, the three diameters are 8, 12 and 16. The tip of a clock hand is our own everyday case of the same definition.
- A diameter is twice a radius.[^2]
- Cords can strangle young children, so the cord is kept short and put away from toddlers.[^3] The source stresses children under three.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Arm reach map*. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *String drawing compass* and revise the trial instructions.
- **v1.2** — Source the fixed radius and diameter relationship from Fullerton College.
- **v1.2** — Rename to String drawing compass, add checked-science sources, and shorten the reason text.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Drawing compass made from string* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: §2.7 Circles, Fullerton College, Mathematics LibreTexts. <https://math.libretexts.org/Courses/Fullerton_College/Math_100%3A_Liberal_Arts_Math_%28Claassen_and_Ikeda%29/02%3A_Geometry/2.07%3A_Circles>. "the same distance away from a fixed, middle point." Fetched 2026-12-20.

[^2]: §2.7 Circles, Fullerton College, Mathematics LibreTexts. <https://math.libretexts.org/Courses/Fullerton_College/Math_100%3A_Liberal_Arts_Math_%28Claassen_and_Ikeda%29/02%3A_Geometry/2.07%3A_Circles>. "The diameter of any circle is two times the length of that circle’s radius." Fetched 2026-12-20.

[^3]: Strings and Straps on Toys Can Strangle Young Children, US Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "CPSC also knows of strangulation deaths that resulted from necklaces, cords, or ribbons being wrapped around a child's neck." Fetched 2026-12-15.
