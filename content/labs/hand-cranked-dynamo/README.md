# 🔦 Hand-cranked dynamo

Does a hand generator make the same patch of light at two rates? Try a directly powered enclosed torch. The child turns the crank and rates the light patch while a helper keeps the case steady and cues the rhythm. The activity varies crank rate, unlike the chapter’s *Solar electricity* activity, which varies the light reaching a panel.

## 🧪 Family trial

Use a borrowed enclosed unit with manufacturer instructions that confirm direct output to the lamp, without stored energy or brightness regulation. If a suitable unit is unavailable, skip this test. Never open or rewire a torch. Set it on a folded towel on a dry table. Place a 10 × 10 cm white paper target upright 30 cm from its lens, mark both positions and check that the crank and hand clear the support and table. The adult steadies the fixed case away from the crank and cues the child. Keep faces away from the lens and score only the target. Stop on movement, rubbing, catches or unexpected light after stopping.

1. Choose one viewing mark beside the torch. Keep the same room lighting, target and lens direction. Predict the result for a stop, three turns in 6 s and six turns in 6 s.
2. Run three turns in 6 s, then six in 6 s. Cue the turn each two seconds for the first run and each second for the second run. Judge brightness during the middle two seconds. After each run stop fully and record the target at rest.
3. Score 0 for no patch, 1 for faint and 2 for bright. Repeat the two rates. Equal scores count as a tie. Record changed conditions or an unreadable or inconsistent result instead of assigning a trend to those runs.

The stand and target use reused materials, estimated at CZK 0 with a borrowed torch and stopwatch. The 20-minute duration and ages are estimates. No local torch, repeatability or brightness has been verified.

## 📐 Geometry

The [model](scripts/hand_cranked_dynamo.py) places a representative torch profile on a folded rest, checks the crank envelope and 30 cm lens-to-target distance and aligns the lens centre to the target. Use the actual borrowed torch to confirm the printed clearance check. The illustration shows the setup at rest without a light patch.

## 🔬 Checked science

- Movement between magnet and coil creates electrical output. In a direct-output demonstration, increased crank rate can make the lamp brighter.[^dynamo-demo][^dynamo-bike] The same response is unverified for the family’s torch.
- A bicycle wheel can drive a generator supplying its light.[^dynamo-bike]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Hand-cranked dynamo* and revise the trial instructions.
- **v1.0** — Introduce *Hand-cranked dynamo* as a Czech and English activity card with illustrations, a checked 3D model.

[^dynamo-demo]: 6B-09 Magneto (Electric Generator), Purdue University Department of Physics and Astronomy. <https://www.physics.purdue.edu/demos/display_page.php?item=6B-09>. "Then by turning the crank faster, show that the brightness increases." Fetched 2026-12-20.

[^dynamo-bike]: Generating Electricity, Centre for Industry Education Collaboration, University of York, bicycle demonstration. <https://www.york.ac.uk/media/ciec/Generating-Electricity%20edited.pdf#page=16>. "using a bicycle with a dynamo to show how turning the wheel will power the lights." Fetched 2026-12-20.
