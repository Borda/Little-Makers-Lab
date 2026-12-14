# 🦴 Spine model

Six squares of reused corrugated cardboard represent vertebrae. Five smaller squares of soft sponge represent the intervertebral discs. A short loose cord keeps the pieces in order. Discs help the moving part of the spine flex. The cord models the connection between pieces in this tabletop model. The real spine also has muscles, ligaments, joints and a spinal cord. [MedlinePlus anatomy](https://medlineplus.gov/ency/presentations/100121_1.htm)

## 🧪 Tabletop comparison

Inside, on a clear table, use the same squares and cord in every trial. Compare bare cardboard, one centre insert and five inserts. Start with the layers just touching and the cord slack. Keep the squares on edge and bend gently in the same direction. Stop at the first contact between inside cardboard edges and sketch the outline from above. In the first condition, contact can occur before any bend. The inserts change the starting length of the stack as well as the space between neighbouring pieces. The model demonstrates the combined effect of spaces along a chain and leaves force, range of motion and the exact way different discs deform for other experiments.

Reuse cardboard and clean foam. Estimated cost of portions used is CZK 0–50. Existing supplies cover a short cord and modelling clay. Reuse a pencil, ruler and round-tipped scissors. Estimate CZK 150 or less to replace the reusable tools. Place parts on modelling clay to make the holes with a pencil, supervise cutting and stop if a hole tears. Keep the cord and small foam pieces away from toddlers. [Devon NHS scissors guidance](https://childrenandfamilyhealthdevon.nhs.uk/resources/scissor-skills-pre-scissor-activities-and-types-of-scissors/) · [NHS baby and toddler safety](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/)

## 📐 Geometry

The [model](scripts/spine_model.py) measures the punched meshes for all three straight starting stacks specified in [dimensions](dimensions.yaml). The checked stack lengths are 1.80 cm (bare), 2.60 cm (centre insert) and 5.80 cm (all five). Each bore leaves at least 0.119 cm of radial clearance around the cord. The render shows all five inserts, with visible cord at each end. The mesh checks describe the initial assembly. Bending, foam compression and the child's test remain for physical verification.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Model spine* with Czech and English instructions, printable illustrations and a 3D assembly model.
