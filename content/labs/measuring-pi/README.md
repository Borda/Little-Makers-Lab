# 🟠 Discovering pi

Does a larger lid fit more of its own diameters around the rim? The [constant perimeter activity](../constant-perimeter/README.md) keeps a fence length fixed and varies the area. Here both lengths change. A child compares the number of diameters in one trip around each of three circular lids.

## 🧪 Family trial

Use three clean, undamaged plastic lids of different diameters between 5 and 9 cm. Look for a straight cylindrical band at least 6 mm tall with no tabs or ridges. Set them on a table indoors. Supervise cutting while seated, use round-tipped scissors and stop if a lid cracks. The [NHS scissor guidance](https://childrenandfamilyhealthdevon.nhs.uk/resources/scissor-skills-pre-scissor-activities-and-types-of-scissors/) recommends rounded tips and supervision.

- Before measuring, predict whether the count grows with lid size. Use three strips from the same A4 sheet, each 29.7 cm long and 6 mm wide. Keep the same ruler, units and snug fit throughout.
- Move the ruler across the lid to find the widest reading between opposite outside edges. Wrap the strip around that same edge once. Hold the starting end in place and mark the outer layer where it returns to the start.
- Read both lengths to the nearest millimetre and enter them in centimetres. Divide the circumference by the diameter and write the quotient on the corresponding strip. Help round to two decimal places. Compare all three estimates with the prediction.
- A gap under the paper adds length. An off-centre measurement shortens the apparent diameter. Either can inflate the quotient. Repeat a surprising measurement before comparing it with the others.

[NASA JPL’s Pi Day activities](https://www.jpl.nasa.gov/edu/resources/collection/pi-day-activities-for-the-classroom/) explain why the quotient for a circle is π, about 3.14. In the [comparison drawing](drawings/diameters.svg), each blue bracket represents one diameter. After three brackets, a little paper still separates the last bracket from the pencil mark.

Allow an estimated 20 minutes for ages 10–12 with help. Reusing an old printout and lids with a borrowed pencil, ruler and scissors gives an estimated extra cost of CZK 0. No purchases or timings have been recorded.

## 📐 Geometry

The [model](scripts/measuring_pi.py) checks the diameter and follows the 256 edges of each circular rim. It measures the strip mesh from the start to the mark and verifies closure and total length, including at least 1 cm of spare paper. The largest lid keeps the strip in the render. These [example dimensions](dimensions.yaml) are optional.

| Outside diameter (cm) | One turn on the mesh (cm) | Paper left (cm) |
| --------------------: | ------------------------: | --------------: |
|                     5 |                    15.708 |          13.992 |
|                     7 |                    21.991 |           7.709 |
|                     9 |                    28.274 |           1.426 |

These are geometry checks from `make model measuring-pi`. Each polygonal turn differs from π times the diameter by less than 0.001 cm. The fit calculation treats the paper as a surface. Real paper thickness, tension and the accuracy of the mark can change the reading. Simulation, a physical trial and a child-led test are pending.

## 📝 Changelog

- **v1.0** — Introduce *Discovering pi* with Czech and English instructions, printable illustrations and a 3D assembly model.
