# 🍬 Sweet colour wheel

Where do red and yellow meet as the sugar coating dissolves? The child changes the order of six sweets in a ring and counts visible boundaries in water. [Dissolving sugar](../dissolving-sugar/README.md) measures the time until a solid disappears.

## 🧪 Family trial

Use one white, flat-bottomed plate on a level indoor table. For each [ring](drawings/rings.svg), space three red and three yellow sweets of one kind evenly around a 6 cm circle. Measure between the centres of opposite sweets. Record a prediction before each pour. Have an adult help pour room-temperature water slowly into the middle until the sweets are half covered. Start timing as the pour ends. Leave the plate still.

After two minutes, look once around the six gaps, including the last one back to the start. Count each gap once if bands of red and yellow touch there. Record zero if none meet. Note any blurred edges. Discard used sweets, wash and dry the plate and start the next pattern with fresh sweets and water. For the last challenge, leave ring C undisturbed for one more minute and count again.

The suggested 20 minutes for ages 7–12 and the two-minute observation point need a family trial. Check whether each colour is easy to see, whether the pour moves the sweets and whether the bands reach their neighbours in time. Keep all test materials out of mouths and stop to wipe spills. Follow the [family water guidance](../../guide/langs/en.md).

Allow roughly CZK 60 for three small packets if needed, based on the [Tesco Czech listing for 38 g sweets](https://nakup.itesco.cz/shop/cs-CZ/browse/trvanlive/sladkosti-a-cukrovinky/bonbony-a-lizatka/bonbony) at CZK 19.90 each. Colour counts vary. Check for nine of each colour before starting. Use household tools. No purchase or physical trial has been recorded.

## 📐 Model

All three trials share the same six positions. Only their colours change. The [Blender model](scripts/candy_colours.py) shows C before spreading. With the [illustrative dimensions](dimensions.yaml), the mesh check measured 6 cm across opposite centres, 3 cm between adjacent centres and 1.7 cm of clear space between 1.3 cm sweets. Each rests on the flat base with 0.3 cm of water halfway up its 0.6 cm height. This static check covers placement and fill level only. Dissolving, flow and visibility remain untested.

## 📚 Sources

- The [Canada Agriculture and Food Museum](https://ingeniumcanada.org/sites/default/files/2020-10/CAFM-crazy-rainbow-experiment.pdf) uses a ring of sweets and a gentle central pour. This version compares three colour orders at the same spacing and room temperature.
- The [Royal Society of Chemistry](https://edu.rsc.org/download?ac=537210) describes how dissolved sugar and colouring spread along the bottom. Its guidance informs the white plate, no tasting and disposal of used sweets.

## 📝 Changelog

- **v1.0** — Introduce *Sweet colour wheel* with Czech and English instructions, printable illustrations and a 3D assembly model.
