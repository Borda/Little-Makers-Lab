# ⚙️ Sliding rack gate

Predict and measure the travel of one marked cardboard gate when each of two pinions makes one turn. *Forwards and backwards* compares the direction of two rotating gears. This experiment measures straight travel on a shared rack.

## 📐 Geometry

The [model](scripts/rack_gate.py) and [template generator](scripts/rack_drawings.py) use the existing *Forwards and backwards* involute profile with a smaller tip and a rack of matching 25° flanks. The 26 cm rack has 20 teeth with 1.30 cm pitch. The model reports 15.6 cm and 20.8 cm nominal travel, leaving the left end 3.9 cm from the axis after the longer run. Each wheel clears the rack at 101 sampled phases at nominal geometry and four perturbation corners. The model allows a uniform 0.25 mm trim or extension on both profiles and 0.50 mm of combined transverse guide and bore shift. The analytical contact ratios at the shortest tips and maximum separation are 1.20 and 1.22. The spine and pinion are matched to the same 2 mm card layers, with 0.4 mm guide play in plan.

The desk model assumes flat card and a straight cut. Individual burrs, paper thickness, axle tilt, adhesive creep, backlash under load and how well the gate slides need a physical build. Use a folded approximately 0.4 mm paper shim and check that the strip moves freely before fixing the rails. Print, physical and child trials are pending.

## 🧰 Supplies and safety

Reuse one sheet of smooth card and one piece of thicker corrugated packaging. Allow an estimated CZK 50–100 for card, tape, printing and a skewer if needed. Borrow the knife, mat and awl. An adult handles cutting and hole making. Test on a flat table with fingers on the face of the driving wheel. Keep the small removable axle away from toddlers.

## 🔬 Checked science

- The wheel's teeth mesh with the straight rack's teeth, turning rotation into straight movement.[^1]
- With matched tooth pitch, a larger pitch diameter gives more travel per turn. Each tooth advances the rack one pitch, so one turn advances it by the tooth count times the pitch, the pitch circle’s circumference.[^2]
- In rack-and-pinion steering the wheel moves the rack sideways, and the steering linkage turns the road wheels.[^3]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Sliding rack gate* and revise the trial instructions.
- **v1.0** — Introduce *Sliding rack gate* as a Czech and English construction guide with illustrations, a checked 3D model.

[^1]: CSC 297 Robot Construction: Joints, University of Rochester. <https://www.cs.rochester.edu/u/nelson/courses/csc_robocon/robot_manual/joints.html>. "The linear element is the rack, the circular gear the pinion." Fetched 2026-12-20.

[^2]: CSC 297 Robot Construction: Joints, Gear Specifications, University of Rochester. <https://www.cs.rochester.edu/u/nelson/courses/csc_robocon/robot_manual/joints.html>. "Pitch specifies the distance between teeth on the pitch circle" Fetched 2026-12-20.

[^3]: Automotive, Class XII, Steering System, p. 22, Central Board of Secondary Education. <https://cbseacademic.nic.in/web_material/Curriculum21/publication/srsec/804-Automotive_Handbook.pdf#page=33>. "The movement of the rack is transmitted through the tie rods and spindle arms to steer the front wheels." Fetched 2026-12-20.
