# 🤖 Program drum

Ages 8–12 with an adult, about 60 minutes. In what order will the robot raise arm A and arm B when the drum turns once? The child tapes straw bumps onto a paper grid wrapped round a cardboard roll, predicts the order, turns the knob once and writes down which arm rose first. Moving the bumps rewrites the program while the drum, the levers and the turning direction stay the same.

The [cam dancer](../cam-dancer/README.md) also turns a shaft under a follower, but there the shape of one fixed cam sets how the dancer moves. Here every bump has the same shape and the child changes only where the bumps sit, so the question is the order of events across two outputs. The drum is a stored sequence that the child can rewrite, read back and compare with a prediction.

## 🧪 Family trial

Work at a table. Provide an open box about 15 × 10 × 10 cm, a cardboard toilet roll core about 4.5 cm across and 10 cm long, one 20 cm skewer, three drinking straws, some cardboard, a 14 × 10 cm sheet of paper, masking tape, a ruler, scissors and a marker. An adult needs an awl or a sharp pencil.

1. Trace round the roll twice on cardboard and cut out the circles. An adult pierces their centres so the skewer fits tightly. Tape the circles over the roll ends. Fold the paper in half and in half again across its 14 cm length, then once along its length, to make eight squares. Number the rows 1 to 4 and the columns A and B. Wrap it round the roll with the seam between rows 4 and 1, column A on the left, and tape it.
2. An adult trims the skewer point and pierces both sides of the box 5 cm above the bottom and halfway back. Lay the box with its open side towards the child. Push the skewer through one side, the drum and the other side, then tape the drum to the skewer. Tape a 6 cm cardboard knob with an arrow to the skewer outside the right side and draw a dot on the box above it.
3. Tape a 15 × 9 cm card to the front edge of the roof so its bottom hangs 3.5 cm below the roof. Cut two 1 × 4 cm slots up from its bottom edge, 3 cm left and right of the middle, and draw a face above the box.
4. An adult pierces the back wall 7.5 cm above the bottom, straight behind each slot. Push a whole straw in from behind, over the drum and out through its slot, leaving 1 cm behind the box. Tape paper hands A and B to the front ends.
5. Cut three 2 cm pieces from the third straw. Tape two of them, lying along the drum, into the middle of the squares of program 1. Write a guess. Set the knob arrow at the dot and turn once round so the top of the drum moves towards the child. Write the order of the arms. Retape the bumps for programs 2 and 3 and repeat from the dot.

Keep the box, the drum, the start position and the turning direction the same. Change only the bump positions. If an arm rises twice or not at all, check that the bump lies in the middle of its square and that the straw rests on the drum.

**Why the order changes.** A bump lifts a straw lever only while it passes under that straw. The levers pivot in the back wall and fall back onto the drum by their own weight, so each bump produces one separate lift. The order in which the bumps reach the top of the drum is therefore the order in which the arms rise. A music box uses the same idea: pins on a turning cylinder pluck the comb in the order they are set. The card states the cause, not the result.

**Sources and adaptation.** The flat-faced follower and its contact geometry follow standard cam design as described in R. L. Norton, *Design of Machinery* (McGraw-Hill), chapter on cam design. The idea of a programmable drum with movable pegs follows Hero of Alexandria's self-moving cart, described by N. Sharkey in "A programmable robot from 60 AD", *New Scientist* (2007). Neither source was fetched for this draft; the lab design, dimensions and checks are original.

**Safety.** Only the adult uses the awl and trims the skewer point; keep fingers away from the point while pushing it through. Straw pieces are small parts, so keep them away from children under three. Hold the box with one hand while turning the knob.

**Estimated budget.** About CZK 0–20. The box, roll, cardboard, paper and straws are reused or household items, and masking tape is the only likely purchase. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/program_drum.py) reads [centimetres](dimensions.yaml). Running `make model program-drum` measured the following. The drum ends stand 2.00 cm from each side wall. A bump at the bottom of the turn stays 1.60 cm above the floor and 1.60 cm from the back wall, even on a 4.8 cm roll. A bump on one track stays 3.00 cm from the other straw, allowing for the slot play.

| Roll diameter (cm) | Hand rise (cm) | Straw in slot, low–high (cm above table) | Gap under roof (cm) | Hand left up between neighbouring rows (cm) | Program order |
| ------------------ | -------------- | ---------------------------------------- | ------------------- | ------------------------------------------- | ------------- |
| 4.2                | 2.84           | 7.05–9.23                                | 1.17                | 0.00                                        | A B, B A, AB  |
| 4.5                | 2.89           | 7.35–9.58                                | 1.00                | 0.00                                        | A B, B A, AB  |
| 4.8                | 2.94           | 7.67–9.93                                | 0.82                | 0.00                                        | A B, B A, AB  |

The slots run from 6.5 to 10.5 cm above the table, so the straw stays in its slot for every roll in the range. The sweep turns the drum in half-degree steps and finds the lowest straw angle that clears the drum and the 0.7 cm straw bumps. Bumps in neighbouring rows of the same track let the lever fall back fully onto the drum between them. The estimated mass of 55 g has its centre 0.17 cm across and 0.14 cm in front of the box centre, well inside the footprint.

The checks establish static fit and the geometric order of the lifts. Friction between the bump and the straw, the stiffness of tape and card, the play of hand-made holes, how often masking tape can be restuck and the timing when a bump sits off the middle of its square need a physical trial. A bump 0.5 cm off centre shifts its lift by about 13 degrees of turn, so in program 3 a child may see one arm start a moment before the other. No motion simulation or family results are recorded.

## 🔬 Checked science

- A pin on a turning cylinder acts on its lever when it passes, so the levers move in the order the pins are set.[^1] The exhibit moves hammers that strike bells, while the card lifts straw arms, so the straw lever is a simplified copy of the same idea.
- A music-box cylinder studded with pins plucks the teeth of a steel comb as it turns, the same drum-and-pins idea as the card.[^2] In a real box the length of each tooth also sets the note, while the card compares only the order of two arms.
- Small straw pieces are a choking hazard for children under 3, so they stay out of reach of toddlers.[^3]

## 📝 Changelog

- **v1.0** — Introduce *Program drum* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: You Are the Composer, exhibition guide, Fuji Nagoya Science Museum (Nagoya City Science Museum). <https://www.ncsm.city.nagoya.jp/cgi-bin/en/exhibition_guide/exhibit.cgi?id=S217&key=M&keyword=music+box>. "Depending upon the cylinder rotation, they hit the bells in turn, and music is played." Fetched 2026-12-15.

[^2]: The Music Box Man, University of Delaware Messenger. <https://www1.udel.edu/PR/Messenger/00/2/music.html>. "The cylinder is studded with tiny pins and, as it rotates, the pins slap the teeth of the comb, causing a vibration that disperses music." Fetched 2026-12-15.

[^3]: Small Parts Ban and Choking Hazard Labeling, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products>. "Children’s products that are intended for use by children under 3 that present a choking, aspiration, or ingestion hazard" Fetched 2026-12-15.
