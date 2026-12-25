# 🌱 Model root network

Does a buried fan of yarn change how much sand washes down a slope? Compare two bare surfaces. The variable is the reinforcement underneath. The [river model](../river-model/README.md) instead follows where a stream cuts into a bend.

## 🥄 Family trial

1. On a level indoor table, turn a short side of both trays towards you. Measure 10 cm from the back rim along each long wall and fold a short strip of tape over the rim there. Mix the clean, damp play sand first so both portions start equally moist. Measure 200 ml per tray without packing. Shape two equal slopes running from 4 cm at the back wall to zero at the tape. Leave the front halves clear. Rinse the cup.
2. On the right, fan five 7 cm strands of woolly yarn downhill from a tight group just below the crest, as in the opening view. Press each strand just below the sand with a finger. Smooth both slopes with the same light pressure. Put a cross in the table by the heading of the slope expected to lose more sand.
3. With an adult at the table, rest the spout on the middle of the back rim. This fixes the same height and spot for every pour. Pour 50 ml of water during a slow count of five, then do the same on the other slope. Start the timer and wait 1 minute. Scoop out only the sand in front of the tape. Let excess water drain off the spoon. Record level teaspoons for each tray, including zero and estimated fractions.
4. Leave the slopes and the water in place and repeat the paired pours twice. The rows follow successive changes to the same slopes. Write the column totals below the table and compare them with the prediction. For the challenge, start again with two fresh slopes, one with ten strands and one without yarn.

A teaspoon is a rough volume measure. Packing, retained water and a slightly different pour can change the counts. Yarn may catch grains, absorb water or divert flow. A tie or more sand on the yarn side is worth recording. No family results are available yet.

## 📐 Geometry

The [model](scripts/root_network.py) reads [centimetres](dimensions.yaml). The Blender fit check measured two 10 cm wide triangular wedges, each rising 4 cm over 10 cm, with a volume of 200 ml and a 100 cm² collection area in front. Three 50 ml pours would fill that area to 1.5 cm if all the water stayed there, below the 5 cm rim. The model checked both five and ten lengths of 7 cm yarn, 0.22 cm thick. Minimum sand cover measured 0.169 cm in each case. It also checked that the tape marks sit at the middle of the long walls, level with the foot of the slope.

The opening shows the five strands before pressing and the yellow tape marks. The side view shows grains caught along a buried strand and sand that settled in front. It illustrates a possible outcome, not a result. The geometry ignores the small volume displaced by yarn. It cannot predict erosion, test the suggested 40 minutes or verify the task with children.

## 🧑 Preparation and evidence

- Use two clean, matching food tubs with a flat base, a measuring cup, a ruler, scissors, tape and a teaspoon. Estimated consumables cost CZK 0–50 using leftover play sand, yarn scraps and tap water. Borrow or reuse the tools. No purchase prices or family expenses were measured.
- A child can cut the yarn and tape, shape the slopes, pour 50 ml and count the spoons. An adult should help pour water throughout. Stop and dry spills immediately. Use clean, damp play sand and stop if it gives off dust. Wash hands together after handling the sand. Collect sand and yarn separately from the water and keep solids out of drains. See the [family water guidance](../../guide/langs/en.md).

Invite a friend to predict which collection area will catch more sand. Reset for a new comparison with two newly shaped slopes. The tray dimensions, yarn pattern and pour schedule are design choices for this activity.

## 🔬 Checked science

- Roots bind soil together. Moving water can carry the loose particles away. The buried yarn represents only the root network, and the test checks whether it catches grains.[^roots]
- Wash hands after play sand contact.[^sand]

## 📝 Changelog

- **v3.1** — Clarify steps 2 and 4 and building steps 4 and 6.
- **v3.0** — Add a simpler start and a link to *Retaining wall*. Set the time to 40 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Model root network* and revise the trial instructions.
- **v1.1** — Match the sand slopes and water pours and collect settled sand after equal waiting times.
- **v1.0** — Replace inaccessible sources for *Model root network* and update the supporting notes.
- **v1.0** — Introduce *Model root network* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^roots]: Preventing Erosion, University of Delaware Cooperative Extension. <https://www.udel.edu/academics/colleges/canr/cooperative-extension/fact-sheets/preventing-erosion/>. "Plant roots keep soil bound together, and leaves shield the ground from the eroding splash of raindrops." Fetched 2026-12-20.

[^sand]: Outdoor Sandbox Safety, York Region Public Health. <https://www.york.ca/resource/outdoor-sandbox-safety-fact-sheet>. "Ensure children wash their hands thoroughly after playing in the sandbox." Fetched 2026-12-20.
