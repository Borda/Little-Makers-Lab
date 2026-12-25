# 🦴 Spine model

Six pieces of reused corrugated cardboard represent vertebrae. Each is a 4 × 4 cm square with a knob 1 cm wide and 1.5 cm high on its top edge, which stands for the spinous process, the bump you can feel in the middle of the back.[^6] Five smaller squares of soft sponge represent the intervertebral discs. A short cord held by two clothes pegs keeps the pieces in order and close together. Discs help the moving part of the spine flex. The cord models the connection between pieces in this tabletop model. The real spine also has muscles, ligaments, joints and a spinal cord.[^4]

## 🧪 Tabletop comparison

Inside, on a clear table, use the same vertebrae, cord and pegs in every trial, always with the knobs up. Compare bare cardboard, one centre insert and five inserts. Clip the pegs right beside the end cards each time. A loose peg lets the bare cards fan open at the far edges and spoils the comparison. Stand the squares on their plain bottom edge and press the end cards with both index fingers at the edge nearer to the child. Stop when the edges meet or the stack goes no further, then sketch the outline from above. The knobs point up, so they meet neither the table nor the pressed edges and the faces that touch keep their 4 × 4 cm size. The row therefore bends to the side, like a person leaning sideways. The inserts change the starting length of the stack as well as the space between neighbouring pieces. The model demonstrates the combined effect of spaces along a chain and leaves force, range of motion and the exact way different discs deform for other experiments.

Each foam piece has a 1 cm slit from the middle of one side to its centre. The child sets it astride the cord, slit down, and never has to rethread the cards. The child draws the squares with their diagonals on one 12 × 8 cm rectangle and adds three knobs along its top and three along its bottom edge, so the adult cuts and pierces once. The knobs add about 5 minutes of marking and cutting. A child who cuts the foam alone still needs an adult nearby.

Reuse cardboard and clean foam. Estimated cost of portions used is CZK 0–50. Existing supplies cover a short cord, two clothes pegs and modelling clay. Reuse a pencil, ruler and round-tipped scissors. Estimate CZK 150 or less to replace the reusable tools. Place parts on modelling clay to make the holes with a pencil, supervise cutting and stop if a hole tears. Keep the cord and small foam pieces away from toddlers.[^5]

## 📐 Geometry

The [model](scripts/spine_model.py) measures the punched meshes for all three straight starting stacks specified in [dimensions](dimensions.yaml). The checked stack lengths are 1.80 cm (bare), 2.60 cm (centre insert) and 5.80 cm (all five). The marking takes 12 × 11 cm with the knobs and fits the listed 14 × 13 cm piece. Each knob stands 1.50 cm from both upright edges of its square. Each bore leaves at least 0.119 cm of radial clearance around the cord. With one peg 5 cm from the cord end, 6.20 cm of the 18 cm cord stays free beyond five inserts and both pegs, enough to open a gap for an insert. The render shows all five inserts, a peg at each end and visible cord. The model leaves out the foam slit, which is closed in use. The mesh checks describe the initial assembly. Bending, foam compression, the strength of the knobs across the corrugation and the child's test remain for physical verification.

## 🧻 Toilet-roll spine

An optional printable page, *Páteř z ruliček* (*Toilet-roll spine*), rebuilds the six vertebrae as closed drums that look and bend more like a backbone. It holds a full-size 16 × 2 cm marking band, the 5 × 5 cm calibration square and eight pictures.

1. The child wraps the band round a roll, draws along its top edge, moves the band up to the line and repeats until each of two rolls has three rings.
2. An adult cuts the six 2 cm rings.
3. The child traces a ring twelve times on a cereal box and cuts out the circles.
4. The child folds each circle in half twice to find the centre. An adult pierces the centres with a pencil on modelling clay.
5. The child clips a peg on a 30 cm cord and threads a circle, a ring and a circle for each vertebra.
6. Two strips of tape across the ring close each drum.
7. The slit foam from the card clips onto the cord between two drums.
8. A second peg closes the row, and both index fingers press the end drums as on the card.

Unclipping the foam resets the test. No hot glue, sharp points or new small parts are used.

The [model](scripts/spine_model.py) threads the drums and inserts in all three straight starting stacks for the narrowest and widest roll and removes them before the opening render.

| Check                                                     | Roll 4 cm across      | Roll 5 cm across      |
| --------------------------------------------------------- | --------------------- | --------------------- |
| Straight stack: no foam / centre / every gap (cm)         | 12.60 / 13.40 / 16.60 | 12.60 / 13.40 / 16.60 |
| Marking band overlap after one turn (cm)                  | 3.43                  | 0.29                  |
| Lid left beyond a foam corner turned on the cord (cm)     | 0.59                  | 1.09                  |
| Tilt per joint until the inner rims touch, rigid foam (°) | 53.1                  | 32.2                  |

Each 10 cm roll gives up to five 2 cm rings, so two rolls give the six rings. Each drum is a 2 cm ring between two 0.05 cm lids. The lid holes keep the same 0.119 cm radial clearance round the cord as the card squares. With 3 cm of cord for the peg and tail at each end, the 30 cm cord leaves 7.40 cm beyond the five-insert stack, more than the 2 cm needed to slide two drums apart and clip in an insert. With rigid foam, the 4 cm card squares and the 4 cm drums reach rim contact at the same tilt, and a wider drum reaches it sooner.

The 10 cm roll length and the 4–5 cm diameter are design assumptions, not measurements of local rolls. The tilt is idealised geometry: real foam squashes, and the model makes no prediction about the bend the child will see. The drums rest on their round sides, and only a physical trial can show whether the row stays put on a flat table during the bend. Tape thickness is ignored. Bottle caps are left out because piercing hard plastic needs an awl, a drill or heat, which the pencil-on-clay method cannot replace. The rolls and the cereal box are reused, so the longer cord and the tape stay within the cost estimate above. Print, physical, picture-sequence and child trials of the page are pending.

## 🔬 Checked science

- Intervertebral discs are flexible and change shape to allow movements of the spine.[^1] Foam stands in for the disc; a real disc has a tough outer ring and a gel-like centre.
- A disc changes shape as one vertebra rocks forward or back against its neighbour, so many small tilts add up to a big bend.[^2] The sentence supports the rocking of each vertebra; the idea that the small tilts add up along the spine is simple geometry and follows from it.
- The bumps under the skin down the middle of the back are the spinous processes of the vertebrae.[^6] The knob copies their place, not their exact shape.
- Back muscles attach to the vertebrae, so muscles also help move a real spine.[^3] The sentence only shows that muscles attach to vertebrae; the page does not say in these words that they bend the spine.

## 📝 Changelog

- **v5.0** — Give each cardboard vertebra in *Model spine* a knob on its top edge, so the row looks like a spine. Mark the knobs along the outer edges of the same rectangle and use a 14 × 13 cm piece. Compare the bend with leaning sideways. Redraw the affected pictures. Set the time to 25–50 minutes.
- **v4.0** — Add a simpler start and a link to *Jaw in motion*. Redraw the illustrations in the shared style. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Model spine* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll spine*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources on discs and vertebral tilt, and reword the foam-insert steps.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Model spine* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^6]: 7.3 The Vertebral Column, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column>. "The vertebral spines can easily be felt as a series of bumps just under the skin down the middle of the back." Fetched 2026-12-25.

[^4]: Spinal fusion - series—Normal anatomy, MedlinePlus Medical Encyclopedia. <https://medlineplus.gov/ency/presentations/100121_1.htm>. "act as cushions between vertebrae, and absorb energy while the spinal column flexes, extends, and twists" Fetched 2026-12-24.

[^5]: Baby and toddler safety, NHS. <https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/>. "Keep small objects, such as buttons, coins and small toy parts, out of your baby's reach." Fetched 2026-12-24.

[^1]: 7.3 The Vertebral Column, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column>. "Intervertebral discs are also flexible and can change shape to allow for movements of the vertebral column." Fetched 2026-12-15.

[^2]: 7.3 The Vertebral Column, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column>. "allows the intervertebral disc to change shape as one vertebra rocks side to side or forward and back" Fetched 2026-12-15.

[^3]: 7.3 The Vertebral Column, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column>. "The transverse and spinous processes serve as important muscle attachment sites." Fetched 2026-12-15.
