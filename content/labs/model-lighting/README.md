# 🏠 Doll’s house lighting

Can you switch off the kitchen without darkening the bedroom? The house on paper shares one battery symbol between two separate paths. [Two bulbs in series](../series-bulbs/README.md) examines a single shared path.

## 🧪 Family trial

On a dry indoor table, copy the house and cut two 3 × 3 cm switches from reused paper. Draw a straight line between the midpoints of opposite edges on each. Set both lines across their gaps in A. Return to A before turning the kitchen switch in B or the bedroom switch in C. Keep the house drawing, source and both lights fixed. Start from + each time, trace through the chosen room and record whether the pencil can reach − without jumping a gap. The paper represents continuity.

With an optional borrowed battery-powered classroom kit, an adult operates its prewired parallel example according to the maker’s age and operating instructions. Use two individually switched branches fed by one enclosed AA battery supply. Keep the kit on a dry table and away from outlets. Check that both lights work at the start. Switch off if equipment is damaged or warms up. Record actual lighting separately.

The estimated 20 minutes includes making the paper switches. Reused paper and household tools can bring costs to CZK 0. No kit purchase is required.

## 📐 Model

The [Blender assembly](scripts/model_lighting.py) uses the [dimensions in centimetres](dimensions.yaml). The cards sit on the sheet with their edges aligned to their 3 cm openings. Turning either switch a quarter turn breaks the horizontal ink path on that branch. The model measured 0.00/0.00 cm of uncovered horizontal path in A, 2.89/0.00 cm in B and 0.00/2.89 cm in C, in kitchen/bedroom order. The rotated ink stripe is 0.11 cm wide and touches neither branch endpoint. Actual electrical operation, print use and family trials remain pending.

## 📚 Sources

- [The Physics Classroom](https://staging.physicsclassroom.com/getattachment/Physics-Video-Tutorial/Electric-Circuits/Seres-versus-Parallel-Circuits/Lecture-Notes/LessonNotes.pdf) explains how paths branch and rejoin at the source. The house assigns each branch its own paper switch.
- [California Department of Education](https://www.cde.ca.gov/ci/pl/electricalsafety.asp) covers dry workspaces, supervised use, rated equipment and inspection before use.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for printed circuit lines.
- **v1.0** — Introduce *Doll’s house lighting* with Czech and English instructions, printable illustrations and a 3D assembly model.
