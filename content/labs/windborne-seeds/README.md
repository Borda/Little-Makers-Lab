# 🍃 Windborne seeds

Which wing carries a paper seed farthest downwind? This one-page comparison takes about 25 minutes for ages 7–12 with an adult. The [paper helicopter](../paper-helicopter/README.md) tests rotation and the [paper windsock](../paper-windsock/README.md) shows wind direction. Here the child measures how far a seed travels away from its starting point.

## 🧪 Family trial

Use a clear table indoors away from draughts. Provide an 8 × 12 cm rectangle of light paper, a 20 cm square of clean stiff card, a 30 cm ruler and a pencil. The adult can prepare the rectangles in advance. If cutting is needed, follow the NHS guidance on [rounded scissors](https://childrenandfamilyhealthdevon.nhs.uk/resources/scissor-skills-pre-scissor-activities-and-types-of-scissors/) and [seated supervision](https://www.ghc.nhs.uk/our-teams-and-services/children-and-young-people/physical-health/childrens-occupational-therapy/).

1. Draw a seed within the bottom 3 cm of the wing. Set the ruler alongside the flight path, pointing away from the fan. Predict a distance in centimetres before each drop.
2. Hold the paper by its top edge with the lower edge 12 cm above the table at the ruler's zero. Face its broad side towards the upright card. The adult centres the card at the height of the lower edge. Agree on a signal to release and make one simultaneous stroke from 20 cm to 10 cm away at a consistent pace. Stop if the card touches the paper or a hand.
3. Read the ruler level with the first point of contact on the table. Ignore sideways movement and any sliding. If the paper goes past the ruler, mark the spot with a finger and move the ruler end to end to finish measuring.
4. Fold the top edge back to the bottom and press the crease flat. Repeat the test, then fold and test again. Keep the seed visible and the width, release height, fan and timing the same. If a fold opens or the stroke starts late, reset and repeat that drop. Compare the three distances with the predictions.

**Estimated cost.** Allow CZK 0–10 for paper. Reuse a cereal box panel and borrow the ruler and pencil at no cost. These are planning estimates. No purchases or price survey were made.

## 🌱 What the test can show

[Caltech's maple study](https://www.caltech.edu/about/news/maple-seeds-and-animals-exploit-same-trick-fly-1540) shows how a vortex over a spinning wing generates lift, slowing the fruit's descent and giving the wind more time to carry it away. We do not measure rotation in the paper-strip test. We compare how far the fan carries each shape from the same release height.

The same strip keeps the amount of paper constant. Folding reduces the area facing the fan and also changes stiffness and the distribution of mass. Hand strokes vary. Three flights can suggest a pattern but cannot isolate the effect of area or establish a universal ranking. For another comparison, use a fresh strip of the same paper and repeat the sequence without the fan.

## 📐 Geometry

Running `make model windborne-seeds` checked the [Blender model](scripts/windborne_seeds.py) against the [dimensions](dimensions.yaml). The 8 cm wide wing measured 12, 6 and 3 cm long with one, two and four touching layers. Each stack retained 12 cm of paper length. The bottom corner lined up with zero at 12 cm above the table. The 20 cm square fan cleared the table and left gaps of 20 and 10 cm in each trial. The saved scene shows the unfolded wing at the start.

Only geometry is verified. Airflow, landing distances, print readability and use by children still need physical trials. No flight simulation was run.

## 🔬 Checked science

- The more area a body presents to moving air, the more the air pushes it.[^1] The source gives drag as growing with the size of the body; folding the paper also changes its stiffness and where its mass sits, and the push also depends on speed and shape, so the card's area-only story is simplified.
- Wind carries seeds that have wings or fluff.[^2] The source says it of fruits, such as the dandelion's, not of single seeds; the card treats them alike.
- A wing slows a falling seed, so the wind has longer to carry it.[^3] The source studies a spinning maple fruit; a flat paper strip does not spin, so it is only a rough model.

## 📝 Changelog

- **v1.1** — Replace inaccessible sources for *Windborne seeds* and update the supporting notes.
- **v1.1** — Note the adult cutting, clarify where the paper landed and rewrite the reason.
- **v1.0** — Reuse shared 3D helpers for length checks and mesh measurements after modifiers.
- **v1.0** — Introduce *Windborne seeds* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Drag Equation, NASA Glenn Research Center. <https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/>. "The drag depends directly on the size of the body." Fetched 2026-12-15.

[^2]: Biology 2e, section 32.2 Pollination and Fertilization, OpenStax. <https://openstax.org/books/biology-2e/pages/32-2-pollination-and-fertilization>. "Wind-dispersed fruit are lightweight and may have wing-like appendages that allow them to be carried by the wind." Fetched 2026-12-15.

[^3]: Maple Seeds and Animals Exploit the Same Trick to Fly, Caltech. <https://www.caltech.edu/about/news/maple-seeds-and-animals-exploit-same-trick-fly-1540>. "Because the seeds descend slowly as they swirl, they can be carried aloft by the wind and dispersed over great distances." Fetched 2026-12-15.
