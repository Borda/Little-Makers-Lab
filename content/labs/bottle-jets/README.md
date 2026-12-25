# 💦 Bottle with three holes

Ages 7–12, about 30 minutes. An adult pierces the holes and stays nearby. A bottle has three holes one above another. Which jet reaches furthest when the tape comes off? The child compares where three jets land and sees that deeper water pushes the water out faster. [Connected vessels](../connected-vessels/README.md) shows a taller water column pushing harder by levelling two surfaces. Here the push becomes visible as the speed of three jets from one bottle.

## 🧪 Family trial

Work outdoors on dry, flat paving. Stop in rain, frost or wind. Provide an empty 1.5 l PET bottle with straight sides and its cap, 2.5 l of water in a bucket, a cup and a funnel, three 20 × 5 cm pieces of packing tape (one per run), scissors, a plastic stool 30 cm high, a tape measure, a permanent marker, three bottle caps and an awl for the adult. One fill takes about 1.3 l, and topping up after a run about 1 l.

1. Stand the tape measure beside the bottle. Draw dots 5, 10 and 15 cm above the bottom, each 1 cm to the right of the one below.
2. Make a short mark 20 cm up, left of the dots and close to the side of the bottle, where the tape will not cover it.
3. Screw on the cap so the bottle stays firm. The adult pierces each dot with the awl, about 2 mm wide, pointing away from the hand holding the bottle.
4. Cut 20 cm of tape and fold the top 2 cm over, sticky side to sticky side, as a tab. Stick the tape upright over all three holes and press down its edges.
5. Stand the stool on dry paving. Put the bottle at its front edge with the tape facing out. Lay the tape measure on the ground with zero at the stool. Unscrew the cap, hold the funnel and pour in water with the cup up to the mark. Check that nothing leaks and write down the guesses.
6. Stand at the side, out of the jets. Hold the bottle by the neck without squeezing it and pull the tape off downwards in one movement. Count to 30. The level falls about 3 cm in that time (estimate), so the jets pull back and leave the far ends of their wet trails free.
7. Put a cap at the far end of each trail. Seen from in front of the bottle, the right-hand trail comes from the top hole and the left-hand one from the bottom hole. Move straight across from the cap to the tape measure and read the distance.

To repeat, dry the bottle, stick on a new piece of tape, refill to the mark and use a dry patch of paving. Wet tape will not stick again.

**Why the order depends on the stand.** Water leaves a hole at a depth *h* below the surface at about the speed of a fall through *h* (Torricelli's law).[^2] A horizontal jet that then falls a height *y* to the ground travels about 2√(*h*·*y*) forward in the ideal model.[^5] The bottom hole has the most water above it but the shortest fall. With the bottle on the ground the middle jet reaches furthest, and the top and bottom jets land at about the same place. The 30 cm stool gives every jet a long fall, so the deepest, fastest jet lands furthest. The 🚀 challenge for the oldest children uses this difference. The ideal landing points are then only 2.7 cm apart, so a close result needs a repeat.

**Design choices.**

- The holes step 1 cm sideways. When the bottom jet lands furthest, it must cross the slower jets above it in mid-air. In one vertical line the jets would hit each other and spray. The sideways step fans them apart and also separates their wet trails.
- A 2 mm hole drains slowly enough for the first landing marks to be clear, about 8 ml/s from all three holes (estimate).
- One strip opens all the holes in one pull.
- An awl pierces the bottle cold, so the activity needs no heat.
- The water mark is a short line beside the tape, so the child draws it in one stroke and still sees it while filling.
- A cup and a funnel let the child fill the narrow neck alone.

**Safety.** Only the adult pierces the bottle. The [family water guidance](../../guide/langs/en.md) strongly recommends adult help for water experiments, so an adult stays with the child throughout. Wet paving is slippery. Keep the caps away from children under three because they are small parts. Water an outdoor plant with the leftover water.

**Estimated budget.** CZK 0–20: a reused bottle, a strip of tape and tap water. Borrow the stool, tape measure, marker, funnel and awl. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/bottle_jets.py) reads [centimetres](dimensions.yaml) and treats each jet as ideal, leaving the hole horizontally at √(2*gh*). Running `make model bottle-jets` gave these results:

- The 20 × 5 cm strip covers the holes with 1.9 cm to spare above and below and 1.4 cm at the sides, and stays below the 20 cm mark. The mark starts 1.0 cm beyond the edge of the tape.
- The lowest jet passes 5 cm above the front edge of the seat.

| Hole above bottom (cm) | Water above (cm) | Fall to paving (cm) | Reach from wall (cm) | Tape measure reading (cm) | Sideways (cm) |
| ---------------------- | ---------------- | ------------------- | -------------------- | ------------------------- | ------------- |
| 15                     | 5                | 45                  | 30.0                 | 28.2                      | +7.6          |
| 10                     | 10               | 40                  | 40.0                 | 39.0                      | 0.0           |
| 5                      | 15               | 35                  | 45.8                 | 43.6                      | −11.1         |

The reaches from the wall are 5.8 cm apart for the bottom and middle jets and 10.0 cm apart for the middle and top jets. The lower of two holes lands further whenever the stand is taller than the fill height minus both hole heights. That needs only 5 cm here, so the order also holds as the level falls, which the model checks down to 18 cm. The jets pass each other 4.1–9.6 cm apart sideways. With the bottle on the paving, the same holes give 17.3, 20.0 and 17.3 cm.

The checks establish static fit and the ideal landing order. Hole edges, a skewed hole, unequal holes and wind all shorten or bend real jets. The actual distances, the order on a real bottle and completion by a child need a physical trial. No family results are recorded.

## 🔬 Checked science

- Pressure in water grows with depth, so the water above the lowest hole pushes hardest.[^1]
- In the ideal flow model, water leaves a hole at the speed it would have after falling from the surface to that hole, so the deepest hole gives the fastest jet.[^2] The same relation makes water leave a tap faster from a full barrel than from a nearly empty one.
- A horizontal jet from a higher hole takes longer to fall to the same level. This follows from the vertical-motion equation with zero initial vertical speed and negligible air resistance.[^5]
- Small parts can choke children under three.[^4] Keep the loose bottle caps away from them.

## 📝 Changelog

- **v3.1** — Clarify building step 7. Correct the English wording of the supplies, the challenges and steps 2, 3 and 4.
- **v3.0** — Add a simpler start and a link to *Water clock*. Set the suggested age to 7–12 instead of 5–12. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Bottle with three holes* and revise the trial heading.
- Source ideal jet speed, fall time, dam shape and loose-cap safety.
- **v1.0** — Introduce *Bottle with three holes* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^2]: 12.3 The Most General Applications of Bernoulli’s Equation, College Physics 2e, OpenStax, "Torricelli’s Theorem". <https://openstax.org/books/college-physics-2e/pages/12-3-the-most-general-applications-of-bernoullis-equation>. "This is simply a kinematic equation for any object falling a distance" Fetched 2026-12-16.

[^5]: 5.3 Projectile Motion, Physics, OpenStax. <https://openstax.org/books/physics/pages/5-3-projectile-motion>. "The time a projectile is in the air depends only on its vertical motion." Fetched 2026-12-16.

[^1]: 14.1 Fluids, Density, and Pressure, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-1-fluids-density-and-pressure>. "the pressure of the atmosphere plus the pressure due to the weight of the fluid" Fetched 2026-12-15.

[^4]: Small Parts for Toys and Children’s Products, US Consumer Product Safety Commission. <https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products>. "intended for use by children under 3 that present a choking, aspiration, or ingestion hazard because of small parts" Fetched 2026-12-15. (WebFetch only; the site blocks scripted downloads.)
