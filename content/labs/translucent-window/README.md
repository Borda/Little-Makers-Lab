# 🪟 Baking paper window

## 🧪 Family trial

Test indoors at a well-lit table with steady, indirect light. Draw a dark dot around 2 cm across with three separate thin stripes beside it. Keep the same picture and window in use. Slide the supported picture straight away from the back of the baking paper and compare 0, 4 and 12 cm. Sit in one place and use the same broad room light for all three comparisons. Check whether each stripe can still be counted on its own and whether the dot remains distinguishable. Use the book supports for stability. An adult cuts the opening and helps secure anything that tips.

The [University of Waikato’s shadow activity](https://www.sciencelearn.org.nz/resources/2792-investigating-shadows-using-transparent-translucent-and-opaque-materials) describes how translucent materials let some light through and can cast fuzzy shadows. This card varies the picture-to-paper gap and compares two detail sizes on one card. As the gap grows, a point on the drawing can send light to a wider patch on the paper. Fine stripes may merge even while the dot is still distinguishable. [Health Canada's arts and crafts safety guidance](https://www.canada.ca/en/health-canada/services/home-garden-safety/use-arts-crafts-materials-safely.html) identifies cuts from scissors and blades as a craft hazard.

Estimated consumables are CZK 5–20 with reused box card. Borrow both books, a ruler, scissors and a dark marker. The estimate covers the quantities used.

## 📐 Geometry

The [model](scripts/translucent_window.py) read the [centimetre dimensions](dimensions.yaml) and checked a 10 × 6 cm opening with 1 cm of baking paper overlap on each edge. It checked the upright book and table contacts and confirmed that the marks fit within the opening when aligned straight ahead. The evaluated gaps behind the baking paper were 0, 4 and 12 cm. The render shows the 4 cm setup. Stripe visibility at each distance and the ease of keeping the supports stable await a physical trial.

## 🔬 Checked science

- A translucent material lets some light through.[^1]
- A translucent object still makes a shadow, but it can be faint or fuzzy.[^2]
- Light that hits particles can scatter in all directions.[^3] Simplified: the page defines scattering only, so the card’s picture of each paper spot gathering a patch of the picture is a model that this source does not state.
- Cuts from scissors or blades are a craft hazard, so an adult cuts the opening.[^4] (WebFetch only.)
- Frosted glass blurs objects because it scatters transmitted light.[^5] A translucent sheet shows more detail when close to the object.[^6] The hand on the card is an example of this distance effect. Detail also depends on the type of glass and the lighting.

## 📝 Changelog

- Source scattering by frosted glass and qualify the proximity example.
- **v1.1** — Replace inaccessible sources for *Baking paper window* and update the supporting notes.
- **v1.1** — Add checked-science sources and change the stripes prediction and second-layer challenge.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Baking paper window* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Investigating shadows using transparent, translucent and opaque materials, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2792-investigating-shadows-using-transparent-translucent-and-opaque-materials>. "Translucent materials allow some light to pass through." Fetched 2026-12-15.

[^2]: Investigating shadows using transparent, translucent and opaque materials, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2792-investigating-shadows-using-transparent-translucent-and-opaque-materials>. "Transparent and translucent objects still form shadows, but they may be faint, fuzzy or coloured." Fetched 2026-12-15.

[^3]: Light basics, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/171-light-basics>. "scattered (bounces off in all directions)" Fetched 2026-12-15.

[^4]: Use arts and crafts materials safely, Health Canada. <https://www.canada.ca/en/health-canada/services/home-garden-safety/use-arts-crafts-materials-safely.html>. "cuts from scissors or blades" Fetched 2026-12-15.

[^5]: Training Guidelines in Non-Destructive Testing Techniques: Manual for Visual Testing at Level 2, International Atomic Energy Agency, p. 112. <https://www-pub.iaea.org/MTCD/Publications/PDF/TCS_54_web.pdf#page=125>. "Frosted glass allows light to pass through it but an object cannot be seen clearly because the light rays are scattered by it." Fetched 2026-12-16.

[^6]: 200 Science Investigations for Young Students, Martin Wenham, SAGE, §17.2, p. 246. <https://study.sagepub.com/sites/default/files/200_science_investigations.pdf#page=256>. "Pressing a translucent sheet on to an object, as when using tracing-paper, greatly reduces the effect of this scattering" Fetched 2026-12-16.
