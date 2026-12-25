# 🖐️ Mirror Hands

How far from level are your index fingertips when you raise them to one height with your eyes shut? Both hands stay in position together while a partner reads the ruler. [Depth Perception](../depth-perception/README.md) compares one eye with two when guiding straws. Here the child tries matching the positions of their fingers without sight.

## 🧪 Family trial

Seat the child at a clear indoor table. Stand a 15 cm ruler upright in a walnut-sized lump of modelling clay, with the scale facing the helper. Put one stable book about two fingers away from it. Each book is at most 3 cm thick, so a stack of three stays within 9 cm and both fingertips remain beside the 15 cm scale. Before the first measurement the child stars the row where they expect the biggest difference. Both index fingers point down at a slope and the arms rise away from the ruler. With eyes closed, the child rests one fingertip on the edge of the book and holds the other in the air on the far side of the ruler at the same height. Neither fingertip touches the ruler or the other hand. Keep the fingertips in the plane of the ruler. The helper, who can be a friend, reads the lowest point of each tip at eye level in millimetres. The child subtracts the smaller reading from the larger and writes the difference in the table.

Lower both hands between attempts. Repeat with eyes open at the same stack height. Then measure two and three stacked books the same way. Compare within each pair because book height also changes. The oldest challenge moves the book to the other side of the ruler, so the other hand rests. Closed eyes always come first in the main activity, so practice or remembering the motion can influence the comparison. The child sits upright and never leans over the standing ruler. Stop if the arms ache.

The opening shows two level fingertips. This is the task, not a result.

Reused books, ruler and pencil have no additional purchase cost. Budget estimate for one lump of clay and one print is CZK 5–20. A basic 15 cm ruler and pencil are estimated at CZK 25–70 together if needed.

## 📐 Geometry

The [model](scripts/mirrored_hands.py) used a stack of three 2.4 cm books, a 15 cm ruler and a clay stand of 4 × 3.5 × 1.2 cm. With one, two and three books, the evaluated meshes placed the supported fingertip at 2.40, 4.80 and 7.20 cm. At each height the model checked an exact match and a free fingertip 1.00 cm lower. Both tips were above the clay and inside the readable range. The closest clearance from either finger to the ruler was 1.71 cm. The two-book setup with level fingertips appears in the render. The [measurement drawing](drawings/heights.svg) shows an example difference of 28 mm with three books.

## 💡 Position sense

Signals from areas including the muscles and skin provide information about the positions of body parts even without vision. The simultaneous, two-hand comparison borrows the idea of two-limb position matching from research. The household version measures the height difference between fingertips and has touch cues at the supported fingertip. A static model checks whether the setup can be illustrated at the chosen dimensions. Actual matching results, practical measurement accuracy and child usability require family trials. [Reassessment of the role of joint receptors in human position sense](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082099/)

## 🔬 Checked science

- With your eyes shut you still know roughly where your arm is.[^1]
- The main sensors for this are in the muscles (muscle spindles).[^2] The card says "muscles and skin" as a simple summary: the source ranks the muscle sensors first and says the case for skin sensors is weaker for position.
- Skin receptors take part too, but the source says the evidence for their part in position sense is less strong than for movement sense.[^3]
- Putting an arm into a sleeve behind your back is an everyday case of position sense without sight. The chapter reading uses the same case. Simplified: the source gives the sense, not the sleeve.[^1]
- Matching one arm to the other without looking is a standard way to measure position sense.[^4] The source adds that there is no agreed best method, so the home version is a game, not a test.

## 📝 Changelog

- **v3.1** — Clarify the supplies and steps 1 and 4. Correct the English wording of the challenges.
- **v3.0** — Add a simpler start and a link to *Floating arms*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Mirror Hands* and revise the trial instructions.
- **v1.1** — Replace the proprioception references with checked sources and add science notes.
- **v1.0** — Introduce *Mirror Hands* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: A reassessment of the role of joint receptors in human position sense, Experimental Brain Research 2023, U. Proske, PubMed Central, National Institutes of Health. <https://pmc.ncbi.nlm.nih.gov/articles/PMC10082099/>. "Yet if I close my eyes, I can envisage its position and if this is tested in an experiment, my imagined position is quite accurate" Fetched 2026-12-15.

[^2]: A reassessment of the role of joint receptors in human position sense, Experimental Brain Research 2023, U. Proske, PubMed Central, National Institutes of Health. <https://pmc.ncbi.nlm.nih.gov/articles/PMC10082099/>. "the principal position sensor is now believed to be the muscle spindle" Fetched 2026-12-15.

[^3]: A reassessment of the role of joint receptors in human position sense, Experimental Brain Research 2023, U. Proske, PubMed Central, National Institutes of Health. <https://pmc.ncbi.nlm.nih.gov/articles/PMC10082099/>. "evidence for their contribution to position sense is less strong" Fetched 2026-12-15.

[^4]: A reassessment of the role of joint receptors in human position sense, Experimental Brain Research 2023, U. Proske, PubMed Central, National Institutes of Health. <https://pmc.ncbi.nlm.nih.gov/articles/PMC10082099/>. "there are three classes of measurement; two-arm position matching, one-arm pointing and one-arm position reproduction" Fetched 2026-12-15.
