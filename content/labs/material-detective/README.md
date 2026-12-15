# 🔎 Material detective

Ages 4–12 with an adult, about 30 minutes. How many of six things from home bend, let light through or soak up a drop? The child tests six equal strips three ways, counts the results in a table and sorts the strips into three boxes by the job they suit: window, towel or raincoat. The labs [towel absorption](../towel-absorption/README.md) and [waxed paper](../waxed-paper/README.md) also use a drop of water, but they compare how much one kind of material soaks up. Here the water test is one of three quick checks, and the outcome is choosing a material for a job. [Translucent window](../translucent-window/README.md) asks how far behind one baking-paper window a picture stays sharp; here light is a yes-or-no check on six materials.

## 🧪 Family trial

Use a kitchen table in a shaded corner. Provide six strips of 5 × 12 cm cut from household items: kitchen foil, a plastic bag, cotton cloth, a paper tissue, thin card and clear plastic from a drink bottle. Provide a torch (a phone torch also works), a dropper, a saucer, a cup of water, a pencil and three shoeboxes labelled window, towel and raincoat. An adult cuts the strips, rounds the corners and pours the water.

1. Lay the six strips in a row. The child guesses in the table how many strips pass each test: bends, lets light through, soaks up a drop.
2. Bend: press a strip to the table with 7 cm on the table and 5 cm over the edge. Look at the free end: does it hang down or stick out? Do all six strips.
3. Light: stand the torch with its light up, cover the lens on all sides with a strip and look from above in a dim corner. Light shows through or it does not. Do all six strips.
4. Drop: lay a strip on the saucer and put one drop from a dropper held 1 cm above it. Count slowly to 10. The drop has either vanished into the strip or stays on top. Dry the saucer between strips.
5. Count how many strips passed each test and compare with the guesses. Sort the strips into the three boxes. A strip that suits two boxes goes into the better one; the child says why. Reset by emptying the boxes and drying the saucer.

Keep the strip size, the 5 cm overhang, the torch, the drop and the count to 10 the same for every strip. The only change is the material. Repeat a test if a strip slipped or a drop was bigger than the others.

**Why it behaves so.** Water soaks into a strip when it finds gaps between fibres or pores, as in a tissue or cotton. Smooth plastic and foil have none, so a drop stays on top. Light passes through a strip only if the strip does not stop it: clear plastic does, foil and card do not. Thin soft strips such as foil, a bag or a tissue hang down over an edge, while thick stiff strips such as card stay out straight. The card states causes for soaking and light and leaves out the cause of bending to save space.

**Choosing the job.** A window must let light in and stay put, so it needs a material that is clear. A towel must take water in. A raincoat must keep water out. Many things suit more than one job. Which job is better for a strip is a decision for the child, not a measured result. See [Gordon](#-sources) and [Miodownik](#-sources) for the idea of choosing materials by property.

**Safety.** Water strongly recommends adult help even at a table. An adult cuts the strips, because bottle plastic and card can have sharp edges, and rounds all corners. Do not shine the torch into anyone's eyes. Keep small pieces and foil scraps from children under 3. No fire.

**Estimated budget.** About CZK 0 to 30: all strips come from household scraps, and a dropper can come from a medicine bottle. Borrow the torch, saucer, cup, pencil and shoeboxes. This is a planning estimate with no price survey.

## 📐 Geometry

The [model](scripts/material_detective.py) reads [centimetres](dimensions.yaml). Running `make model material-detective` measured:

| Check                         | Result                                                             |
| ----------------------------- | ------------------------------------------------------------------ |
| Six equal strips              | 5 × 12 cm each, 5.8 cm pitch in the row                            |
| Bend test                     | 5 cm over the edge, 7 cm resting on the table                      |
| Soft strip hanging at 65°     | tip 4.53 cm below the table top                                    |
| Torch lens under a 5 cm strip | lens 3.5 cm, margin 0.75 cm each side                              |
| Drop test                     | dropper tip 1 cm above the strip, strip lies inside a 15 cm saucer |
| Shoeboxes                     | 24 × 14 × 9 cm each, inner depth 13 cm holds a 12 cm strip         |

The checks establish static fit. Stiffness, how far a strip droops, light transmission through the lens, soaking time and the count in each box need a physical trial. No motion or light simulation and no family results are recorded. The 10-second count and the 5 cm overhang are design choices.

## 📚 Sources

- Gordon, J. E. *The New Science of Strong Materials, or Why You Don't Fall Through the Floor*. Penguin. Adapted: choosing a material by its properties.
- Miodownik, M. *Stuff Matters: The Strange Stories of the Marvellous Materials that Shape Our Man-made World*. Penguin. Adapted: everyday objects as a way into materials.

## 🔬 Checked science

- Water soaks into a porous material such as cloth or tissue by moving into the spaces between its fibres.[^1] The page defines the movement and names cloth and paper-towel fibres, but it does not describe how long a drop takes, so the 10-second count stays a design choice.
- Smooth plastic and foil have no such spaces, so a drop stays on top: unable to verify. The USGS page defines porous materials but says nothing about plastic or foil.
- Light passes only through what does not stop it.[^2] This is a simplified model: a real material can pass, reflect and absorb some light at once, so the card only asks for a yes-or-no check.

## 📝 Changelog

- **v1.0** — Introduce *Material detective* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Capillary Action and Water, U.S. Geological Survey Water Science School. <https://www.usgs.gov/water-science-school/science/capillary-action-and-water>. "It is defined as the movement of water within the spaces of a porous material". Fetched 2026-12-15.

[^2]: Wave Behaviors, NASA Science. <https://science.nasa.gov/ems/03_behaviors/>. "When a light wave encounters an object, they are either transmitted, reflected, absorbed, refracted, polarized, diffracted, or scattered depending on the composition of the object". Fetched 2026-12-15.
