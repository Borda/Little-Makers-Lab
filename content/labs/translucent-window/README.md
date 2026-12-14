# 🪟 Baking paper window

## 🧪 Family trial

Test indoors at a well-lit table with steady, indirect light. Draw a dark dot around 2 cm across with three separate thin stripes beside it. Keep the same picture and window in use. Slide the supported picture straight away from the back of the baking paper and compare 0, 4 and 12 cm. Sit in one place and use the same broad room light for all three comparisons. Check whether each stripe can still be counted on its own and whether the dot remains distinguishable. Use the book supports for stability. An adult cuts the opening and helps secure anything that tips.

The [Science Buddies light transmission lesson](https://www.sciencebuddies.org/teacher-resources/lesson-plans/light-transparent-translucent-opaque) demonstrates how transmission through a translucent material scatters light and blurs an image. This card varies the picture-to-paper gap and compares two detail sizes on one card. As the gap grows, a point on the drawing can send light to a wider patch on the paper. Fine stripes may merge even while the dot is still distinguishable. [Health Canada's arts and crafts safety guidance](https://www.canada.ca/en/health-canada/services/home-garden-safety/use-arts-crafts-materials-safely.html) identifies cuts from scissors and blades as a craft hazard.

Estimated consumables are CZK 5–20 with reused box card. Borrow both books, a ruler, scissors and a dark marker. The estimate covers the quantities used.

## 📐 Geometry

The [model](scripts/translucent_window.py) read the [centimetre dimensions](dimensions.yaml) and checked a 10 × 6 cm opening with 1 cm of baking paper overlap on each edge. It checked the upright book and table contacts and confirmed that the marks fit within the opening when aligned straight ahead. The evaluated gaps behind the baking paper were 0, 4 and 12 cm. The render shows the 4 cm setup. Stripe visibility at each distance and the ease of keeping the supports stable await a physical trial.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Baking paper window* with Czech and English instructions, printable illustrations and a 3D assembly model.
