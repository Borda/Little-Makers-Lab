# ⚙️ Sliding rack gate

Predict and measure how far a cardboard gate goes when each of two wheels makes one turn. The child cuts the parts, draws the planks of the gate and draws a gatepost where the gate should stop. *Forwards and backwards* compares the direction of two rotating gears. This experiment measures straight travel on a shared rack.

## 📐 Geometry

The [model](scripts/rack_gate.py) and [template generator](scripts/rack_drawings.py) use the *Forwards and backwards* involute profile with a smaller tip and a rack of matching 25° flanks. The 26 cm rack has 20 teeth with 1.30 cm pitch. The model reports 15.6 cm and 20.8 cm nominal travel, leaving the left end 3.9 cm from the axis after the longer run. Each wheel clears the rack at 101 sampled phases at nominal geometry and four perturbation corners. The model allows a uniform 0.25 mm trim or extension on both profiles and 0.50 mm of combined transverse guide and bore shift. The analytical contact ratios at the shortest tips and maximum separation are 1.20 and 1.22. The slider and both wheels rest on one 2 mm card layer, so the wheels and the gate meet at the same height.

A 9 cm pad and a 3 cm rail lie on a 50 × 14 cm board. The pad carries the wheels and its lower edge is the upper side of the 2 cm groove. The child traces the slider and sticks the rail below the pencil line, which leaves the modelled 0.4 mm of play. Gauge G stands on the rail and transfers both axle positions. Its right edge marks the start of the right end of the gate, which is also the pointer on the ruler. The 3 cm axle stands on the table and rises 2.2 cm above the pad.

The template keeps the rack at 26 cm because it already uses the length of an A4 page and the larger wheel needs 20.8 cm of travel. The other drawings are hand-editable SVGs in top or tilted view. Their proportions follow [the dimensions](dimensions.yaml).

The desk model assumes flat card and a straight cut. Burrs, paper thickness, axle tilt, adhesive creep, backlash under load, how well a child cuts the teeth with scissors and how well the gate slides need a physical build. Print, physical and child trials are pending.

## 🧰 Supplies and safety

Reuse one sheet of stiff card that scissors can cut and one piece of thicker corrugated packaging. Allow an estimated CZK 50–100 for card, tape, printing and a skewer if needed. Borrow the awl and the optional knife. The child cuts with scissors. An adult pierces the holes and shortens the axle, and cuts with the knife when the card is too hard. Test on a flat table with one finger in the white circle on the wheel and away from the teeth. Keep the short axle away from toddlers.

## 🔬 Checked science

- The wheel's teeth mesh with the straight rack's teeth, turning rotation into straight movement.[^1]
- With matched tooth pitch, a larger pitch diameter gives more travel per turn. Each tooth advances the rack one pitch, so one turn advances it by the tooth count times the pitch, the pitch circle’s circumference.[^2]
- In rack-and-pinion steering the wheel moves the rack sideways, and the steering linkage turns the road wheels.[^3]

The closing prompt asks the child to look for a toothed strip on a sliding gate. It is an invitation to look, not a claim that every gate has one.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Rung climber*. Set the time to 90 minutes instead of 65. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Sliding rack gate* and revise the trial instructions.
- **v1.0** — Introduce *Sliding rack gate* as a Czech and English construction guide with illustrations, a checked 3D model.

[^1]: CSC 297 Robot Construction: Joints, University of Rochester. <https://www.cs.rochester.edu/u/nelson/courses/csc_robocon/robot_manual/joints.html>. "The linear element is the rack, the circular gear the pinion." Fetched 2026-12-20.

[^2]: CSC 297 Robot Construction: Joints, Gear Specifications, University of Rochester. <https://www.cs.rochester.edu/u/nelson/courses/csc_robocon/robot_manual/joints.html>. "Pitch specifies the distance between teeth on the pitch circle" Fetched 2026-12-20.

[^3]: Automotive, Class XII, Steering System, p. 22, Central Board of Secondary Education. <https://cbseacademic.nic.in/web_material/Curriculum21/publication/srsec/804-Automotive_Handbook.pdf#page=33>. "The movement of the rack is transmitted through the tie rods and spindle arms to steer the front wheels." Fetched 2026-12-20.
