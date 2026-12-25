# 🎲 Adding the scores of two dice

Which sum will turn up most often? For this [chapter 12 card](../../../OUTLINE.md), build a race board on which every sum has its own bottle-cap racer, and read the leader after 12, 24 and 36 valid rolls. A quick 12-year-old needs about 20 minutes and a slow 7-year-old about 40, building, 36 rolls and clearing up included. These are desk estimates. The adult cuts the board and two strips in about 5 minutes and may help with the first few sums. The child does the rest.

## 🧪 Family trial

Use two standard six-sided dice. Different colours make it easier to tell 1 + 6 from 6 + 1 when listing pairs. Keep the same dice and rimmed tray on a level indoor table. If either die escapes or rests at an angle, retrieve it and reroll both. Move the racer of the sum and the star one line up after every valid roll. The star counts the rolls and returns to the start after 12. The racers stay where they are. At each checkpoint record all tied leaders and their line. The line numbers of all racers add up to the number of rolls, which shows whether a move was missed. The opening shows only the first roll, so it does not give the answer away. Keep small dice away from small children. [American Academy of Pediatrics, Choking Prevention](https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx)

A given total can come from several ordered pairs. Of the 36 equally likely pairs from two fair, independently rolled dice, six make 7 and one makes 12. The diagram shows the six pairs for 7 beside the single pair for 12, with blue always first. Our own count of the 36 pairs gives four pairs for a total of 5, and differences of 0 to 5 in 6, 10, 8, 6, 4 and 2 pairs, for checking the two challenges. Even with 36 rolls the observed leader can differ from 7. [NRICH, Two Dice](https://nrich.maths.org/problems/two-dice) · [NRICH, A Bit of a Dicey Problem](https://nrich.maths.org/problems/bit-dicey-problem)

## 🛠️ Build choices

- One piece of stiff cardboard, 39 × 35 cm, gives the board and two strips. The strips replace measuring: the 2 cm strip sets the start and 12 lines, the 3 cm strip sets 12 lanes. Tracing stops at the start line, so the lane numbers below it stay clear.
- A cap stands with its middle on a crossing. The next crossing stays in view, so the child sees where the racer goes.
- Our own count over all results of 36 fair rolls gives a chance of 0.5 % that any sum comes up more than 12 times. With 10 lines it would be 4.7 %. If a racer does need a 13th line, stand it above line 12.
- The board, caps and dice fit into one bag or box and can be used again at once. The tape on the chosen racer comes off.

## 📐 Geometry

The [model](scripts/dice_sums.py) checks that both strips fill the 39 × 30 cm board: 12 lanes 3 cm apart and 12 steps of 2 cm above the start. Caps of 28 mm pass each other with 0.2 cm between them and end 0.6 cm before the next crossing. Line numbers have 1.6 cm and lane numbers 2.6 cm of free space. Caps 30 mm wide would touch. It also checks faces 5 + 3, 2 + 4 and 3 + 5. Both 2 cm dice rested on the floor and remained 2.86 cm apart across the tray. All 21 pips on each die fit inside the rounded edges. In the opening, racer 8 and the star have moved one line for the roll 3 + 5. These are sample measurements. The model establishes no rolling behaviour, fairness or trial duration. A physical and child trial are pending.

## 🧰 Supplies

Estimated extra cost is CZK 0 with cardboard from a parcel, saved bottle caps, borrowed board-game dice and a reused box lid as the tray. The sheet of paper is for the challenge with differences and the easier start.

## 🔬 Checked science

- With two dice, a total of 7 comes up more often than a total of 12.[^1] This holds for fair dice rolled independently.
- Six ordered pairs make 7, counting 1 + 6 and 6 + 1 separately.[^2]
- Only one pair, 6 + 6, makes 12.[^3]
- In a short series of rolls another total can lead; only a large number of repeats comes close to the expected shares.[^4] The source speaks of empirical probability in general; 12, 24 or 36 rolls are still a short series.
- Young children can choke on small objects such as dice, so keep them out of reach.[^5]

## 📝 Changelog

- **v4.0** — Turn *Adding the scores of two dice* into a race board with a numbered bottle-cap racer for every sum and a cap that counts the rolls. Add a picture guide with 3 steps and troubleshooting. Set the time to 20–50 minutes. Redraw the illustrations and update the model.
- **v3.0** — Add a simpler start and a link to *Dice without a champion*. Redraw the illustrations in the shared style. Revise the question, steps, supplies and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Adding the scores of two dice* and revise the trial instructions.
- **v1.1** — Add checked dice sources and explain why 7 comes up more often than 12.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Adding the scores of two dice* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 7.5 Basic Concepts of Probability, Contemporary Mathematics, OpenStax (Rice University). <https://openstax.org/books/contemporary-mathematics/pages/7-5-basic-concepts-of-probability>. "When you roll two dice, some outcomes (like rolling a sum of seven) are more likely than others (rolling a sum of twelve)." Fetched 2026-12-15.

[^2]: Two Dice, NRICH (University of Cambridge). <https://nrich.maths.org/problems/two-dice>. "$7$ (A=$1$ and B=$6$; A=$2$ and B=$5$; A=$3$ and B=$4$; A=$4$ and B=$3$; A=$5$ and B=$2$; A=$6$ and B=$1$)" Fetched 2026-12-15.

[^3]: Two Dice, NRICH (University of Cambridge). <https://nrich.maths.org/problems/two-dice>. "$12$ (A=$6$ and B=$6$)" Fetched 2026-12-15.

[^4]: 7.5 Basic Concepts of Probability, Contemporary Mathematics, OpenStax (Rice University). <https://openstax.org/books/contemporary-mathematics/pages/7-5-basic-concepts-of-probability>. "Empirical probabilities aren’t exact, but when the number of previous replications is large, we expect them to be close." Fetched 2026-12-15.

[^5]: Choking Prevention for Babies & Children, American Academy of Pediatrics (HealthyChildren.org). <https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx>. "Young children can choke easily on food or small objects that they can reach." Fetched 2026-12-15.
