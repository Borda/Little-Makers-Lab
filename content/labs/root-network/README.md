# 🌱 Model root network

Does a buried fan of yarn change how much sand washes down a slope? Compare two bare surfaces. The variable is the reinforcement underneath. The [river model](../river-model/README.md) instead follows where a stream cuts into a bend.

## 🥄 Family trial

1. On a level indoor table, use two matching trays with flat bases. Measure the internal dimensions. Mix the clean, damp play sand first so both portions start equally moist. Measure 200 ml per tray without packing. Make two equal slopes running from 4 cm at the back to zero halfway along each tray. Leave the front halves clear.
2. On the right, fan five 7 cm yarn scraps downhill from a tight group at the crest, as in the opening view. Press the strands just below the sand. Smooth both slopes with the same light pressure. Predict which tray will collect more sand, allowing a tie.
3. With an adult, pour 50 ml of water on each slope over five seconds. Use the same cup, height and spot at the centre of each crest. Let grains settle for the same time. Scoop out only the sand in front of the midpoint. Let excess water drain off the spoon. Record level teaspoons for each tray, including zero and estimated fractions.
4. Keep the slopes in place and repeat the paired pours twice. The rows follow successive changes to the same slopes. Compare column totals with the prediction. For the denser fan challenge, start again with two fresh slopes, using ten strands on the right.

A teaspoon is a rough volume measure. Packing, retained water and a slightly different pour can change the counts. Yarn may catch grains, absorb water or divert flow. A tie or more sand on the yarn side is worth recording. No family results are available yet.

## 📐 Geometry

The [model](scripts/root_network.py) reads [centimetres](dimensions.yaml). The Blender fit check measured two 10 cm wide triangular wedges, each rising 4 cm over 10 cm, with a volume of 200 ml and a 100 cm² collection area in front. Three 50 ml pours would fill that area to 1.5 cm if all the water stayed there, below the 5 cm rim. The model checked both five and ten lengths of 7 cm yarn, 0.22 cm thick. Minimum sand cover measured 0.169 cm in each case.

The opening shows the five strands before pressing. The side view shows a buried strand and the collection boundary. The geometry ignores the small volume displaced by yarn. It cannot predict erosion, test the suggested 35 minutes or verify the task with children.

## 🧑 Preparation and evidence

- Use two clean, matching food tubs with a flat base, a measuring cup, a ruler and a teaspoon. Estimated consumables cost CZK 0–50 using leftover play sand, yarn scraps and tap water. Borrow or reuse the tools. No purchase prices or family expenses were measured.
- An adult should help pour water throughout. Stop and dry spills immediately. Use clean, damp play sand and stop if it gives off dust. Wash hands together after handling the sand. Collect sand and yarn separately from the water and keep solids out of drains. See the [family water guidance](../../guide/langs/en.md).

Invite a friend to predict which collection area will catch more sand. Reset for a new comparison with two newly shaped slopes. The tray dimensions, yarn pattern and pour schedule are design choices for this activity.

## 🔬 Checked science

- Roots bind soil together. Moving water can carry the loose particles away. The buried yarn represents only the root network, and the test checks whether it catches grains.[^roots]
- Wash hands after play sand contact.[^sand]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Model root network* and revise the trial instructions.
- **v1.1** — Match the sand slopes and water pours and collect settled sand after equal waiting times.
- **v1.0** — Replace inaccessible sources for *Model root network* and update the supporting notes.
- **v1.0** — Introduce *Model root network* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^roots]: Preventing Erosion, University of Delaware Cooperative Extension. <https://www.udel.edu/academics/colleges/canr/cooperative-extension/fact-sheets/preventing-erosion/>. "Plant roots keep soil bound together, and leaves shield the ground from the eroding splash of raindrops." Fetched 2026-12-20.

[^sand]: Outdoor Sandbox Safety, York Region Public Health. <https://www.york.ca/resource/outdoor-sandbox-safety-fact-sheet>. "Ensure children wash their hands thoroughly after playing in the sandbox." Fetched 2026-12-20.
