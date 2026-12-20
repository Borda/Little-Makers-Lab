# 🦴 Spine model

Six squares of reused corrugated cardboard represent vertebrae. Five smaller squares of soft sponge represent the intervertebral discs. A short loose cord keeps the pieces in order. Discs help the moving part of the spine flex. The cord models the connection between pieces in this tabletop model. The real spine also has muscles, ligaments, joints and a spinal cord. [MedlinePlus anatomy](https://medlineplus.gov/ency/presentations/100121_1.htm)

## 🧪 Tabletop comparison

Inside, on a clear table, use the same squares and cord in every trial. Compare bare cardboard, one centre insert and five inserts. Start with the layers just touching and the cord slack. Keep the squares on edge and bend gently in the same direction. Stop at the first contact between inside cardboard edges and sketch the outline from above. In the first condition, contact can occur before any bend. The inserts change the starting length of the stack as well as the space between neighbouring pieces. The model demonstrates the combined effect of spaces along a chain and leaves force, range of motion and the exact way different discs deform for other experiments.

Reuse cardboard and clean foam. Estimated cost of portions used is CZK 0–50. Existing supplies cover a short cord and modelling clay. Reuse a pencil, ruler and round-tipped scissors. Estimate CZK 150 or less to replace the reusable tools. Place parts on modelling clay to make the holes with a pencil, supervise cutting and stop if a hole tears. Keep the cord and small foam pieces away from toddlers. [NHS baby and toddler safety](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/)

## 📐 Geometry

The [model](scripts/spine_model.py) measures the punched meshes for all three straight starting stacks specified in [dimensions](dimensions.yaml). The checked stack lengths are 1.80 cm (bare), 2.60 cm (centre insert) and 5.80 cm (all five). Each bore leaves at least 0.119 cm of radial clearance around the cord. The render shows all five inserts, with visible cord at each end. The mesh checks describe the initial assembly. Bending, foam compression and the child's test remain for physical verification.

## 🧻 Toilet-roll spine

An optional printable page, *Páteř z ruliček* (*Toilet-roll spine*), rebuilds the six vertebrae as closed drums that look and bend more like a backbone. It holds a full-size 16 × 2 cm marking band, the 5 × 5 cm calibration square and eight pictures. The child wraps the band round a roll and draws along its edge three times on each of two rolls. An adult cuts the six 2 cm rings. The child traces round a ring twelve times on a cereal box, an adult cuts out the circles and the child folds each one in half twice to find the centre. An adult pierces the centres with a pencil on modelling clay, as on the card. The child knots one end of a 30 cm cord, threads a circle, a ring and a circle for each vertebra and closes each drum with two strips of tape across the ring. A knot at the free end keeps the six drums on the cord. An adult cuts a slit from the edge to the hole in each of the five 2 × 2 cm foam squares from the card, so they clip onto the cord between two drums without rethreading. Picture 7 labels the 2 cm side and shows the same slit square dropping onto the cord between two drums. The test, the stop rule and the sketch from above stay the same as on the card, so the child can compare no foam, one centre insert and foam in every gap. Unclipping the foam resets the test. The third challenge on the card points to the page and keeps the idea of thinner inserts. The adult box adds the roll cutting. Pictures 2, 3, 4 and 7 show the adult symbol beside the scissors or the piercing pencil, and the page hint says an adult cuts and pierces. No hot glue, sharp points or new small parts are used.

The [model](scripts/spine_model.py) threads the drums and inserts in all three straight starting stacks for the narrowest and widest roll and removes them before the opening render.

| Check                                                     | Roll 4 cm across      | Roll 5 cm across      |
| --------------------------------------------------------- | --------------------- | --------------------- |
| Straight stack: no foam / centre / every gap (cm)         | 12.60 / 13.40 / 16.60 | 12.60 / 13.40 / 16.60 |
| Marking band overlap after one turn (cm)                  | 3.43                  | 0.29                  |
| Lid left beyond a foam corner turned on the cord (cm)     | 0.59                  | 1.09                  |
| Tilt per joint until the inner rims touch, rigid foam (°) | 53.1                  | 32.2                  |

Each 10 cm roll gives up to five 2 cm rings, so two rolls give the six rings. Each drum is a 2 cm ring between two 0.05 cm lids. The lid holes keep the same 0.119 cm radial clearance round the cord as the card squares. With 3 cm of cord for each knot, the 30 cm cord leaves 7.40 cm beyond the five-insert stack, more than the 2 cm needed to slide two drums apart and clip in an insert. With rigid foam, the 4 cm card squares and the 4 cm drums reach rim contact at the same tilt, and a wider drum reaches it sooner.

The 10 cm roll length and the 4–5 cm diameter are design assumptions, not measurements of local rolls. The tilt is idealised geometry: real foam squashes, and the model makes no prediction about the bend the child will see. The drums rest on their round sides, and only a physical trial can show whether the row stays put on a flat table during the bend. Tape thickness is ignored. Each knot must be wider than the 0.44 cm pencil hole, so a thin cord may need a double knot. Bottle caps are left out because piercing hard plastic needs an awl, a drill or heat, which the pencil-on-clay method cannot replace. The rolls and the cereal box are reused, so the longer cord and the tape stay within the cost estimate above. Print, physical, picture-sequence and child trials of the page are pending.

## 🔬 Checked science

- Intervertebral discs are flexible and change shape to allow movements of the spine.[^1] Foam stands in for the disc; a real disc has a tough outer ring and a gel-like centre.
- A disc changes shape as one vertebra rocks forward or back against its neighbour, so many small tilts add up to a big bend.[^2] The sentence supports the rocking of each vertebra; the idea that the small tilts add up along the spine is simple geometry and follows from it.
- Back muscles attach to the vertebrae, so muscles also help move a real spine.[^3] The sentence only shows that muscles attach to vertebrae; the page does not say in these words that they bend the spine.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Model spine* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll spine*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources on discs and vertebral tilt, and reword the foam-insert steps.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Model spine* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 7.3 The Vertebral Column, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column>. "Intervertebral discs are also flexible and can change shape to allow for movements of the vertebral column." Fetched 2026-12-15.

[^2]: 7.3 The Vertebral Column, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column>. "allows the intervertebral disc to change shape as one vertebra rocks side to side or forward and back" Fetched 2026-12-15.

[^3]: 7.3 The Vertebral Column, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column>. "The transverse and spinous processes serve as important muscle attachment sites." Fetched 2026-12-15.
