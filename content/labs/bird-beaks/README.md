# 🐦 Model bird beaks

## 🧪 Family trial

Work at a dry, level indoor table. The child draws a 15 × 10 cm grid, cuts 30 paper strips, each 5 × 1 cm, and folds each one at the centre into a roof that a pencil can pass under. Spread them out on a smooth tray and place an empty bowl beside it. Predict the winner, then compare how many strips one person transfers in 30 seconds with a spring clothes peg and with a tablespoon. The child writes a guess for each tool first. An adult calls the start and the stop. Use the same hand, tray, strip arrangement and bowl position each time. Count only the strips that reach the bowl by the signal. Return all strips to their starting positions before each attempt. Do three paired rounds and start with the spoon in round two to vary tool order. Compare each pair and add the catches for each tool.

Use clean scrap paper and borrow the reusable tools for an estimated CZK 0 in purchases. The child cuts the paper. An adult keeps time. Plan about 40 minutes: 20 to draw, cut, fold and set out, and 20 for six hunts, counting and resetting. Check the peg for splinters or loose parts, and stop if it is damaged. Keep paper pieces away from younger siblings and clear the table after the test. This activity uses paper prey and stays indoors. [American Academy of Pediatrics guidance on small objects](https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx?kbid=62548).

## 💡 Feeding model

The peg closes around an item, while the spoon supports it from below. A bird’s beak shape can make some ways of gathering food easier. This version uses folded paper as standard prey on a fixed surface and compares timed catches. The result depends on the tools, prey, surface and person. Three pairs show whether the result repeats under those conditions. Starting with the spoon in the second pair varies practice effects across pairs. The tools stand for two ways of picking up food and are only rough analogues of bird beaks. If the starting supply runs out, the score has reached a ceiling. See also the [University of Arizona’s beak activity, p. 16](https://biodiversityproject.arizona.edu/sites/default/files/2024-06/6th%20Grade%20Data%20Literacy%20Outreach.pdf), which uses a clothes peg and spoon among other tools to compare how beak shape affects food collection.

## 📐 Geometry

The [Blender model](scripts/bird_beaks.py) checked 30 non-overlapping 5 × 1 cm strips resting on the tray with a 1.2 cm fold rise, a separate bowl with a 10.34 cm inner opening, a 7.5 cm clothes peg with touching jaws and a 6.4 × 4.1 cm spoon head with an attached handle. The [dimensions](dimensions.yaml) describe the depicted setup. The spoon and peg share one tray and bowl in the physical trial. The static scene establishes arrangement and dimensions. Catch counts, whether a given spoon slides under the paper smoothly and age suitability remain for family testing.

## 🔬 Checked science

- A goose bites hard with a narrow beak and tears off plants, while a duck takes in water with a wide beak and strains out food: supported for waterfowl in general.[^1] The study's general finding is that diet is the main influence on waterfowl beak shape, so the card names these two birds and makes no rule for every bird. Grass stands for the leaves and tough plant parts in the source.
- The peg presses the fold from two sides and the spoon supports the worms from below: this describes the model and is visible in the test. How many worms each tool carries stays open for the family trial.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Bird’s nest*. Set the time to 40 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, adult guidance and explanation. Update the model dimensions.

- **v2.0** — Add family play and discovery tasks to *Model bird beaks* and revise the trial instructions.

- **v1.2** — Replace inaccessible sources for *Model bird beaks* and update the supporting notes.

- **v1.2** — Rewrite the steps, reason and help text, and add checked-science sources.

- **v1.1** — Reuse shared 3D helpers for bounding-box measurements after modifiers and mesh construction.

- **v1.1** — Shorten the English text to fit the printable layout.

- **v1.0** — Introduce *Model bird beaks* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Fowl-mouthed study finds that diet shaped duck, goose beaks, Brown University. <https://www.brown.edu/news/2017-05-30/beaks>. "have shorter, narrower beaks that give geese a more forceful bite for pruning tough plant parts." Fetched 2026-12-24.
