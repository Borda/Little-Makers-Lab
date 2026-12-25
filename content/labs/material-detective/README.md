# 🔎 Material detective

Ages 4–12 with an adult, about 30 minutes. How many of six things from home bend, let light through or soak up a drop? The child tests six equal strips three ways, counts the results in a table and sorts the strips into three boxes by the job they suit: window, towel or raincoat. The labs [towel absorption](../towel-absorption/README.md) and [waxed paper](../waxed-paper/README.md) also use a drop of water, but they compare how much one kind of material soaks up. Here the water test is one of three quick checks, and the outcome is choosing a material for a job. [Translucent window](../translucent-window/README.md) asks how far behind one baking-paper window a picture stays sharp; here light is a yes-or-no check on six materials.

## 🧪 Family trial

Use a kitchen table in a dim corner. Provide six strips of 5 × 12 cm cut from household items: kitchen foil, a plastic bag, cotton cloth, a paper tissue, thin card and clear plastic from a drink bottle. Provide a torch (a phone torch also works), a dropper, a saucer, a cup of water, a sheet of white paper of 15 × 20 cm, a pencil and three shoeboxes. Three sheets of paper can replace the boxes. The adult needs scissors, a ruler and a marker: they cut the strips, take the bottle strip along the height of the bottle, round the corners, draw a line 8 cm from one end of every strip and pour the water. The line lets a child who cannot measure yet set the same overhang every time.

1. Lay the six strips in a row. The child guesses in the table how many strips pass each test: bends, lets light through, soaks up a drop. For each strip that passes a test, the child draws a mark in the table.
2. Bend: lay the line on the table edge, so that 4 cm rest on the table and 8 cm reach over the edge. Press the shorter end down. Look at the longer end: does it hang down or stick out? Do all six strips.
3. Light: stand the torch with its light up, cover the lens completely with a strip and hold it in place. Hold white paper a little above the strip with both hands and look only at the paper for a bright patch. The paper stays between the eyes and the light. Never look into the torch. Do all six strips.
4. Drop: lay a strip on the saucer and put one drop from a dropper held 2 cm above it. Lay the bottle strip curved like a bowl, or the drop runs off. Count slowly to 10. The drop has either vanished into the strip or stays on top. Dry the saucer between strips.
5. Count the marks for each test and compare with the guesses. The child draws a window, a towel and a raincoat on the boxes and sorts the strips. A strip that suits two boxes goes into the better one; a strip that suits none stays out. The child says why. Reset by emptying the boxes and drying the saucer.

Keep the strip size, the 8 cm overhang, the torch, the height of the paper, the drop and the count to 10 the same for every strip. The only change is the material. Repeat a test if a strip slipped or a drop was bigger than the others.

**Why it behaves so.** Water soaks into a strip when it finds gaps between fibres or pores, as in a tissue or cotton. Smooth plastic and foil have none, so a drop stays on top. Light passes through a strip only if the strip does not stop it: clear plastic does, foil and card do not. Thin soft strips such as foil, a bag or a tissue hang down over an edge, while thick stiff strips such as card stay out straight. The card states causes for soaking and light and leaves out the cause of bending to save space. An 8 cm overhang replaced 5 cm, because thin foil may droop only a little at 5 cm and leave the child without a clear answer.

**Choosing the job.** A window must let light in and stay put, so it needs a material that is clear. A towel must take water in. A raincoat must keep water out. Many things suit more than one job. Which job is better for a strip is a decision for the child, not a measured result. See [Gordon](#-sources) and [Miodownik](#-sources) for the idea of choosing materials by property.

**Safety.** Water strongly recommends adult help even at a table. An adult cuts the strips, because bottle plastic and card can have sharp edges, and rounds all corners. Do not shine the torch into anyone's eyes. Keep small pieces and foil scraps from children under 3. No fire.

**Estimated budget.** About CZK 0 to 30: all strips come from household scraps, and a dropper can come from a medicine bottle. Borrow the torch, saucer, cup, pencil and shoeboxes. This is a planning estimate with no price survey.

## 📐 Geometry

The [model](scripts/material_detective.py) reads [centimetres](dimensions.yaml). Running `make model material-detective` measured:

| Check                         | Result                                                             |
| ----------------------------- | ------------------------------------------------------------------ |
| Six equal strips              | 5 × 12 cm each, 7 cm pitch in the row                              |
| Bend test                     | 8 cm over the edge, 4 cm resting on the table                      |
| Torch lens under a 5 cm strip | lens 3.5 cm, margin 0.75 cm each side                              |
| Drop test                     | dropper tip 2 cm above the strip, strip lies inside a 15 cm saucer |
| Shoeboxes                     | 24 × 14 × 9 cm each, inner depth 13 cm holds a 12 cm strip         |

The checks establish static fit. Stiffness, how far a strip droops, light transmission through the lens, soaking time and the count in each box need a physical trial. No motion or light simulation and no family results are recorded. The 10-second count, the 8 cm overhang and the 2 cm drop height are design choices. The opening shows the strips and tools before the tests, so it gives no result away.

## 📚 Sources

- Gordon, J. E. *The New Science of Strong Materials, or Why You Don't Fall Through the Floor*. Penguin. Adapted: choosing a material by its properties.
- Miodownik, M. *Stuff Matters: The Strange Stories of the Marvellous Materials that Shape Our Man-made World*. Penguin. Adapted: everyday objects as a way into materials.

## 🔬 Checked science

- Water moves through gaps between the fibres of a paper towel.[^1] We test whether cloth and tissue behave similarly. The 10-second count is a design choice.
- Whether a drop stays on top of smooth plastic and foil is a prediction to test. The paper towel demonstration does not cover these materials.
- Light passes only through what does not stop it.[^2] This is a simplified model: a real material can pass, reflect and absorb some light at once, so the card only asks for a yes-or-no check. The card says that light which a strip reflects or absorbs does not reach the paper.

## 📝 Changelog

- **v3.1** — Clarify step 1 and building steps 2 and 4. Correct the English wording of the challenges and the link to the next lab. Redraw the walkthrough and building pictures 2 and 4.
- **v3.0** — Add a simpler start and a link to *Hooks and loops*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Material detective* and revise the trial instructions.
- **v1.1** — Direct the child to observe the ceiling or paper instead of the torch.
- **v1.0** — Replace inaccessible sources for *Material detective* and update the supporting notes.
- **v1.0** — Introduce *Material detective* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Send Water Walking, Ontario Science Centre. <https://www.ontariosciencecentre.ca/science-at-home/diy-science-fun/send-water-walking>. "The gaps act like capillary tubes, pulling the water upwards." Fetched 2026-12-15.

[^2]: Wave Behaviors, NASA Science. <https://science.nasa.gov/ems/03_behaviors/>. "When a light wave encounters an object, they are either transmitted, reflected, absorbed, refracted, polarized, diffracted, or scattered depending on the composition of the object". Fetched 2026-12-15.
