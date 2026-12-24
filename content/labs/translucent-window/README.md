# 🪟 Baking paper window

## 🧪 Family trial

Test indoors at a well-lit table with steady, indirect light. Draw a dark dot 2 cm across with three thin stripes 1 cm apart beside it. Lay a ruler beside the picture with zero at the back of the frame. Keep the same picture and window in use. Slide the supported picture straight away from the back of the baking paper and compare 0, 4 and 12 cm. Sit in one place and use the same broad room light for all three comparisons. Check whether each stripe can still be counted on its own and whether the dot remains distinguishable. Use the book supports for stability. The child marks, tapes, draws and slides. An adult cuts the opening. Stop and tape again if the frame or picture tips. Choose daylight without direct sun.

The full activity suits ages 7–12. A younger child can press a hand on the back of the window and slowly move it away. The second sheet of baking paper is for the oldest challenge, which adds a layer or thickens the stripes.

The [University of Waikato’s shadow activity](https://www.sciencelearn.org.nz/resources/2792-investigating-shadows-using-transparent-translucent-and-opaque-materials) describes how translucent materials let some light through and can cast fuzzy shadows. This card varies the picture-to-paper gap and compares two detail sizes on one card. As the gap grows, a point on the drawing can send light to a wider patch on the paper. Fine stripes may merge even while the dot is still distinguishable.

Estimated consumables are CZK 5–20 with reused box card. Borrow both books, a ruler, scissors and a dark marker. The estimate covers the quantities used.

## 📐 Geometry

The [model](scripts/translucent_window.py) read the [centimetre dimensions](dimensions.yaml) and checked a 10 × 6 cm opening with 1 cm of baking paper overlap on each edge. It places the marks 6 cm above the table, with a dot 2 cm wide and stripes 1 cm apart. It checked the upright book and table contacts and confirmed that the marks fit within the opening when aligned straight ahead. The ruler starts at the frame, stays 0.8 cm clear of the picture and reaches past the last gap. The evaluated gaps behind the baking paper were 0, 4 and 12 cm. The render shows the 4 cm setup. The yellow cones beside the explanation are a scheme of one paper spot gathering light from a growing patch. Their angle is not measured. Stripe visibility at each distance and the ease of keeping the supports stable await a physical trial.

## 🔬 Checked science

- A translucent material lets some light through.[^1]
- A translucent object still makes a shadow, but it can be faint or fuzzy.[^2]
- Light that hits particles can scatter in all directions.[^3] Simplified: the page defines scattering only, so the card’s picture of each paper spot gathering a patch of the picture is a model that this source does not state.
- Frosted glass blurs objects because it scatters transmitted light.[^5] A translucent sheet shows more detail when close to the object.[^6] The hand on the card is an example of this distance effect. Detail also depends on the type of glass and the lighting.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Light inside a ruler*. Set the suggested age to 7–12 instead of 4–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Baking paper window* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- Source scattering by frosted glass and qualify the proximity example.
- **v1.1** — Replace inaccessible sources for *Baking paper window* and update the supporting notes.
- **v1.1** — Add checked-science sources and change the stripes prediction and second-layer challenge.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Baking paper window* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Investigating shadows using transparent, translucent and opaque materials, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2792-investigating-shadows-using-transparent-translucent-and-opaque-materials>. "Translucent materials allow some light to pass through." Fetched 2026-12-15.

[^2]: Investigating shadows using transparent, translucent and opaque materials, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2792-investigating-shadows-using-transparent-translucent-and-opaque-materials>. "Transparent and translucent objects still form shadows, but they may be faint, fuzzy or coloured." Fetched 2026-12-15.

[^3]: Light basics, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/171-light-basics>. "scattered (bounces off in all directions)" Fetched 2026-12-15.

[^5]: Training Guidelines in Non-Destructive Testing Techniques: Manual for Visual Testing at Level 2, International Atomic Energy Agency, p. 112. <https://www-pub.iaea.org/MTCD/Publications/PDF/TCS_54_web.pdf#page=125>. "Frosted glass allows light to pass through it but an object cannot be seen clearly because the light rays are scattered by it." Fetched 2026-12-16.

[^6]: 200 Science Investigations for Young Students, Martin Wenham, SAGE, §17.2, p. 246. <https://study.sagepub.com/sites/default/files/200_science_investigations.pdf#page=256>. "Pressing a translucent sheet on to an object, as when using tracing-paper, greatly reduces the effect of this scattering" Fetched 2026-12-16.
