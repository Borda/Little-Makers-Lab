# 🪺 Paper bird’s nest

## 🧪 Indoor tilt trial

Suggested age 7–12, about 60 minutes. The child cuts six 2 × 12 cm and three 1 × 26 cm strips from one sturdy A4 sheet and a 9 × 9 cm square from thin cardboard, then does the whole build and test. An adult only holds the corners if the weaving slips.

- Weave a 6 cm square from three wide strips in each direction and bend the twelve 3 cm ends up.
- Tape the start of each narrow strip outside an end, weave it round and overlap it by 2 cm. The second row starts one end further than the first, and the third starts like the first, so the rows alternate.
- Tape each wall to the cardboard and draw a dot by one edge. This edge always stays down on the tray.
- Roll a smooth egg 45 mm long and 35 mm wide. Lay it in the middle with its long side along the dotted edge.
- Raise the opposite edge slowly to vertical and count to five. Record whether the egg stays in.
- Take the egg out and cut round just below the top row. Test 2 cm, then cut again and test 1 cm.

Use the same egg, orientation and tilt for all three heights. If the egg sticks or changes shape, smooth it and repeat that height before cutting. The rim cannot be made taller again. Tilting a cardboard square over a tray needs no adult.

## 📐 Model and evidence

The 1, 2 and 3 cm rims share a measured 6 × 6 cm base. A 9 × 9 cm backing leaves 1.50 cm around the base. The modelled 4.5 × 3.5 cm egg gives at least 0.71 cm of side clearance. The 26 cm strips allow about 1.80 cm of overlap around the 6 cm square after allowing for paper thickness. The static model checks dimensions and illustrates the weave. The tilt result depends on egg size, friction, paper stiffness and build quality. Estimated consumables cost is CZK 10–60. Use existing scissors, a ruler and a tray. Physical, print and family trials are pending.

[The Smithsonian’s National Zoo](https://nationalzoo.si.edu/animals/american-robin) describes the cup-shaped nest of the American robin. Keep the paper model indoors and leave real nests undisturbed. [NestWatch guidance on avoiding disturbance](https://nestwatch.org/learn/how-to-nestwatch/faqs/can-i-move-a-birds-nest/)

## 🥚 Egg-carton nest

The optional [egg-carton nest sheet](drawings/craft.svg) adds a cup nest with a cotton-wool lining and a second question, whether cotton wool protects a falling egg. The paper-strip route is unchanged and the card footer links to the sheet.

- An adult cuts two cups from a clean egg carton and trims both to 3 cm (picture 1). The child rolls a smaller clay egg to the full-size 35 × 27 mm outline, because a single carton cup is too narrow for the card egg lying on its side (picture 2). One cup gets a 1 cm layer of cotton wool and the other stays bare (picture 3).
- Hold the lowest point of the egg 5 cm above the table for the bare cup and 6 cm for the lined one, so the fall onto the floor or the cotton is almost the same (pictures 4 and 5). After each drop, compare the flat spot with the printed 5, 10, 15 and 20 mm circles, write it down and roll the egg smooth again (picture 6).
- Safety: cotton wool is a small part, so the adult box and the sheet both say to keep it away from toddlers. The adult box also keeps the cutting of the carton for the adult. Tape only, with no hot glue.
- Cost: a reused egg carton and a little cotton wool from an existing pack. No prices have been checked.

Model results from `make model bird-nest`. The script builds the bare and lined cups beside the paper baskets and hides them from renders, so the opening image is unchanged. Egg-carton cups vary, so it checks two assumed inner mouth widths with a 3.2 cm flat floor and 0.15 cm walls. These are design assumptions, not measurements of local cartons.

| Check                                                     | 4.5 cm mouth | 5 cm mouth  |
| --------------------------------------------------------- | ------------ | ----------- |
| Mouth wider than the 3.5 cm egg (cm)                      | 1.00         | 1.50        |
| Smallest gap between egg and wall, bare / lined (cm)      | 0.12 / 0.35  | 0.20 / 0.52 |
| Rim above the egg centre, bare / lined (cm)               | 1.50 / 0.50  | 1.50 / 0.50 |
| Release height above the table, bare / lined (cm)         | 5.15 / 6.15  | 5.15 / 6.15 |
| Outside width at the rim / card margin round the cup (cm) | 4.80 / 2.10  | 5.30 / 1.85 |
| Rim above the bare egg centre (cm)                        | 1.50         | 1.50        |

- The model raises an error if the lying egg cannot pass the mouth with 0.5 cm to spare, wedges on the taper instead of resting on the floor or lining, sits with its centre above the rim, or starts its drop below the rim.
- The 4.5 cm card egg does not fit a cup of this size lying down, which is why the sheet uses its own egg outline.

This is a geometry check. The size of the flat spot, whether the cotton changes it, how the egg bounces or rolls after landing and how well tape holds pulp all need a physical trial. The model predicts no result. Print, prototype and child trials are pending.

## 🔬 Checked science

- Weight acts at the middle of an object. When the middle lies over its support, the object stays. Without support there, the weight turns it over the edge.[^1][^2] In an upright nest the rim is that support, so a rim longer than half the egg’s 35 mm width can hold it. The same rule covers the book at the edge of a table. Bending paper, rolling and rubbing are left out, so the result needs a trial.
- Real nests are left alone.[^3][^4] The first source is Czech protected-area guidance and the second is US nest guidance, which treats an active nest as protected by law there.

## 📝 Changelog

- **v4.1** — Clarify the supplies. Correct the English wording of the challenges, the household build and steps 3 and 4.

- **v4.0** — Add a simpler start and a link to *Camouflage in nature*. Set the suggested age to 7–12 instead of 8–12. Set the time to 60 minutes instead of 40. Redraw the illustrations in the shared style. Rearrange the picture guide into 8 steps. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v3.0** — Add family play and discovery tasks to *Bird’s nest* and revise the trial instructions.

- **v2.0** — Add an optional household-parts build, *Egg-carton nest*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.

- **v1.1** — Replace inaccessible sources for *Paper bird’s nest* and update the supporting notes.

- **v1.1** — Add checked-science sources and reword the reason on weight and rim.

- **v1.0** — Introduce *Bird’s nest* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 12.1 Conditions for Static Equilibrium, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/12-1-conditions-for-static-equilibrium>. "This gravitational torque may rotate the object if there is no support present to balance it." Fetched 2026-12-15.

[^2]: 12.1 Conditions for Static Equilibrium, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/12-1-conditions-for-static-equilibrium>. "If the center of gravity is within the area of support, the truck returns to its initial position after tipping." Fetched 2026-12-15.

[^3]: Základní pravidla chování v CHKO, Agentura ochrany přírody a krajiny ČR (CHKO Lužické hory). <https://zezivotahmyzu.nature.cz/web/chko-luzicke-hory/zakladni-pravidla-chovani-v-chko>. "Nerušte zvířata, nechte rostliny růst, kameny ležet a skály stát." Fetched 2026-12-15.

[^4]: Can I move a bird's nest?, NestWatch (Cornell Lab of Ornithology). <https://nestwatch.org/learn/how-to-nestwatch/faqs/can-i-move-a-birds-nest/>. "any active nest of a native bird is protected by federal law in North America." Fetched 2026-12-15.
