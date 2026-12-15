# 🌼 Flower pollen transfer

Count how many fresh flower centres a brush marks after a single touch to a yellow paint source. Windborne Seeds follows dispersal after seeds have formed. Here the child models the transfer of pollen between flowers.

## 🧪 Family trial

Use an indoor table and three reused white strips. Draw four same-sized flowers per strip. Before touching the paint, predict how many of the last three flowers will get a visible mark. The adult helps put one similar small drop of washable children's paint in the first centre on each strip. At each visit, touch the centre once with the tip, using the same brush, pressure and timing throughout. Keep the order and do not reload on the receiving flowers. Wipe the brush clean between strips and restart a run if the paint spills over a centre. Count only marks on the last three flowers.

Allow 20 minutes for ages 6–12. Estimate CZK 5–15 of paint and paper with a reused cloth and borrowed coloured pencil and brush. No purchase, physical test, printed proof or child trial is recorded. In a family trial, check that the yellow marks can be seen under the available light.

## 🌱 Evidence

The [U.S. Forest Service's pollination guide](https://www.fs.usda.gov/wildflowers/pollinators/documents/simpletruthbrochure.pdf#page=2) describes pollen travelling from an anther to a stigma. The brush represents the carrier and the white centres on the receiving flowers represent the landing surface of the stigma. Paint traces let a child count visits with transfer. The model ends before fertilisation. Paint quantity and stickiness differ from the properties of pollen grains. Adult supervision and use of small quantities of children's paint follow the [CPSC Art and Craft Safety Guide](https://www.cpsc.gov/s3fs-public/5015.pdf#page=5).

## 📐 Geometry

The illustrative paper strip measures 26 × 10.6 cm. All four drawn flower centres have the same size, with 6 cm between positions. The Blender model [reads the dimensions](dimensions.yaml). Running `make model flower-pollination` measured a 4.40 cm span and 1.52 cm centre for each flower, with 1.60 cm gaps. The 0.56 cm brush tip fits over the 1.00 cm paint source.

## 🔬 Checked science

- Pollination means moving pollen from the male anther of a flower to the female stigma.[^1]
- Animals such as bees move pollen between flowers, as the brush does in the model.[^2] The card's "bee carries pollen" fits the source, which lists bees among many pollinators and does not say that each next flower gets less pollen.
- A flower that gets pollen on its stigma can go on to make seeds and fruit.[^3] The source says this is only one possible outcome: a flower can also be only partly fertilised or fail to be pollinated.

## 📝 Changelog

- **v1.1** — Clarify the pollen transfer reason, add a new-strip step and cite checked-science sources.
- **v1.0** — Introduce *Flower pollen transfer* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: What is Pollination?, USDA Forest Service. <https://www.fs.usda.gov/wildflowers/pollinators/What_is_Pollination/>. "Pollination is the act of transferring pollen grains from the male anther of a flower to the female stigma." Fetched 2026-12-15.

[^2]: The Simple Truth: We Can't Live Without Them, USDA Forest Service. <https://www.fs.usda.gov/wildflowers/pollinators/documents/simpletruthbrochure.pdf>. "Animals that assist plants in their reproduction as pollinators include species of bats, butterflies, moths, flies, birds, beetles, ants, and bees." Fetched 2026-12-15.

[^3]: What is Pollination?, USDA Forest Service. <https://www.fs.usda.gov/wildflowers/pollinators/What_is_Pollination/>. "Successful fertilization of the flower and the growth of seeds and fruit" Fetched 2026-12-15.
