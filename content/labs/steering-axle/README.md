# 🛞 Steering with the front axle

Can the same car miss a cup when you turn its front axle? The [rubber band car](../rubber-band-car/README.md) compares energy stored by winding. Here the child gives a single push and adjusts the direction of the front wheels between sets of runs.

## 🧪 Family trial

1. Print the final sheet at 100% on A4. Measure the 5 × 5 cm square in both directions. The adult cuts two 11 cm axles from the skewer in advance and smooths the ends. Choose four matching clean, straight-sided caps from small water bottles or larger milk bottles, 28–45 mm across and 11–15 mm tall. Discard any cracked cap. Keep sharp tools and small parts away from younger siblings.
2. The child glues the printed rectangle onto the cardboard, so no line has to be copied, and cuts round it with scissors. A traced paper circle folded in half twice finds the middle of each cap. The adult pierces the marks. The straws are taped down before the wheels go on, while the base lies flat on the table. Tape about 2 cm wide, cut in half lengthwise, gives strips about 1 cm wide.
3. Fit the wheels and change the setting with the base on two toy bricks, straws up. The caps reach up to 1.65 cm below the board, so without the bricks they would hold it above the table. Keep the bricks at least 2 cm tall and no more than 8 cm wide, which leaves room between the caps.
4. On a clear, smooth indoor floor away from stairs, mark both front corners of the car. Place an empty, unbreakable cup directly ahead with its nearest base edge 20 cm from the front of the cardboard. The opening picture groups the parts for identification. Step 7 shows the starting distance.
5. Try three runs with the parallel setting A. Turn the car over along its long edge and set it on the bricks. Peel off the front strips slowly, hold the mark on the straw in the middle of the circle, turn the straw to B and tape it down with new strips. Check for torn paper or loose caps. Repeat three times with the same car, surface, start marks, cup position and a similar short push at the rear centre.
6. Record a tap, passing on the left or right from the driver's perspective, or stopping short. A short run gives no evidence that the car cleared the obstacle. Compare the tally with the child's prediction. If the car stops early each time, check free rotation and repeat both sets with a slightly stronger push.

Allow an estimated 45–60 minutes for ages 7–12. The adult prepares the axles and pierces the caps. The child does the rest. The materials used should fit within CZK 50 with reclaimed caps and card and a share of household tape, glue, straw, skewer and paper. This is a planning estimate. Borrow the adult's tools, board, scissors, ruler, pens, bricks and cup. No purchases or retail prices have been verified.

## 📐 Fit and limits

The [dimensions](dimensions.yaml) put the axle centres 2 cm from each end of a 14 × 4 cm chassis. Both front lines cross at the same point. Line B shifts by 0.5 cm at each long edge, so its angle from A is arctan(0.5 / 2), about 14°. The editable drawings in `drawings/` mirror that angle between the underside and upright views. Check them, the template and the captions by hand when a dimension changes. The intended turn at B is to the driver's left.

Running `make model steering-axle` checked the [Blender assembly](scripts/steering_axle.py) with the rear axle fixed and the front at A and B. Each 11 cm skewer passes through an 8 cm straw. The 0.3 cm shaft fits the 0.5 cm bore. Across the four checked cap profiles, every cap face sits 0.50 cm beyond the straw end and all four rims meet the floor in each setting. The two tape strips on each sleeve, now modelled 1 cm wide, reach the cardboard and stay within its edges.

| Cap diameter × height (cm) | Skewer tip recess (cm) | Smallest gap to board at A (cm) | Smallest gap to board at B (cm) |
| -------------------------: | ---------------------: | ------------------------------: | ------------------------------: |
|                  3.0 × 1.2 |                   0.20 |                           2.500 |                           2.002 |
|                  2.8 × 1.1 |                   0.10 |                           2.500 |                           2.026 |
|                  4.5 × 1.1 |                   0.10 |                           2.500 |                           1.820 |
|                  4.5 × 1.5 |                   0.50 |                           2.500 |                           1.820 |

The artwork shows the 3.0 × 1.2 cm example. Keep the same set of caps throughout the A and B runs.

The model checks rigid fit. It assumes concentric holes, even caps and centred skewers. Real caps may have liners or tapered walls. Check for rubbing, slippage, wheel wobble and whether the glued paper tears when the tape is peeled. A hand push varies between runs. Print scale on paper, actual travel, assembly time and use by children await a family trial.

## 📚 Sources and adaptations

- [Sesame Workshop’s elastic band car](https://sesameworkshop.org/resources/make-an-elastic-band-energy-car/) uses bottle caps as wheels and wooden skewers that turn inside straws. This version uses a hand push, adds two steering lines and reserves cutting the skewer and piercing for the adult.
- [MIT, How a Differential Works](https://web.mit.edu/2.972/OldFiles/www/reports/differential/differential.html) explains why the outer wheel travels farther. Because two identical caps grip the same shaft, at least one must slip during a turn. A reproducible turning radius is uncertain.
- [American Academy of Pediatrics, Choking Prevention](https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx) supports keeping detachable small parts out of reach of young children.

## 🔬 Checked science

- A wheel usually rolls forward more easily than it slides sideways.[^1] The rolling coefficient of about 0.01 for a new car tyre and the sliding coefficient of 0.3 measured for wood on wood[^2] illustrate different materials. Neither value measures the friction of bottle caps on this floor.
- Background, no longer printed in the guide: in a turn the outer wheel travels further than the inner wheel, so the two must turn at different speeds.[^3]
- Equal wheels fixed to a common axle turn together. On a curve their paths have different lengths, so a wheel can slip.[^3] The skewer models the rigid axle. Whether the toy slips visibly depends on the wheel and floor contact.
- Moving the pole sideways steers a historic pull wagon by pivoting the entire front axle.[^6] The picture models the same linkage with a hand-held handle.
- Small parts are a choking risk for children under 3, so the card keeps them away from toddlers.[^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Reversing a trailer*. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance.
- **v2.0** — Add family play and discovery tasks to *Steering with the front axle* and revise the trial instructions.
- **v1.1** — Cite UC San Diego for rolling and sliding friction.
- Source rigid-axle slip and steering by pivoting the front axle.
- **v1.1** — Cite Sesame Workshop for the wheel and axle construction.
- **v1.1** — Add checked-science sources on rolling friction, turning wheels and small-part safety.
- **v1.0** — Introduce *Steering with the front axle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Funky Mechanics Concepts, Eric L. Michelsen, University of California San Diego, Rolling Friction, p. 32. <https://emichels.physics.ucsd.edu/FunkyMechanicsConcepts.pdf#page=32>. "The coefficient of rolling friction is typically much less than μₖ, the coefficient of kinetic (sliding) friction." Fetched 2026-12-20.

[^2]: Static Friction, HyperPhysics (R. Nave), Georgia State University. <http://hyperphysics.phy-astr.gsu.edu/hbase/frict2.html>. "Typical results for the woods I have used are 0.4 for the static coefficient and 0.3 for the kinetic coefficient." Fetched 2026-12-15.

[^3]: How a Differential Works, MIT course 2.972. <https://www.mit.edu/course/2/2.972/OldFiles/www/reports/differential/differential.html>. "the outside wheel has to turn faster than the inside one in order to cover the greater distance in the same amount of time." Fetched 2026-12-15.

[^6]: Stage Waggons and Coaches, Ron Vineyard, Colonial Williamsburg Foundation Library Research Report RR0380, p. 12. <https://digitalcollections.colonialwilliamsburg.org/API/Download/v1_0/GetOriginalLimited?Identifier=CW114QJL&SourceAction=API_VIEW_DETAILS_TRX&UsePreviewPdf=False#page=17>. "turning the wagon by moving the pole from side to side, pivoting the front axle assembly." Fetched 2026-12-16.

[^4]: Toy safety tips, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html>. "Don't give toys with small parts or accessories to children under 3 years old." (WebFetch only) Fetched 2026-12-15.
