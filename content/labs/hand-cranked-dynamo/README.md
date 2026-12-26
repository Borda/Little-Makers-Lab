# 🔦 Hand-cranked dynamo

Does a hand generator make the same patch of light at two speeds? Try a directly powered enclosed torch. The child steadies the case with one hand, turns the crank with the other, counts six seconds aloud and rates the patch of light. The activity varies crank speed, unlike the chapter’s *Solar electricity* activity, which varies the light reaching a panel.

## 🧪 Family trial

Borrow an enclosed torch whose manual confirms direct output to the lamp, without stored energy or brightness regulation. Without such a torch, skip the test. Never open or rewire a torch. Lay it on a towel folded 6 cm high on a dry table beside a wall. Tape a 10 × 10 cm white paper target to the wall, 30 cm from the torch glass, and mark the towel with tape. Check that the crank and fingers clear the table. Keep faces away from the lens and rate only the target. Stop if the torch slides or the crank catches.

1. Practise counting to six with a stopwatch, one number a second. Dim the room. Guess the brightness at 0, 3 and 6 turns in 6 s.
2. Rate the target with the crank still. Turn three times in 6 s, one turn for two numbers. Stop, wait for the target to go dark, then turn six times in 6 s, one turn for each number. Write down the brightness seen while turning.
3. Rate 0 for no light, 1 for faint, 2 for bright and 3 for very bright. Repeat both speeds and write the second numbers beside the first. Equal ratings are a valid result. A target that stays lit after stopping shows stored energy, so end the test.

The adult chooses the torch from its manual. A child of 7 can do the rest: fold, cut a paper square, tape, measure, turn and count. The target and towel use household materials, estimated at CZK 0 with a borrowed torch and stopwatch. The 20-minute duration and ages are estimates: 10 for the setup, 3 for practice and 7 for the runs and notes. No local torch, repeatability or brightness has been verified.

## 📐 Geometry

The [model](scripts/hand_cranked_dynamo.py) places a representative torch profile on a folded rest, checks the crank envelope and 30 cm lens-to-target distance and aligns the lens centre to the target. Use the actual borrowed torch to confirm the printed clearance check. The illustration shows the setup at rest without a light patch.

## 🔬 Checked science

- Relative movement of a magnet and a coil induces a voltage, and faster movement gives a larger one.[^dynamo-induction]
- In a direct-output demonstration, a faster crank makes the lamp brighter.[^dynamo-demo] The same response is unverified for the family’s torch.
- A bicycle wheel can drive a dynamo that supplies its light.[^dynamo-bike]

The explanation picture is a simplified dynamo. A real torch usually hides gears and several coils inside: unable to verify for the family’s torch.

## 📝 Changelog

- **v3.1** — Join the wire to the leg of the LED in the comparison. Bring the build closer in the opening picture.
- **v3.0** — Add a simpler start and a link to *Reversing a motor*. Set the suggested age to 7–12 instead of 9–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Hand-cranked dynamo* and revise the trial instructions.
- **v1.0** — Introduce *Hand-cranked dynamo* as a Czech and English activity card with illustrations, a checked 3D model.

[^dynamo-induction]: 20.3 Electromagnetic Induction, *Physics*, OpenStax. <https://openstax.org/books/physics/pages/20-3-electromagnetic-induction>. "Experiments such as this show that the induced emf is proportional to the rate of change of the magnetic field." Fetched 2026-12-24.

[^dynamo-demo]: 6B-09 Magneto (Electric Generator), Purdue University Department of Physics and Astronomy. <https://www.physics.purdue.edu/demos/display_page.php?item=6B-09>. "Then by turning the crank faster, show that the brightness increases." Fetched 2026-12-20.

[^dynamo-bike]: Generating Electricity, Centre for Industry Education Collaboration, University of York, bicycle demonstration. <https://www.york.ac.uk/media/ciec/Generating-Electricity%20edited.pdf#page=16>. "using a bicycle with a dynamo to show how turning the wheel will power the lights." Fetched 2026-12-20.
