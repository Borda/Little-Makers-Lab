# ⚙️ Cardboard reel drive

## 🧪 Family trial

Use recycled corrugated cardboard to make two reels. The reel waists are 4 and 2 cm in diameter. Print the cutting sheet at 100% and check both sides of its 5 cm square before tracing. The sheet sets the discs out by reel: the large one on the left, the small one on the right with the two washers below. The parts keep their size because a common flat rubber band 9 cm long fits only this pair of reels. The child traces and cuts the discs, tapes the reels, mounts them, and adds the dancers last, once the band is on. Draw two cardstock dancers for the carousel. Fold a 5 mm foot back on each card and tape it to its reel behind the axle, opposite the rim mark.

The suggested age is 10–12. Cutting circles of 1.5 to 5 cm from corrugated cardboard takes stronger hands than most younger children have. A younger helper watches the mark or spins a single reel. The dancers stay on the toy. The paper pointer placed beside a reel serves as a temporary test reference.

Keep the same reels, dancers, band, axle spacing and direction for every trial. Turn the large reel once and repeat. Turn the small reel once and repeat. Track the other rim mark from its position at the start of each trial and record its displacement to the nearest half-turn. An ideal 2-to-1 drive gives about two small-reel turns for one large-reel turn. Driving the small reel once should move the large one about half a turn. Differences may come from slip, uneven cardboard rims or reading the marks. [Jönköping University, Applied Mechanics: Belt drives](https://mechanics.ju.se/MachineElements/belts.html#friction-belts-tension-torque-and-the-slip-limit)

Use a clear indoor table. The adult prepares two blunt 4 cm axles in advance, opens the central holes and fits an intact band just tightly enough to remove slack. Wear safety glasses, keep faces back from the belt, and stop if a peg leans or a band edge rides up. The cardboard washers lift the reels off the clay. Before fitting the band, turn each reel by hand and enlarge a tight centre hole slightly if it binds. Start with about 4.5 cm between the axles and adjust their positions with the band off for a lightly taut fit. [American Academy of Ophthalmology, Eye Safety at Home](https://www.aao.org/eye-health/glasses-contacts/injuries-in-home)

Use packaging scraps and share the ruler, marker, scissors, wire cutters, sandpaper and safety glasses. Budget estimate for material used is CZK 50–100 if tape and modelling clay have to be bought, with lower costs from supplies on hand. Buy or borrow any reusable item for at most CZK 500 each. Local prices, the prep time and the family trial are pending.

## 📐 Model

The [geometry](dimensions.yaml) and [Blender assembly](scripts/reel_drive.py) use nominal sizes. The measured waists are 4 and 2 cm with 0.1 cm clearance to each flange face around the centred belt. The adjacent flanges are 0.5 cm apart. The fitted belt measures 18.80 cm at its midline. Both pegs embed 1.5 cm into the clay, have 0.03 cm radial clearance in the reels, and extend beyond their tops. The model checked the order and contact of the clay, washers, flanges and waists. The cardstock uses 2 × 3 cm and 1.5 × 2 cm blanks. The full rotation sweep of each dancer clears its reel edge by 1.01 cm and 0.29 cm respectively, and the cards clear their axles by 0.45 cm and 0.30 cm. Grip, slip, speed, physical stability, child use and print output on paper need a real trial.

## 🔬 Checked science

- For a point on a turning wheel the speed along the rim grows with its distance from the centre, so a smaller reel must turn more times to carry the same length of band.[^1] The source gives the speed-radius rule only. That the band does not slip, so both rims move at the same speed, is the card’s own assumption, and a slipping band breaks it.
- A bicycle chain joins a larger toothed wheel at the pedals to a smaller one at the back, which goes around more often.[^2] The source describes one example with 54 teeth in front and 27 behind. Other gears have other ratios, and some bicycles have a low gear with a larger wheel at the back.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Spool on a string*. Set the suggested age to 10–12 instead of 7–12. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance.
- **v2.1** — Clarify axle placement and when to stop for wobble or belt slip.
- **v2.0** — Add family play and discovery tasks to *Cardboard reel drive* and revise the trial instructions.
- **v1.1** — Add checked-science sources behind the reel speed explanation.
- **v1.0** — Introduce *Cardboard reel drive* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 6.1 Rotation Angle and Angular Velocity, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/6-1-rotation-angle-and-angular-velocity>. "the linear velocity v is proportional to the distance from the center of rotation" Fetched 2026-12-23.

[^2]: Science of Cycling: Gears, Exploratorium. <https://annex.exploratorium.edu/cycling/gears1.html>. "That means a 27-tooth (rear) cog goes around twice (rotating the rear wheel twice)." Fetched 2026-12-23.
