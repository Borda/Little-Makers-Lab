# 🎲 Galton board with marbles

Turn a box lid into a small marble game. Release one marble from the same mark above four staggered rows of pinned caps. Predict the leading bin, tally each run and look at the ranking again after 10, 20 and 30 runs. Keep the slope and the board fixed. This differs from the [marble diverter](../marble-diverter/README.md), where the child selects a route by moving a gate, and from [dice sums](../dice-sums/README.md), where pairs of dice produce the counts.

## 💡 Science and preparation

- [Science Playground’s Galton board](https://science-playground.com/exhibits/ma-galton-board) and a [Cornell probability lecture](https://courses.cit.cornell.edu/info2950_2018sp/lec7.pdf) illustrate how different left/right paths reach the same bin. For four ideal rows with equally likely, independent turns, the path counts are 1, 4, 6, 4 and 1. A small sample may have a different leader. Sideways tilt, unequal caps or skipped rows can also change the counts. The card’s route sketches show the one path to an edge bin and the six paths to the middle, with the rows drawn closer together than on the board.
- The full activity suits ages 7–12. The adult pierces ten caps together with the lid floor, about 10 minutes with a slow start. The child cuts, folds, glues, pins, tapes, runs the test and counts. A quick 12-year-old needs about 45 minutes and a slow 7-year-old about 95, with 30 runs and clearing up included. These are desk estimates.
- Work indoors on a stable table. The lid walls keep the marble in. Keep the marble away from young children. If it jumps out, pick it up at once. If it stops on the board, do not count the run. See the [CPSC guidance on small balls and marbles](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs).
- Materials estimate: CZK 30–70 for ten split pins, tape and one ordinary glass marble, using a reused lid, card and caps. The book, awl, scissors, ruler and clay are household tools. No purchases recorded.

## 🛠️ Build choices

- The box lid is the board and the outer wall in one piece, so no wall has to be cut or joined. It must measure at least 21 × 30 cm inside. A longer or wider lid also works, because the template is placed from the lower wall and centred between the side walls.
- The [printed sheet](drawings/craft.svg) holds a full-size template with the start mark, ten cap circles and four divider marks, a small template for the standing board and the 5 × 5 cm calibration square. One 8 cm divider square, laid against the lower wall, sets the place of the template. Without a printer, the third building picture gives every length.
- The adult pushes the awl through a cap standing on its circle and through the lid below into clay. One push makes both holes, so they line up even when the hole misses the middle of the cap. The child pins that cap before the next one is pierced.
- A 20 mm split pin holds each cap. The legs lie flat below the lid under one strip of tape for each row. A worn cap can be replaced.
- Each divider is an 8 cm square of thin card, folded in half and then back to the ridge. This makes a double wall 2 cm high with a 2 cm foot on each side. The unprinted face ends up inside the wall and below the feet, so glue touches bare card only. All folds are made before gluing.
- Troubleshooting covers a cap that rocks on open pin legs and a crooked book, which tilts the game sideways and sends nearly all runs to one edge.

## 📐 Verification

`make model galton-board` checks the smallest lid, 21 × 30 cm inside. The gap between caps is 1.70 cm, and still 1.42 cm if two neighbours each shift by 1.4 mm on a loose pin, so a marble of 1 to 1.4 cm passes. There are 2.35 cm beside the outer caps, bins at least 3.65 cm wide and 1.10 cm between the last caps and the dividers. A 1.4 cm marble cannot cross between bins there. A 1 cm marble could squeeze through sideways. The start mark lies 3.0 cm below the top wall. The 4 cm book sets an 8.8° nominal incline. Trial frequencies, repeatability, the hold of the glue and pins, the 0.5 mm step at the edge of a glued foot and child use need a physical build.

## 🥚 Standing toothpick board

The optional extension page builds a board that stands up by itself. Toothpicks replace the caps and a row of egg-carton cups replaces the tally marks, so each pile of beads shows the count. It has its own supplies, needs far more adult help than the card and stays outside the card’s age promise and time.

- The small template marks the start 4 cm down and ten dots 1.8 cm apart from 6 cm down. An adult pushes a toothpick through each dot until 1 cm shows at the back and snips off both points. The back ends are taped over.
- Two right triangles, 15 × 26 cm with a 30 cm slanted edge, are taped behind the long edges, so the face leans at 60°.
- An adult cuts one row of five cups from an egg carton. It is taped at the line 25 cm from the top with the openings up. Folded 25 × 4 cm strips make the side walls and four folded 15 × 4 cm strips fan out from the bottom toothpicks to the gaps between the cups.
- The child drops 30 round 1 cm beads one at a time, counts each cup and compares the counts with the card board. The counts should add up to 30, which also shows that no bead is missing.

A bead that slides off one toothpick has to meet a toothpick in the next row. For a 1 cm bead this needs a spacing below 2 × (1 + 0.2) = 2.4 cm. This is a geometry rule, not a measured result.

Model results from `make model galton-board`. The script checks the standing board for the narrowest and widest assumed cup spacing and hides it from renders. The cups are modelled as smooth cone frustums 3 cm across at the base and 3 cm deep, with a 0.5 cm web between neighbours.

| Check                                       | Cups 4.5 cm apart | Cups 5 cm apart |
| ------------------------------------------- | ----------------- | --------------- |
| Lean set by the triangles (degrees)         | 60.0              | 60.0            |
| Gap between toothpicks (cm)                 | 1.60              | 1.60            |
| Narrowest fan channel (cm)                  | 1.75              | 1.75            |
| Bead along a side wall, inside end cup (cm) | 0.05              | 1.30            |
| Lowest point of a cup above the tray (cm)   | 1.82              | 1.78            |
| Beads one cup holds (count, 0.55 packing)   | about 31          | about 35        |
| Footprint across × front to back (cm)       | 23.0 × 17.0       | 24.5 × 17.1     |

Safety: toothpicks and beads are small parts. The adult snips the points, tape covers the back ends, the beads stay in the tray and are counted back after play. Estimated extra cost is a pack of toothpicks and a bag of beads, within CZK 50–200. No prices have been checked.

Open limits: cup spacing, shape and depth vary between cartons. With 4.5 cm cups a bead running along the side wall lands only 0.05 cm inside the end cup. Whether beads stay on a 60° face, whether the toothpicks hold in the card and how the counts spread need a physical build and a child trial.

## 🔬 Checked science

- At every peg a ball goes left or right like a coin toss, and only one path leads to each outside column (the same way every time). [^1] [^2]
- With 4 rows of pegs the five bins are reached by 1, 4, 6, 4 and 1 of the 16 equally likely paths. [^3] The ideal board has fair, independent turns. The cardboard board has a wide-track marble and bottle-cap obstacles, so real counts only approach these shares.
- The middle bin wins most often because more paths lead there, but with few balls luck decides. [^4] [^5] The card shows 10, 20 and 30 finishes, so the leader can still differ from the ideal.
- A marble can be swallowed and can cause choking, so keep it away from young children and store it after play. [^6]
- With two dice a sum of 7 is more likely than a sum of 12. [^7] A 12 comes from a single pair [^8] and a 7 from six pairs by our own count.

## 📝 Changelog

- **v5.0** — Rebuild *Galton marble board* in a box lid. Pin the caps through the lid, fold double dividers with two glued feet and place the template with a divider square. Drop the tray, set the marble to 10–14 mm and the time to 45–95 minutes. Redraw the guide, the template and the troubleshooting and update the model.
- **v4.0** — Add a simpler start and a link to *Marble track switch*. Set the suggested age to 7–12 instead of 8–12. Set the time to 60 minutes instead of 45. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Galton marble board* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Standing toothpick board*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.1** — Add checked-science sources, raise difficulty to advanced and redraw the build-3 divider illustration.
- **v1.0** — Introduce *Galton marble board* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Galton Board, Science Playground. <https://science-playground.com/exhibits/ma-galton-board>. "At every peg a ball goes left or right, like a coin toss." Fetched 2026-12-15.

[^2]: Galton Board, Science Playground. <https://science-playground.com/exhibits/ma-galton-board>. "Only one path leads to each outside column (left every time, or right every time)." Fetched 2026-12-15.

[^3]: Galton Board, Science Playground. <https://science-playground.com/exhibits/ma-galton-board>. "the five columns get 1, 4, 6, 4 and 1 of them." Fetched 2026-12-15.

[^4]: Galton Board, Science Playground. <https://science-playground.com/exhibits/ma-galton-board>. "most balls end up near the middle, since there are far more ways to get there." Fetched 2026-12-15.

[^5]: Galton Board, Science Playground. <https://science-playground.com/exhibits/ma-galton-board>. "with so few, luck decides." Fetched 2026-12-15.

[^6]: Small Parts and Choking Hazard Labeling FAQs, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs>. "because those children could choke on the small part, balloon pieces, small ball, or marble." (WebFetch only; the site refuses scripted downloads.) Fetched 2026-12-15.

[^7]: 7.5 Basic Concepts of Probability, Contemporary Mathematics, OpenStax (Rice University). <https://openstax.org/books/contemporary-mathematics/pages/7-5-basic-concepts-of-probability>. "When you roll two dice, some outcomes (like rolling a sum of seven) are more likely than others (rolling a sum of twelve)." Fetched 2026-12-24.

[^8]: Two Dice, NRICH (University of Cambridge). <https://nrich.maths.org/problems/two-dice>. "$12$ (A=$6$ and B=$6$)" Fetched 2026-12-24.
