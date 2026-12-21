# 🦾 Arm reach map

A cardboard arm reaches different targets when its elbow is fixed or free. This model checks reach from a fixed shoulder. [Elbow joint](../elbow-joint/README.md) studies the wrist path around the elbow and [Rotating crane](../rotating-crane/README.md) studies load placement. Allow 35 minutes for ages 9–12 with help cutting and fastening. Estimated cost is CZK 0–20 using packaging card, two split pins and a little masking tape.

## 🧪 Family trial

Use an indoor table, a firm backing board for adult hole punching and a fixed taped map. Keep both brad legs flattened and away from toddlers. Sight the pointed tip from directly above. Invite a friend to predict which targets are reachable. Compare the same marks with the elbow taped straight and with the tape peeled away. Stop if a joint binds. Ask the adult to flatten or loosen the fastener before continuing. Reset by straightening the same links and taping the elbow again.

## 🔬 Checked science

- Straight links fix the tip at a radius equal to their combined lengths. Releasing the elbow changes the tip's distance to the shoulder so it can also reach inside that radius.[^reach]
- Keep small fasteners out of reach of younger children.[^safety]

## 📐 Geometry

The [model](scripts/arm_reach_map.py) checks two effective 7 cm spans. With the shoulder fixed at P, A is 6 cm away and B is 10 cm away. Both require elbow bend. C is 14 cm away and accessible in both settings. The elbow brad has 0.12 cm of clearance over the map beneath the 0.20 cm shoulder spacer. Physical turning resistance, tape retention, cutting accuracy, printing and child trials are pending.

## 📝 Changelog

- **v3.0** — Add the printable *Arm links and map markers* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Arm reach map* and revise the trial instructions.
- **v1.0** — Introduce *Arm reach map* as a Czech and English activity card with illustrations, a checked 3D model.

[^reach]: Nancy Lineken Hagelgans, Planar Linkages: Robot Arms and Carpenters’ Rulers, §3, Theorem 3.2, DIMACS, Rutgers University. <https://archive.dimacs.rutgers.edu/Publications/Modules/Module03-4/dimacs03-4.pdf#page=9>. "The reachability region of a 2-link robot arm is a closed annulus centered at the shoulder." Fetched 2026-12-20. The outer bound is the sum of the link lengths. For equal, unrestricted links the inner radius is zero. This cardboard model checks only the three marked targets.

[^safety]: Is Your Child Safe? Play Time, Health Canada. <https://www.canada.ca/en/health-canada/services/consumer-product-safety/reports-publications/consumer-education/your-child-safe/play-time.html>. "These items are common causes of choking." Fetched 2026-12-20.
