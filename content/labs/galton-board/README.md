# 🎲 Galton board with marbles

Use the same marble and start above four staggered rows of caps. Predict the leading bin, tally each arrival and revisit the ranking at 10, 20 and 30 cumulative finishes. Keep the slope and board fixed. This differs from the [marble diverter](../marble-diverter/README.md), where the child selects a route by moving a gate, and from [dice sums](../dice-sums/README.md), where pairs of dice produce the counts.

## 💡 Science and preparation

- [Cornell probability lecture](https://courses.cit.cornell.edu/info2950_2018sp/lec7.pdf) and the [Science Playground Galton board](https://science-playground.com/exhibits/ma-galton-board) illustrate how different left/right paths can reach the same bin. For four ideal rows with equally likely, independent turns, the path counts are 1, 4, 6, 4 and 1. The tilted cardboard board has a wide-track, reusable marble and bottle-cap obstacles. A small sample may have a different leader. Sideways tilt, unequal caps or skipped rows can also change the frequencies. The line drawing shows example routes.
- Prepare the board indoors on a stable table. Place the board and its book inside a rimmed tray. An adult supervises release and retrieval and keeps the marble away from young children. Stop if it escapes or any cap loosens. If the marble stops on the board, clear it and repeat that release before tallying. A carefully reused single marble limits loose pieces. See the [CPSC guidance on small balls and marbles](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs).
- Materials estimate: CZK 10–30 for tape and one ordinary glass marble, using reused cardboard and caps. The tray, book, scissors and ruler are household tools. No purchases recorded.

## 📐 Verification

`make model galton-board` measured a 1.70 cm minimum cap clearance and a 4.20 cm minimum bin width for the 1 cm marble. The 4 cm book sets an 8.8° nominal incline. The finished artwork shows the board inside the tray. The comparison shows the release mark, centred stagger and bin positions. Czech vector and illustrated cards were checked as single A4 pages. Trial frequencies, repeatability, print legibility and child use need physical proof.

## 🥚 Standing toothpick board

The optional [standing board sheet](drawings/craft.svg) adds a 3D board that stands up by itself. Toothpicks replace the caps and a row of egg-carton cups replaces the tally marks: the beads stay in the cups, so each pile shows the count. The card route is unchanged apart from three edits. The third challenge now asks which cup wins on the standing board, replacing the 5 mm start shift. The adult box adds the small-parts sentence. The craft hint ends by asking the child to compare with the card board. To keep the card on one A4 page, the Czech explanation drops the word *různých* and the second English challenge names bins 1 and 5 instead of the two outer bins.

- The sheet prints a full-size template (6.6 × 12.8 cm), the 5 × 5 cm calibration square and four pictures. The template's top edge goes on the top edge of a second 23 × 30 cm board. It marks the start 4 cm down and ten dots 1.8 cm apart from 6 cm down.
- 🧑 An adult pushes a toothpick through each dot until 1 cm shows at the back and snips off both points. The back ends are taped over.
- Two right-triangle fins, 15 × 26 cm with a 30 cm slanted edge, are taped behind the long edges, so the face leans at 60°. Side rims 2 cm tall run from the top down to a line 25 cm from the top.
- 🧑 An adult cuts one row of five cups from an egg carton. The row is taped at the 25 cm line with each cup's back wall flat on the face. Four 2 × 15 cm strips fan out from under the four bottom toothpicks to the walls between the cups. The child marks the strip ends from the carton itself, so a different cup spacing still works.
- Picture 3 draws each cup's opening at the top. Picture 4 rings one cup and enlarges it from the side: its back wall lies flat on the face, its opening faces up the board towards the toothpicks, and a tape tab runs from the face over the rim.
- The board stands in the rimmed tray. The child drops 30 round 1 cm beads one at a time from the start mark, then counts the beads in each cup and compares the counts with the card board's 30 finishes. The cup counts should add up to 30, which also shows that no bead is missing.

The toothpicks sit closer together than the caps for a geometric reason. A toothpick is only 0.2 cm thick. A bead that slides off the side of one toothpick has to meet a toothpick in the next row. For a 1 cm bead this needs a spacing below 2 × (1 + 0.2) = 2.4 cm. At the card's 4.5 cm spacing a bead could miss the next row. This is a geometry rule, not a measured result.

Model results from `make model galton-board`. The script builds the standing board beside the card board for the narrowest and widest assumed cup spacing and hides it from renders, so the opening image is unchanged. The cups are modelled as smooth cone frustums 3 cm across at the base and 3 cm deep, with a 0.5 cm web between neighbours.

| Check                                          | Cups 4.5 cm apart | Cups 5 cm apart |
| ---------------------------------------------- | ----------------- | --------------- |
| Lean set by the fins (degrees)                 | 60.0              | 60.0            |
| Slanted fin edge (cm)                          | 30.02             | 30.02           |
| Gap between toothpicks (cm)                    | 1.60              | 1.60            |
| Narrowest fan channel (cm)                     | 1.50              | 1.50            |
| Bead along a side rim, inside the end cup (cm) | 0.25              | 1.50            |
| Lowest point of a cup above the tray (cm)      | 1.82              | 1.78            |
| Beads one cup holds (count, 0.55 packing)      | about 31          | about 35        |
| Footprint across × front to back (cm)          | 23.0 × 17.0       | 24.5 × 17.1     |

- Toothpicks: 6.5 cm long with 0.5 cm snipped from each end. Each stands 4.25 cm out in front and 1 cm out at the back. The 1.8 cm spacing is below the 2.4 cm strike limit and leaves 1.6 cm for a 1 cm bead.
- Fan: the four strips need 13.6 to 14.3 cm, so each comes from a 15 cm strip. Every channel stays at least 1.5 cm wide.
- Cups: each back rim sits on the face, and each opening tilts back towards it. The bead counts ignore that tilt and are only an estimate. With 5 cm spacing the row is 24.5 cm long, so the end cups reach 0.75 cm past each side of the face.
- Tray: the stand fits inside the 28.8 × 38.8 cm tray floor.

Safety: toothpicks and beads are small parts. The adult snips the toothpick points, tape covers the back ends, the beads stay in the tray and are counted back after play. The sheet uses tape only. Estimated extra cost is a pack of toothpicks and a bag of round 1 cm beads, with reused cardboard and an egg carton, within CZK 50–200. No prices have been checked.

Open limits: cup spacing, shape and depth vary between cartons and are assumptions. Whether beads stay on a 60° face, hop over the 2 cm strips or the toothpick tips, whether the toothpicks hold in the card, and how the counts spread all need a physical build and a child trial. The end-cup margin with 4.5 cm cups is only 0.25 cm. The model predicts no winner. The full-size template follows `dimensions.yaml` and must be redrawn if the spacing changes.

## 🔬 Checked science

- At every peg a ball goes left or right like a coin toss, and only one path leads to each outside column (the same way every time). [^1] [^2]
- With 4 rows of pegs the five bins are reached by 1, 4, 6, 4 and 1 of the 16 equally likely paths. [^3] The ideal board has fair, independent turns. The cardboard board has a wide-track marble and bottle-cap obstacles, so real counts only approach these shares.
- The middle bin wins most often because more paths lead there, but with few balls luck decides. [^4] [^5] The card shows 10, 20 and 30 finishes, so the leader can still differ from the ideal.
- A marble can be swallowed and can cause choking, so keep it away from young children and store it after play. [^6]

## 📝 Changelog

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
