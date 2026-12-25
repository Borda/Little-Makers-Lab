# 🛞 Steering with the front axle

Can the same car miss a cup when you turn its front axle? The [rubber band car](../rubber-band-car/README.md) compares energy stored by winding. Here the child gives a single push and adjusts the direction of the front wheels between sets of runs. The car is a small go-kart folded from one piece of thin card, with side rails, a nose and a backrest. Its front beam turns on a split pin.

## 🧪 Family trial

1. Print the final sheet at 100% on A4. Measure the 5 × 5 cm square in both directions. The adult cuts two 11 cm axles from the skewer in advance and smooths the ends. Choose four matching clean, straight-sided caps from small water bottles or larger milk bottles, 28–45 mm across and 11–15 mm tall. Discard any cracked cap. Keep sharp tools and small parts away from younger siblings.
2. The child cuts the printed sheet roughly into three pieces, glues them onto cereal-box card and cuts along straight red lines, so no line has to be copied. The adult pierces the circle with a dot on the body and on one strip. The split pin goes down through the floor and the strip. Its legs open along the beam and the free half of the strip folds over them. The front beam is not glued to the body, so it can turn. The rear beam is glued to its line. Tape about 2 cm wide, cut in half lengthwise into 3 cm pieces, gives strips about 1 cm wide. The whole build and test need twelve strips.
3. A traced paper circle folded in half twice finds the middle of each cap. The adult pierces the marks. Fit the straws, skewers and wheels with the car standing upside down on its rails. No separate support is needed.
4. Turn the car onto its wheels and push it before closing the nose. This early check shows free wheels while the floor is still open. The nose and backrest stay on for both settings, so they weigh the same in every run. A younger child can cut them off.
5. On a clear, smooth indoor floor away from stairs, set the line of the front beam to A on both rails and tape it. Mark both front corners of the car. Place an empty, unbreakable cup directly ahead with its nearest base edge 20 cm from the front of the car. The opening picture groups the parts for identification. Step 7 shows the starting distance. Try three runs. Then peel off the front strips slowly with the car on its wheels, turn the line to B and tape it with new strips. Repeat three times with the same car, surface, start marks, cup position and a similar short push at the rear centre.
6. Record a tap, passing on the left or right from the driver's perspective, or stopping short. A short run gives no evidence that the car cleared the obstacle. Compare the tally with the child's prediction. If the car stops early each time, check free rotation and repeat both sets with a slightly stronger push.

Allow an estimated 60–110 minutes for ages 7–12. The estimate allows 15 minutes for the template and cutting, 5 for folding, 12 for the beams, 12 for the caps, 12 for the straws and wheels, 4 for the nose and backrest and 15 for six runs. The adult prepares the axles and pierces two circles and four caps, about 10 minutes in all. The child does every cut and fold in the card. No build has been timed. The materials used should fit within CZK 50 with reclaimed caps and card and a share of household tape, glue, straw, skewer, split pin and paper. This is a planning estimate. Borrow the adult's tools, board, scissors, ruler, pens and cup. No purchases or retail prices have been verified.

## 📐 Fit and limits

The [dimensions](dimensions.yaml) put the axle centres 2 cm from each end of a 14 × 4 cm deck. Both front lines cross at the pin. Line B shifts by 0.5 cm at each long edge, so its angle from A is arctan(0.5 / 2), about 14°. The marks continue up the outside of the rails, where the line on the beam meets them. The child reads and sets the angle from above. The intended turn at B is to the driver's left. The editable drawings in `drawings/` follow the same measurements. Check them, the template and the captions by hand when a dimension changes.

- **Body.** One net of cereal-box card makes the floor, two rails, the nose and the backrest. The rails stand 2 cm high and slope to 1.2 cm at the front. The nose folds up 1.2 cm and then back over the rails for 4.57 cm. Its tape ends 0.05 cm before the place of the front beam at B.
- **Beams.** Each beam is an 8 × 4 cm strip folded in half to 8 × 2 cm. The straw is as long as the beam and its tape strips sit 6 cm apart, compared with 1.8 cm on the earlier flat car. The rails press on the straw through the beam 2 cm from the middle, so the straw and the skewer carry the load between the wheels. The thin beam mainly keeps them in line.
- **Pivot.** The pin passes through the floor and one layer of the beam. A 1.5 cm pin leaves 1.4 cm of leg between the layers, clear of the tape on the straw. Tape on both rails locks the beam for each set of runs.

**Deck stiffness, reasoned and untested.** Bending stiffness grows with the depth of the section. The second moment of area below assumes a card thickness of 0.05 cm, two liners of 0.02 cm in the corrugated board and similar stiffness of the paper in both.

| Cross-section, 4 cm wide                   | Second moment of area (cm⁴) |
| ------------------------------------------ | --------------------------: |
| Flat thin card                             |                     0.00004 |
| Flat corrugated board, 0.3 cm thick        |                       0.003 |
| Thin card with 1.2 cm rails, the front end |                       0.039 |
| Thin card with 2 cm rails, the cockpit     |                       0.161 |

By this estimate, even the lowest rails make the folded floor about twelve times as stiff along the car as the earlier flat board. The figure ignores local buckling of the thin rails and says little about twisting. An open channel twists easily. The nose closes the front into a box and the backrest ties the rear ends of the rails together, which should reduce twisting. Press on the cockpit and twist the finished car by hand during the family trial.

Running `make model steering-axle` checked the [Blender assembly](scripts/steering_axle.py) with the rear beam fixed and the front at A and B. Each 11 cm skewer passes through an 8 cm straw. The 0.3 cm shaft fits the 0.5 cm bore. Across the four checked cap profiles, every cap face sits 0.50 cm beyond the end of the straw and beam and all four rims meet the floor in each setting. Both beams touch the floor, the straw touches the beam and the turned beam stays behind the front edge. The nose reaches from the front fold to its place on the rails. The table gives the gap from each cap to the edge of the deck.

| Cap diameter × height (cm) | Skewer tip recess (cm) | Smallest gap to board at A (cm) | Smallest gap to board at B (cm) |
| -------------------------: | ---------------------: | ------------------------------: | ------------------------------: |
|                  3.0 × 1.2 |                   0.20 |                           2.500 |                           2.002 |
|                  2.8 × 1.1 |                   0.10 |                           2.500 |                           2.026 |
|                  4.5 × 1.1 |                   0.10 |                           2.500 |                           1.820 |
|                  4.5 × 1.5 |                   0.50 |                           2.500 |                           1.820 |

The artwork shows the 3.0 × 1.2 cm example. Keep the same set of caps throughout the A and B runs.

The model checks rigid fit. It assumes concentric holes, even caps and centred skewers. Real caps may have liners or tapered walls. Check for rubbing, slippage, wheel wobble and whether the printed paper tears when the tape is peeled. The model does not check how cleanly the card folds, how firmly the pin holds or whether the tape lets the beam creep during a push. Neither this go-kart nor the earlier flat car has a recorded family build. A hand push varies between runs. Print scale on paper, actual travel, assembly time and use by children await a family trial.

## 📚 Sources and adaptations

- [Sesame Workshop’s elastic band car](https://sesameworkshop.org/resources/make-an-elastic-band-energy-car/) uses bottle caps as wheels and wooden skewers that turn inside straws. This version uses a hand push, adds a front beam with two steering marks and reserves cutting the skewer and piercing for the adult.
- [MIT, How a Differential Works](https://web.mit.edu/2.972/OldFiles/www/reports/differential/differential.html) explains why the outer wheel travels farther. Because two identical caps grip the same shaft, at least one must slip during a turn. A reproducible turning radius is uncertain.
- [American Academy of Pediatrics, Choking Prevention](https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx) supports keeping detachable small parts out of reach of young children.

## 🔬 Checked science

- A wheel usually rolls forward more easily than it slides sideways.[^1] The rolling coefficient of about 0.01 for a new car tyre and the sliding coefficient of 0.3 measured for wood on wood[^2] illustrate different materials. Neither value measures the friction of bottle caps on this floor.
- Background, no longer printed in the guide: in a turn the outer wheel travels further than the inner wheel, so the two must turn at different speeds.[^3]
- Equal wheels fixed to a common axle turn together. On a curve their paths have different lengths, so a wheel can slip.[^3] The skewer models the rigid axle. Whether the toy slips visibly depends on the wheel and floor contact.
- Moving the pole sideways steers a historic pull wagon by pivoting the entire front axle.[^6] The picture models the same linkage with a hand-held handle.
- Small parts are a choking risk for children under 3, so the card keeps them away from toddlers.[^4]

## 📝 Changelog

- **v4.0** — Turn the flat car into a go-kart folded from one piece of thin card with side rails, a nose and a backrest. Pivot the front beam on a split pin and set A or B from above. Redraw the template and pictures, drop the corrugated card and bricks, and set the time to 60–110 minutes.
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
