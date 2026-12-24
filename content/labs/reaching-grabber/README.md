# 🧰 Reaching grabber

The child builds a string-pulled pincer and counts how often it lifts the same empty cup from three marks while the hand stays above zero. *Mechanical hand* tests how a tendon bends a finger. This guide compares where a remote jaw can reach after a single pull. It leads to the [scissor lift](../scissor-lift/README.md), where crossed strips carry a movement upwards.

## 🧪 Family trial

1. Print the sheet at 100% and check the 5 × 5 cm square. The child cuts the parts out roughly, glues the two purple bridges to thin card and the rest to 2 mm cardboard, then cuts them out along the red line.
2. An adult pierces the 12 holes and cuts two slots, 25 × 2 mm, in one end of the tube. The child tries a split pin in every hole.
3. The child tapes the base into the tube, pins both jaws, ties the string to the slider, pins both links to it and runs the string through the tube with a pencil. The legs of the shared pin lie across the slider. Lengthwise they would catch on the front edge of the base.
4. The child joins the links to the jaws. An adult checks all five joints. The child tapes down the bridges, sets the two stops and hooks on the elastic band.
5. Mark zero and 50, 53 and 56 cm on the table. Write a guess for each mark, then make three attempts at each. A success is the cup held 1 cm above the table for a count of three. Keep the rear edge of the tube above zero and leave the stops alone.

The full activity suits ages 10–12. The child does everything except piercing, cutting the slots and checking the joints. Allow an estimated 75 minutes.

## 📐 Geometry

The [model](scripts/grabber.py) and the [cutting sheet](scripts/grabber_drawings.py) share [centimetres](dimensions.yaml). The step pictures are editable SVG files with the same sizes, so redraw them if a dimension changes. `make model reaching-grabber` reports these values for the 7 mm pull.

| Check                                             | Distance (cm) |
| ------------------------------------------------- | ------------: |
| Open gap between the jaws                         |          7.60 |
| Closed gap beside a cup at 50 cm                  |          6.26 |
| Closed tips short of the centre of a cup at 53 cm |          0.04 |
| Gap between the closed jaws and a cup at 56 cm    |          1.00 |
| Front stop to the links when open                 |          0.36 |
| Rear stop to the rear bridge when pulled          |          0.20 |
| Shared pin to the front edge of the base          |          0.25 |
| Heel of a closed jaw inside the edge of the base  |          0.25 |
| Overlap of the base and the tube                  |          2.50 |

A cup 6.5 cm across below the rim fits between the open jaws and is wider than the closed gap at 50 cm. At 56 cm the jaws close in front of it. At 53 cm the tips meet the cup almost exactly at its widest place, so the model cannot say whether it holds. The family finds out. If the cup dents, move the front stop closer to its bridge and use the same setting for every mark.

The jaws, slider and links are wider than in the first design, so the holes keep more cardboard around them and the parts are easier to cut. Two bridges of folded thin card replace three narrow ones of thick card. The jaws keep their reach in front of the pivots, because the test marks depend on it. The slider has to fit inside the 4 cm tube.

This is a geometry record. The model leaves out friction, bending, pin play and holding force. The string sliding through the tube, the tension of the band, the tape on the bridges and lifting without crushing still need a real trial. No child has tested the guide and no printed sheet has been measured.

## 🧰 Supplies and safety

Reuse a tube from wrapping paper and flat packaging cardboard. Estimate CZK 50–150 for the pins, cup, band and tape if needed. This estimate has not been checked against prices. The adult works on a mat and puts sharp tools away at once. Test only with a light empty cup. Keep fingers out of the jaws and the string away from necks. A short tab replaces a string loop. Stop if a pin loosens or a sharp end shows.

## 🔬 Checked science

- A drawbar guided along a straight path can drive two linked jaws together through symmetric pivot motion.[^1]
- Long-handled grabbers can lift dropped objects by closing a claw remotely.[^2]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Cardboard scissor lift*. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Reaching grabber* and revise the trial instructions.
- **v1.0** — Introduce *Reaching grabber* as a Czech and English construction guide with illustrations, a checked 3D model.

[^1]: 03.4 Kinematic Analysis, Robot Mechanism Design, University of Texas at Austin. <https://cloud.wikis.utexas.edu/wiki/spaces/RMD/pages/666960213/03.4%2BKinematic%2BAnalysis>. "its motion is then transmitted to the symmetric finger linkage, producing coordinated opening and closing of the claw." Fetched 2026-12-20.

[^2]: Assistive Devices for Daily Living, Stanford University. <https://parkinsonsblog.stanford.edu/2022/06/assistive-devices-for-daily-living-webinar-notes/>. "Pulling the trigger causes the claw on the end of the device to close, allowing you to pick up things" Fetched 2026-12-20.
