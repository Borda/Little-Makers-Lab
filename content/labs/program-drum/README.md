# 🤖 Program drum

Ages 10–12, about 90 minutes. How will straw pieces on the drum change the robot's greeting? The child tapes straw bumps onto a paper grid wrapped round a cardboard roll, predicts the order of the arms, turns the knob once and writes down which arm rose first. Moving the bumps rewrites the program while the drum, the levers and the turning direction stay the same.

The [cam dancer](../cam-dancer/README.md) also turns a shaft under a follower, but there the shape of one fixed cam sets how the dancer moves. Here every bump has the same shape and the child changes only where the bumps sit, so the question is the order of events across two outputs. The drum is a stored sequence that the child can rewrite, read back and compare with a prediction. The trail goes on to the [dance loop](../dance-loop/README.md).

## 🧪 Family trial

Work at a table. An adult prepares a box about 15 × 10 × 10 cm without flaps and without one 15 × 10 cm wall, and a 20 cm skewer without its point. The child needs a toilet roll core 10 cm long and about 45 mm across, three straight straws 20 cm long and 7 mm wide, thin A4 card such as a cereal box, two sheets of A4 paper, masking tape, a ruler, scissors, a pencil and a marker. The fourteen pictures carry the build.

1. **Parts.** The child cuts two discs, a 5 × 5 cm knob and a 15 × 9 cm head with two slots from thin card. Folding each disc twice finds its centre and two diagonals find the centre of the knob. The child marks the box, then an adult makes all seven holes in one go: 3 mm in the discs and knob, 5 mm in the sides and 9 mm in the back.
2. **Drum.** The 14 × 10 cm program sheet has eight fields, A1 to B4. It reads the same way on paper, in the program charts, in the egg box and on the drum in the box, with row 1 at the top. The top of the drum turns away from the child, so row 1 reaches the straws first.
3. **Axle and knob.** The drum is taped to the skewer. A tape flag 5 mm outside one wall and the knob 5 mm outside the other keep the drum from sliding out of line. At the start the seam is on top and the knob arrow points at the dot. Seen from the knob, the turn is clockwise.
4. **Head and arms.** The tops of the slots are level with the roof. Each straw goes in from the front with its hand already taped on. One tape flag inside and one outside the back wall stop it from sliding while the drum turns.
5. **Test.** Program 1 is A1 and B3, program 2 is B2 and A3, program 3 is A2 and B2. The child writes three guesses before the first turn and returns the arrow to the dot before each run. The challenge adds the third bump to program 1.

Keep the box, the drum, the start position and the turning direction the same. Change only the bump positions. If an arm rises twice or not at all, check that the bump lies in the middle of its field and that the straw rests on the drum.

**Time.** Cutting and marking take about 25 minutes, the holes 10, the drum, axle and knob 20, the head and arms 15, the first program 5 and the three tests 15. These are estimates.

**Why the order changes.** A bump lifts a straw lever only while it passes under that straw. The levers pivot in the back wall and fall back onto the drum by their own weight, so each bump produces one separate lift. The order in which the bumps reach the top of the drum is therefore the order in which the arms rise.

**The opening.** The cover and the render show bumps at B1 and A2, a program that the card never tests, so they give no result away.

**Safety.** Only the adult uses the awl and cuts off the skewer point. Straw pieces are small parts, so keep them away from children under three. Hold the box with one hand while turning the knob.

**Estimated budget.** About CZK 0–20. The box, roll, card, paper and straws are reused or household items, and masking tape is the only likely purchase. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/program_drum.py) reads [centimetres](dimensions.yaml). Running `make model program-drum` measured the following. The drum ends stand 2.15 cm from each side wall. A bump at the bottom of the turn stays 1.10 cm above the floor and 1.60 cm from the back wall, even on a 4.8 cm roll. A bump on one track stays 3.00 cm from the other straw, allowing for the slot play. The corners of the square knob clear the table by 0.96 cm.

| Roll diameter (cm) | Hand rise (cm) | Straw in slot, low–high (cm above table) | Gap under roof (cm) | Hand left up between neighbouring rows (cm) | Program order |
| ------------------ | -------------- | ---------------------------------------- | ------------------- | ------------------------------------------- | ------------- |
| 4.2                | 2.84           | 6.55–8.73                                | 0.96                | 0.00                                        | A B, B A, AB  |
| 4.5                | 2.89           | 6.85–9.08                                | 0.62                | 0.00                                        | A B, B A, AB  |
| 4.8                | 2.94           | 7.17–9.43                                | 0.26                | 0.00                                        | A B, B A, AB  |

The slots run from 6 to 10 cm above the table, so the straw stays in its slot for every roll in the range. The gap under the roof is measured at the front edge, where the lifted straw comes closest. The sweep turns the drum in half-degree steps and finds the lowest straw angle that clears the drum and the 0.7 cm straw bumps. Bumps in neighbouring rows of the same track let the lever fall back fully onto the drum between them. The estimated mass of 55 g has its centre 0.14 cm across and 0.14 cm in front of the box centre, well inside the footprint.

The checks establish static fit and the geometric order of the lifts. The model leaves out the tape and its flags. Friction between the bump and the straw, the stiffness of tape and card, the play of hand-made holes, how often masking tape can be restuck and the timing when a bump sits off the middle of its field need a physical trial. A bump 0.5 cm off centre shifts its lift by about 13 degrees of turn, so in program 3 a child may see one arm start a moment before the other. No motion simulation or family results are recorded.

## 🥚 Egg-box program

An optional printable page, *Program v krabičce od vajec* (*Egg-box program*), turns the program into a game for two. A friend sets two paper balls in rows 1 to 4 of a clean 10-egg box and parks the third in row 5. The child tapes a bump into the same drum field for each ball, predicts the order of the arms and turns the knob once. The box keeps the whole program in view while half of the drum is hidden. The page holds a full-size 4 cm circle for sizing the balls and the 5 × 5 cm calibration square, so it must print at 100 %.

The arms read the program only after it is copied onto the drum. A cup on the roll would stand 3 cm out, while the box floor leaves 1.80 cm under the largest roll.

The [model](scripts/program_drum.py) builds the box for the narrowest and widest cups with the smallest and largest balls, places program 3 and the parked ball, measures them and hides them from the render.

| Cup width (cm) | Ball (cm) | Ball held by | Ball above the rim (cm) | Gap between balls in one row (cm) |
| -------------- | --------- | ------------ | ----------------------- | --------------------------------- |
| 4              | 3.7       | wall         | 1.42                    | 0.80                              |
| 4              | 4.3       | rim          | 2.94                    | 0.20                              |
| 5              | 3.7       | floor        | 0.70                    | 1.80                              |
| 5              | 4.3       | floor        | 1.30                    | 1.20                              |

The 4–5 cm cups, the 3 cm depth, the 0.7 cm narrowing to the floor and the 0.5 cm ridge between cups are design assumptions, not measurements of local boxes. Boxes with tall posts between the cups are not covered. Print, physical, picture-sequence and child trials of the page are pending.

## 🔬 Checked science

- A pin on a turning cylinder acts on its lever when it passes, so the levers move in the order the pins are set.[^1] The exhibit moves hammers that strike bells, while the card lifts straw arms, so the straw lever is a simplified copy of the same idea.
- A music-box cylinder studded with pins plucks the teeth of a steel comb as it turns, the same drum-and-pins idea as the card.[^2] The card compares only the order of two arms.
- Small straw pieces are a choking hazard for children under 3, so they stay out of reach of toddlers.[^3]

## 📝 Changelog

- **v5.0** — Add a simpler start and a link to *Dance loop cards*. Set the suggested age to 10–12 instead of 8–12. Set the time to 90 minutes instead of 60. Redraw the illustrations in the shared style. Rearrange the picture guide into 14 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v4.0** — Expand the drum build to sixteen steps covering the follower, hand movements and two programs.
- **v3.0** — Add family play and discovery tasks to *Program drum* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Egg-box program*, with numbered pictures, adult marks and a print-size check, and update the supply list, update the adult help.
- **v1.0** — Introduce *Program drum* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: You Are the Composer, exhibition guide, Fuji Nagoya Science Museum (Nagoya City Science Museum). <https://www.ncsm.city.nagoya.jp/cgi-bin/en/exhibition_guide/exhibit.cgi?id=S217&key=M&keyword=music+box>. "Depending upon the cylinder rotation, they hit the bells in turn, and music is played." Fetched 2026-12-15.

[^2]: The Music Box Man, University of Delaware Messenger. <https://www1.udel.edu/PR/Messenger/00/2/music.html>. "The cylinder is studded with tiny pins and, as it rotates, the pins slap the teeth of the comb, causing a vibration that disperses music." Fetched 2026-12-15.

[^3]: Small Parts Ban and Choking Hazard Labeling, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products>. "Children’s products that are intended for use by children under 3 that present a choking, aspiration, or ingestion hazard" Fetched 2026-12-15.
