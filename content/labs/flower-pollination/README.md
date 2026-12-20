# 🌼 Flower pollen transfer

Count how many fresh flower centres a brush marks after a single touch to a yellow paint source. Windborne Seeds follows dispersal after seeds have formed. Here the child models the transfer of pollen between flowers.

## 🧪 Family trial

Use an indoor table and three reused white strips. Draw four same-sized flowers per strip. Before touching the paint, predict how many of the last three flowers will get a visible mark. The adult helps put one similar small drop of washable children's paint in the first centre on each strip. At each visit, touch the centre once with the tip, using the same brush, pressure and timing throughout. Keep the order and do not reload on the receiving flowers. Wipe the brush clean between strips and restart a run if the paint spills over a centre. Count only marks on the last three flowers.

Allow 20 minutes for ages 6–12. Estimate CZK 5–15 of paint and paper with a reused cloth and borrowed coloured pencil and brush. No purchase, physical test, printed proof or child trial is recorded. In a family trial, check that the yellow marks can be seen under the available light.

## 🌱 Evidence

The [U.S. Forest Service's pollination guide](https://www.fs.usda.gov/wildflowers/pollinators/documents/simpletruthbrochure.pdf#page=2) describes pollen travelling from an anther to a stigma. The brush represents the carrier and the white centres on the receiving flowers represent the landing surface of the stigma. Paint traces let a child count visits with transfer. The model ends before fertilisation. Paint quantity and stickiness differ from the properties of pollen grains. An adult supervises and provides only small quantities of children's paint.

## 📐 Geometry

The illustrative paper strip measures 26 × 10.6 cm. All four drawn flower centres have the same size, with 6 cm between positions. The Blender model [reads the dimensions](dimensions.yaml). Running `make model flower-pollination` measured a 4.40 cm span and 1.52 cm centre for each flower, with 1.60 cm gaps. The 0.56 cm brush tip fits over the 1.00 cm paint source.

## 🥚 Egg-carton flowers

The optional craft page turns the drawn flowers into standing ones. The paper-strip route stays unchanged. Challenge 3 asks for a prediction about the egg-carton flowers. The card lists a cotton bud as an alternative to the brush and keeps cutting, piercing and small-parts precautions in the adult box.

- Pictures 1–2 and the cutout sheet. An adult cuts four cups from a clean egg carton, snips six 1 cm slits into each rim and cuts out the 12 paper discs.
- Pictures 3–4. Use four 21 cm straws and eight 6 cm strips of tape. Cross two strips of tape under each cup and press the ends down the straw. Turn an empty cardboard shoe box open side down on the table. An adult makes four snug 6 mm holes 6 cm apart with a pencil. Push each straw through until it rests on the table.
- Pictures 5–6. Put a fresh 2 cm disc in each cup for each of three trials. An adult adds one small drop of yellow paint to the first disc. Dip a clean cotton bud end once and tap each of the other three discs lightly once in order with the same tip. Count only the marked receiving discs in the card table.

`make model flower-pollination` checks the narrowest and widest assumed cup and hides these parts from the opening render.

| Check                                    | Cup 4.4 cm across | Cup 5.0 cm across |
| ---------------------------------------- | ----------------- | ----------------- |
| Measured cup span (cm)                   | 4.40              | 5.00              |
| Gap between neighbouring cups (cm)       | 1.60              | 1.00              |
| Bare cup bottom round the 2 cm disc (cm) | 0.30              | 0.30              |
| Box top beyond the outer cups (cm)       | 3.80              | 3.50              |
| Stem above the 10 cm box (cm)            | 11.0              | 11.0              |
| Petal tips above the table (cm)          | 24.00             | 24.00             |
| Fingers above the petals, 3 cm grip (cm) | 1.77              | 1.77              |
| Cotton-bud tip on the 1.00 cm drop (cm)  | 0.55              | 0.55              |

- Each 6 cm tape strip leaves a 1.55 cm leg down each side of the straw.
- The cup sizes (rim 4.4–5.0 cm, inner bottom 2.6 cm, depth 3 cm), the 21 × 0.6 cm straw, the 30 × 18 × 10 cm shoe box and the 7.5 cm cotton bud are design assumptions, not measured local supplies.
- No physical trial is recorded. Whether the paint shows on the discs, how many flowers one dip marks and whether a cotton bud marks more or fewer flowers than the brush remain open for the family trial.
- Estimated cost stays at CZK 5–15 with a reused carton, shoe box and straws and a few cotton buds from the household.

## 🔬 Checked science

- Pollination means moving pollen from the male anther of a flower to the female stigma.[^1]
- Animals such as bees move pollen between flowers, as the brush does in the model.[^2] The card's "bee carries pollen" fits the source, which lists bees among many pollinators and does not say that each next flower gets less pollen.
- A flower that gets pollen on its stigma can go on to make seeds and fruit.[^3] The source says this is only one possible outcome: a flower can also be only partly fertilised or fail to be pollinated.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Flower pollen transfer* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Egg-carton flowers*, with numbered pictures, adult marks and a print-size check, and update the supply list, update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Clarify the pollen transfer reason, add a new-strip step and cite checked-science sources.
- **v1.0** — Introduce *Flower pollen transfer* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: What is Pollination?, USDA Forest Service. <https://www.fs.usda.gov/wildflowers/pollinators/What_is_Pollination/>. "Pollination is the act of transferring pollen grains from the male anther of a flower to the female stigma." Fetched 2026-12-15.

[^2]: The Simple Truth: We Can't Live Without Them, USDA Forest Service. <https://www.fs.usda.gov/wildflowers/pollinators/documents/simpletruthbrochure.pdf>. "Animals that assist plants in their reproduction as pollinators include species of bats, butterflies, moths, flies, birds, beetles, ants, and bees." Fetched 2026-12-15.

[^3]: What is Pollination?, USDA Forest Service. <https://www.fs.usda.gov/wildflowers/pollinators/What_is_Pollination/>. "Successful fertilization of the flower and the growth of seeds and fruit" Fetched 2026-12-15.
