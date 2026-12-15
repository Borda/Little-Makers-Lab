# 🦴 Spine model

Six squares of reused corrugated cardboard represent vertebrae. Five smaller squares of soft sponge represent the intervertebral discs. A short loose cord keeps the pieces in order. Discs help the moving part of the spine flex. The cord models the connection between pieces in this tabletop model. The real spine also has muscles, ligaments, joints and a spinal cord. [MedlinePlus anatomy](https://medlineplus.gov/ency/presentations/100121_1.htm)

## 🧪 Tabletop comparison

Inside, on a clear table, use the same squares and cord in every trial. Compare bare cardboard, one centre insert and five inserts. Start with the layers just touching and the cord slack. Keep the squares on edge and bend gently in the same direction. Stop at the first contact between inside cardboard edges and sketch the outline from above. In the first condition, contact can occur before any bend. The inserts change the starting length of the stack as well as the space between neighbouring pieces. The model demonstrates the combined effect of spaces along a chain and leaves force, range of motion and the exact way different discs deform for other experiments.

Reuse cardboard and clean foam. Estimated cost of portions used is CZK 0–50. Existing supplies cover a short cord and modelling clay. Reuse a pencil, ruler and round-tipped scissors. Estimate CZK 150 or less to replace the reusable tools. Place parts on modelling clay to make the holes with a pencil, supervise cutting and stop if a hole tears. Keep the cord and small foam pieces away from toddlers. [Devon NHS scissors guidance](https://childrenandfamilyhealthdevon.nhs.uk/resources/scissor-skills-pre-scissor-activities-and-types-of-scissors/) · [NHS baby and toddler safety](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/)

## 📐 Geometry

The [model](scripts/spine_model.py) measures the punched meshes for all three straight starting stacks specified in [dimensions](dimensions.yaml). The checked stack lengths are 1.80 cm (bare), 2.60 cm (centre insert) and 5.80 cm (all five). Each bore leaves at least 0.119 cm of radial clearance around the cord. The render shows all five inserts, with visible cord at each end. The mesh checks describe the initial assembly. Bending, foam compression and the child's test remain for physical verification.

## 🔬 Checked science

- Intervertebral discs are flexible and change shape to allow movements of the spine.[^1] Foam stands in for the disc; a real disc has a tough outer ring and a gel-like centre.
- A disc changes shape as one vertebra rocks forward or back against its neighbour, so many small tilts add up to a big bend.[^2] The sentence supports the rocking of each vertebra; the idea that the small tilts add up along the spine is simple geometry and follows from it.
- Back muscles attach to the vertebrae, so muscles also help move a real spine.[^3] The sentence only shows that muscles attach to vertebrae; the page does not say in these words that they bend the spine.

## 📝 Changelog

- **v1.1** — Add checked-science sources on discs and vertebral tilt, and reword the foam-insert steps.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Model spine* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 7.3 The Vertebral Column, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column>. "Intervertebral discs are also flexible and can change shape to allow for movements of the vertebral column." Fetched 2026-12-15.

[^2]: 7.3 The Vertebral Column, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column>. "allows the intervertebral disc to change shape as one vertebra rocks side to side or forward and back" Fetched 2026-12-15.

[^3]: 7.3 The Vertebral Column, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column>. "The transverse and spinous processes serve as important muscle attachment sites." Fetched 2026-12-15.
