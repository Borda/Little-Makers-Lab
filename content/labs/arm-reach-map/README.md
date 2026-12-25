# 🦾 Arm reach map

The arm of a flat cardboard digger reaches different targets when its elbow is taped straight or free to bend. This model checks reach from a fixed shoulder joint P. [Elbow joint](../elbow-joint/README.md) studies the wrist path around the elbow and [Rotating crane](../rotating-crane/README.md) studies load placement. [Two-joint excavator](../two-joint-excavator/README.md) moves a standing digger with water and studies when to curl the bucket. Allow 25–60 minutes for ages 7–12. The child draws, cuts, glues, pins and tapes. An adult only pierces five holes. Estimated cost is CZK 0–20 using packaging card, two split pins, a little glue and masking tape.

## 🧪 Family trial

Use an indoor table, a thick card backing board under every hole and a map taped down at all four corners. Keep the pins and small pieces away from toddlers. Target A is 6 cm and target C is 14 cm from P. The child chooses the place of target B, for example 8 cm beside A. Each target is a circle 1 cm wide, so a slightly loose joint still gives a clear hit or miss. The 6 cm tape runs along the arm and sticks to both pieces, because the bucket piece covers the first 1 cm of the long piece on each side of the pin. The bucket widens only on one side and beyond the tape, so the other edge stays straight for the ruler. Its one sharp corner is the tip that counts. Guess first, then compare the same targets with the tape on and off. Look at the tip from directly above. Reset by straightening the arm against a ruler and taping the elbow again.

## 🔬 Checked science

- Straight links fix the tip at a radius equal to their combined lengths. Releasing the elbow changes the tip's distance to the shoulder so it can also reach inside that radius.[^reach]
- Keep small fasteners out of reach of younger children.[^safety]

## 📐 Geometry

The [model](scripts/arm_reach_map.py) checks two effective 7 cm spans. With the shoulder fixed at P, A is 6 cm away and the example B is 10 cm away. Both require elbow bend. C is 14 cm away and accessible in both settings. A and the example B lie more than one target width inside the straight reach. The digger body is one 7 × 6 cm piece of corrugated card, 0.20 cm thick. It lifts the arm, so the elbow pin has 0.12 cm of clearance over the map. Its farthest corner is 4.84 cm from P. The elbow circles at 7 cm, so pin legs up to 1.5 cm long pass outside the body, and a target at least 6 cm from P stays uncovered. Glue stops the body from turning with the arm. The tracks end level with the lower map edge. Physical turning resistance, cutting the corrugated digger with scissors, the glue bond, tape retention, cutting accuracy, printing and child trials are pending.

## 📝 Changelog

- **v5.0** — Turn the bare arm into a flat digger. The spacer square becomes a glued tracked body and the pointed strip gets a bucket. Add glue, keep target B at least 6 cm from P and set the time to 25–60 minutes. Update the template, drawings and model.
- **v4.0** — Add a simpler start and a link to *Finding the centre of a circle*. Set the suggested age to 7–12 instead of 9–12. Set the time to 40 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Arm links and map markers* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Arm reach map* and revise the trial instructions.
- **v1.0** — Introduce *Arm reach map* as a Czech and English activity card with illustrations, a checked 3D model.

[^reach]: Nancy Lineken Hagelgans, Planar Linkages: Robot Arms and Carpenters’ Rulers, §3, Theorem 3.2, DIMACS, Rutgers University. <https://archive.dimacs.rutgers.edu/Publications/Modules/Module03-4/dimacs03-4.pdf#page=9>. "The reachability region of a 2-link robot arm is a closed annulus centered at the shoulder." Fetched 2026-12-20. The outer bound is the sum of the link lengths. For equal, unrestricted links the inner radius is zero. This cardboard model checks only the three marked targets.

[^safety]: Is Your Child Safe? Play Time, Health Canada. <https://www.canada.ca/en/health-canada/services/consumer-product-safety/reports-publications/consumer-education/your-child-safe/play-time.html>. "These items are common causes of choking." Fetched 2026-12-20.
