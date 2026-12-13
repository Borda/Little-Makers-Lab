# 🎲 Galton board with marbles

Use the same marble and start above four staggered rows of caps. Predict the leading bin, tally each arrival and revisit the ranking at 10, 20 and 30 cumulative finishes. Keep the slope and board fixed. This differs from the [marble diverter](../marble-diverter/README.md), where the child selects a route by moving a gate, and from [dice sums](../dice-sums/README.md), where pairs of dice produce the counts.

## 💡 Science and preparation

- [Cornell probability lecture](https://courses.cit.cornell.edu/info2950_2018sp/lec7.pdf) and the [Science Playground Galton board](https://science-playground.com/exhibits/ma-galton-board) illustrate how different left/right paths can reach the same bin. For four ideal rows with equally likely, independent turns, the path counts are 1, 4, 6, 4 and 1. The tilted cardboard board has a wide-track, reusable marble and bottle-cap obstacles. A small sample may have a different leader. Sideways tilt, unequal caps or skipped rows can also change the frequencies. The line drawing shows example routes.
- Prepare the board indoors on a stable table. Place the board and its book inside a rimmed tray. An adult supervises release and retrieval and keeps the marble away from young children. Stop if it escapes or any cap loosens. If the marble stops on the board, clear it and repeat that release before tallying. A carefully reused single marble limits loose pieces. See the [CPSC guidance on small balls and marbles](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs).
- Materials estimate: CZK 10–30 for tape and one ordinary glass marble, using reused cardboard and caps. The tray, book, scissors and ruler are household tools. No purchases recorded.

## 📐 Verification

`make model galton-board` measured a 1.70 cm minimum cap clearance and a 4.20 cm minimum bin width for the 1 cm marble. The 4 cm book sets an 8.8° nominal incline. The finished artwork shows the board inside the tray. The comparison shows the release mark, centred stagger and bin positions. Czech vector and illustrated cards were checked as single A4 pages. Trial frequencies, repeatability, print legibility and child use need physical proof.

## 📝 Changelog

- **v1.0** — Introduce *Galton marble board* with Czech and English instructions, printable illustrations and a 3D assembly model.
