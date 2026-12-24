# 💡 Stair light

A stair light can change from either end of the stairs. Draw a circuit on paper and follow the loop as each switch selects one of two lines. Unlike *Doll’s house lighting*, both switches control the same lamp. Paper parts show when current could flow in a real circuit. No electrical supply is used.

## 🧪 Family trial

Work on a dry tabletop with the printed template, scissors and a pencil for the table. Ages 7–12 cut straight lines in paper and move two strips. Without a printer, draw the parts on a blank A4 sheet with a ruler. This takes about 10 minutes longer and younger children may need help with measuring. The model costs CZK 0 with reused paper and existing tools. The working age and 25-minute duration are estimates.

1. Turn the sheet so the bulb is at the bottom. Put each lever on its outer contact and the selected A or B contact. Before tracing, predict whether the bulb would light.
2. Trace with a finger from plus through the bulb, right lever, one fixed line and left lever to minus. Count only an unbroken path. Try all four combinations with the same board. Record predictions and outcomes.
3. Set up one pair again. Change the left lever alone, trace, restore it, then change the right lever alone and trace again. The left lever stands for the switch downstairs and the right lever for the one upstairs. Reset by returning each lever to the dot pair shown for the chosen row.
4. To demonstrate to someone else, ask them to pick a starting row and a switch to change. Point to the new gap or the completed return path to explain the result.

## 📐 Geometry

The [model](scripts/stair_light.py) uses the [dimensions in centimetres](dimensions.yaml). The outer-to-branch displacement is 4 cm across and 3 cm up or down. The ends of the marked 5 cm line on each 6 × 1 cm strip therefore meet the intended contacts. The sheet measures 20 × 11 cm so that it fits on the A4 template beside the 5 × 5 cm check square. The pale staircase is decoration. The model checks both positions of both strips and all four circuit states, including each single-switch change. The opening parks the strips off the contacts so it gives no trial outcome. Physical reconstruction with a child is pending.

## 🔬 Checked science

- Two switches can select between two paths to control the same lamp. Changing either switch makes or breaks the loop in the straight-line version shown here.[^stairs-loop]
- Current cannot pass a break in the circuit, so the bulb is dark.[^circuit-break]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Two-condition paper lock*. Set the suggested age to 7–12 instead of 9–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Two switches on the stairs* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Stair light* and revise the trial instructions.
- **v1.0** — Introduce *Stair light* as a Czech and English activity card with illustrations, a checked 3D model.

[^stairs-loop]: Circuit Design, Yini He and Duoer Zhang, University of California, Santa Barbara Physics Circus, version 2. <https://circus.physics.ucsb.edu/2021/01/04/circuit-design/>. "SW1 connects to the top line. SW2 connects to the bottom line." Fetched 2026-12-20.

[^circuit-break]: Circuit Design, Yini He and Duoer Zhang, University of California, Santa Barbara Physics Circus, version 2. <https://circus.physics.ucsb.edu/2021/01/04/circuit-design/>. "If there is any break in the circuit, the current cannot go." Fetched 2026-12-24.
