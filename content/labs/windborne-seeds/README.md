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

[Richard Corlett's account of seed dispersal](https://repository.si.edu/server/api/core/bitstreams/1495760c-d37f-4f04-b7f7-4084ec358649/content#page=23) explains why wind speed, release height and wing area relative to mass matter. [Caltech's maple study](https://www.caltech.edu/about/news/maple-seeds-and-animals-exploit-same-trick-fly-1540) gives an example of a wing slowing descent and giving the wind more time to carry a fruit away.

The same strip keeps the amount of paper constant. Folding reduces the area facing the fan and also changes stiffness and the distribution of mass. Hand strokes vary. Three flights can suggest a pattern but cannot isolate the effect of area or establish a universal ranking. For another comparison, use a fresh strip of the same paper and repeat the sequence without the fan.

## 📐 Geometry

Running `make model windborne-seeds` checked the [Blender model](scripts/windborne_seeds.py) against the [dimensions](dimensions.yaml). The 8 cm wide wing measured 12, 6 and 3 cm long with one, two and four touching layers. Each stack retained 12 cm of paper length. The bottom corner lined up with zero at 12 cm above the table. The 20 cm square fan cleared the table and left gaps of 20 and 10 cm in each trial. The saved scene shows the unfolded wing at the start.

Only geometry is verified. Airflow, landing distances, print readability and use by children still need physical trials. No flight simulation was run.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for length checks and mesh measurements after modifiers.
- **v1.0** — Introduce *Windborne seeds* with Czech and English instructions, printable illustrations and a 3D assembly model.
