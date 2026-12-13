# 🧭 Drawing compass made from string

Make three concentric circles with one length of string, one centre and two pencils. Change the working length at the drawing pencil and measure each diameter through the marked centre. Predict the result before drawing, then compare the 4 and 8 cm settings. With a fixed centre the point travels at a constant radius, and a diameter contains two radii. [Euclid's Elements, Book I, definitions 15–18](https://math.clarku.edu/~djoyce/java/elements/bookI/defI15.html)

## 🧪 Family trial

Use the same thin non-stretch string, upright drawing pencil, sheet, marked centre and gentle pull for every trial. The spare cord after the taped mark hangs free. Reattach the tape at the same height each time. Use the same line through the centre for each diameter. Repeat a trace if the anchor slips or the cord goes slack. A pencil eraser provides a blunt pivot that an adult can hold on the centre dot at a clear indoor table. Keep the cord short and put it away from toddlers after use. [Health Canada guidance on cords and strings](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html)

The 20 minute duration and 7–12 age range are estimates. Using scrap A4 paper, string and tape with borrowed pencils, marker and ruler costs an estimated CZK 0 extra. No purchases or timings are recorded.

## 📐 Geometry

The [Blender assembly](scripts/string_compass.py) uses the [dimensions in centimetres](dimensions.yaml). The model measures the centres of the cord's two end rings and the width and height of each trace mesh. All traces fit on A4. The illustrated view shows the 8 cm setting. The string is angled slightly upward and meets the side of the pencil, so the projected radius includes the distance from the attachment to the graphite point's axis.

| Working cord length (cm) | Projected tip radius (cm) | Trace diameter (cm) |
| ------------------------ | ------------------------- | ------------------- |
| 4.00                     | 4.14                      | 8.27                |
| 6.00                     | 6.14                      | 12.29               |
| 8.00                     | 8.15                      | 16.29               |

The model represents ideal traces and a stationary pivot. The family trial still needs to check whether the eraser stays put, the tape grips through each rotation, and the child can draw with the pencil upright. Physical print and child trials are pending.

## 📝 Changelog

- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Drawing compass made from string* with Czech and English instructions, printable illustrations and a 3D assembly model.
