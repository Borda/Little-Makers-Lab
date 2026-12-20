# 🐦 Model bird beaks

## 🧪 Family trial

Work at a dry, level indoor table. Cut 30 paper strips, each 5 × 1 cm, and make the same shallow fold at the centre of each one. Spread them out on a smooth tray and place an empty bowl beside it. Predict the winner, then compare how many strips one person transfers in 30 seconds with a spring clothes peg and with a tablespoon. Use the same hand, tray, strip arrangement and bowl position each time. Count only the strips that reach the bowl by the signal. Return all strips to their starting positions before each attempt. Do three paired rounds and start with the spoon in round two to vary tool order. Compare each pair and add the catches for each tool.

Use clean scrap paper and borrow the reusable tools for an estimated CZK 0 in purchases. An adult cuts the strips and keeps time. Check the peg for splinters or loose parts, and stop if it is damaged. Keep paper pieces away from younger siblings and clear the table after the test. This activity uses paper prey and stays indoors. [American Academy of Pediatrics guidance on small objects](https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx?kbid=62548).

## 💡 Feeding model

The peg closes around an item, while the spoon supports it from below. A bird’s beak shape can make some ways of gathering food easier. The Cornell Lab’s home activity inspired the choice of tools. This version uses folded paper as standard prey on a fixed surface and compares timed catches. The result depends on the tools, prey, surface and person. Three pairs show whether the result repeats under those conditions. Starting with the spoon in the second pair varies practice effects across pairs. The tools stand for two ways of picking up food and are only rough analogues of bird beaks. If the starting supply runs out, the score has reached a ceiling. See also the [University of Arizona’s beak activity, p. 16](https://biodiversityproject.arizona.edu/sites/default/files/2024-06/6th%20Grade%20Data%20Literacy%20Outreach.pdf), which uses a clothes peg and spoon among other tools to compare how beak shape affects food collection.

## 📐 Geometry

The [Blender model](scripts/bird_beaks.py) checked 30 non-overlapping 5 × 1 cm strips resting on the tray with a 0.65 cm fold rise, a separate bowl with a 10.34 cm inner opening, a 7.5 cm clothes peg with touching jaws and a 6.4 × 4.1 cm spoon head with an attached handle. The [dimensions](dimensions.yaml) describe the depicted setup. The spoon and peg share one tray and bowl in the physical trial. The static scene establishes arrangement and dimensions. Catch counts, whether a given spoon slides under the paper smoothly and age suitability remain for family testing.

## 🔬 Checked science

- A bird's beak shape suits the food it hunts: unable to verify. The Cornell Lab pages named in this README refused both curl and WebFetch with HTTP 403, so no page was read.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Model bird beaks* and revise the trial instructions.

- **v1.2** — Replace inaccessible sources for *Model bird beaks* and update the supporting notes.

- **v1.2** — Rewrite the steps, reason and help text, and add checked-science sources.

- **v1.1** — Reuse shared 3D helpers for bounding-box measurements after modifiers and mesh construction.

- **v1.1** — Shorten the English text to fit the printable layout.

- **v1.0** — Introduce *Model bird beaks* with Czech and English instructions, printable illustrations and a 3D assembly model.
