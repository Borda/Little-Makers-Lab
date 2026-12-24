# 🍬 Sweet colour wheel

How many times does red touch yellow as the sugar coating dissolves? The child changes the order of six sweets in a ring and counts the visible borders in water. [Dissolving sugar](../dissolving-sugar/README.md) measures the time until a solid disappears. The trail goes on to [coloured sugar layers](../sugar-layers/README.md).

## 🧪 Family trial

Use one white plate with a flat base at least 9 cm wide on a level indoor table. For each [ring](drawings/rings.svg), space three red and three yellow sweets of one kind evenly around a 6 cm circle. Lay the ruler across the rim and look straight down. Sweets at marks 4 and 10 are 6 cm apart, so a 15 cm ruler still rests on both sides. Neighbouring centres are then 3 cm apart. Record a prediction before each pour. The child pours room-temperature water slowly into the middle with an adult beside them, until only the tops of the sweets show. Start timing as the pour ends. Leave the plate still.

After two minutes, look once around the six gaps, including the last one back to the start. Count each gap once if bands of red and yellow touch there. A white strip between the colours or two bands of the same colour do not count. Record zero if none meet. If the colours have not met, count at four minutes and use four minutes for every ring. Discard used sweets, wash and dry the plate and start the next pattern with fresh sweets and water.

The three rings use nine sweets of each colour. The other three of each make a repeat after a failed pour or the child's own ring. If every pair of different neighbours meets, rings A, B and C give 2, 4 and 6 places. The count is always even, because a walk round the ring ends at the colour where it began. The oldest challenge lets the child find this by drawing.

The suggested 20 minutes for ages 7–12 and the two-minute observation point need a family trial. The source says that sweets with chocolate centres are slower. Check whether each colour is easy to see, whether the pour moves the sweets and whether the bands reach their neighbours in time. Keep all test materials out of mouths, watch small children near the sweets and stop to wipe spills. Follow the [family water guidance](../../guide/langs/en.md).

Allow roughly CZK 100 for the sweets as a planning estimate. Check the local price and pack size before buying. Colour counts vary, so check for twelve of each colour or use two other colours that are easy to tell apart. Use household tools. No purchase or physical trial has been recorded.

## 📐 Model

All three trials share the same six positions. Only their colours change. The [Blender model](scripts/candy_colours.py) shows C before spreading. With the [illustrative dimensions](dimensions.yaml), the mesh check measured 6 cm across opposite centres, 3 cm between adjacent centres and 1.7 cm of clear space between 1.3 cm sweets. Each rests on the flat base in 0.5 cm of water, so the top 0.1 cm of its 0.6 cm height stays dry. This static check covers placement and fill level only. Dissolving, flow and visibility remain untested.

## 📚 Sources

- The [Royal Society of Chemistry](https://edu.rsc.org/download?ac=537210) places sweets around the edge of a dish and pours water slowly into the centre. This version compares three colour orders at the same spacing and room temperature. It also describes how dissolved sugar and colouring spread along the bottom. Its guidance informs the white plate, the fill level, no tasting and disposal of used sweets.

## 🔬 Checked science

- Dissolved sugar and colouring sink and spread along the base of the plate as clearly defined bands of colour that tend not to blend.[^1]
- Dissolved sugar makes the solution denser, so it sinks and spreads along the base.[^2]
- Without stirring, small molecules such as sugar and colouring mix very slowly, so the colours stay in bands.[^3] The source gives a rate for a liquid in general, not for this plate.
- Pouring water slowly into the centre until the sweets are almost covered keeps the bands in place.[^4]
- The kind of sweet changes the speed, so all sweets in a test should be of one kind.[^5] The card also needs the sweets to have a sugar coating.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Coloured sugar layers*. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v2.0** — Add family play and discovery tasks to *Sweet colour wheel* and revise the trial instructions.

- Drop shop and craft supervision links and keep the practical notes.

- **v1.1** — Cite a 38 g pack of Lentilky and distinguish the budget estimate from the retail price.

- **v1.1** — Add a checked-science section and reword the setup and reason to describe slow mixing.

- **v1.0** — Introduce *Sweet colour wheel* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Dissolve coloured sweets to create a rainbow, Royal Society of Chemistry (Education in Chemistry). <https://edu.rsc.org/download?ac=537210>. "spread along the base of the plate leading to clearly defined bands of colour that tend not to blend with one another" Fetched 2026-12-23.

[^2]: Dissolve coloured sweets to create a rainbow, Royal Society of Chemistry (Education in Chemistry). <https://edu.rsc.org/download?ac=537210>. "The denser solution then sinks to the bottom of the container and spreads along the base" Fetched 2026-12-23.

[^3]: Dissolve coloured sweets to create a rainbow, Royal Society of Chemistry (Education in Chemistry). <https://edu.rsc.org/download?ac=537210>. "diffusion of small molecules, like our food colouring and sugar, typically happens at millimetres per minute at room temperature" Fetched 2026-12-23.

[^4]: Dissolve coloured sweets to create a rainbow, Royal Society of Chemistry (Education in Chemistry). <https://edu.rsc.org/download?ac=537210>. "Add water from the beaker slowly and carefully to the centre of the dish to almost submerge the sweets" Fetched 2026-12-23.

[^5]: Dissolve coloured sweets to create a rainbow, Royal Society of Chemistry (Education in Chemistry). <https://edu.rsc.org/download?ac=537210>. "Skittles’ sugary centres seem to move more quickly than the chocolatey centres of M&Ms" Fetched 2026-12-23.
