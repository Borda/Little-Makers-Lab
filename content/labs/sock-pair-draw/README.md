# 🧦 Socks in the dark

## 🔍 Trial design

The child hides three blue and three red socks in an opaque paper bag, pulls out two unseen, looks for a pair, then adds a third. All three socks go back before the next round. Three rounds take about 8 minutes and the set-up about 3.

Counting the 15 possible handfuls of two socks gives a matching pair in 6, so two socks match in 2 of 5 rounds on average. All three rounds match with two socks in about 6 % of games and none match in about 22 %. Every one of the 20 possible handfuls of three holds a pair. The two columns therefore usually differ, and the third column never fails.

The two yellow socks belong only to the last challenge. A draw that stops at the first pair then needs two, three or four socks. Three different colours come first in about 32 % of draws, so eight draws show at least one draw of four socks in about 95 % of games.

With only blue socks in the bag, the first two always match. The easier start uses open eyes, so the child sees the third sock find its match.

The socks must feel alike, otherwise the child can sort them by touch. Use two pairs of each colour and leave one sock out. The bag stands on the floor, where a small child can reach the bottom. An opaque cloth bag also works. Consumables cost CZK 0, because everything goes back to the wardrobe. A family trial must still confirm the time, the reach into the bag and the wording for the youngest children.

## 📐 Geometry

Run `make model sock-pair-draw` from the repository root. The model checks a bag of 24 × 14 × 30 cm with 2 cm side pleats, six flat socks with a 15 cm foot and a height of 19 cm, and room for the two extra socks. It lists every handful of two and three socks and stops when three socks could miss a pair.

## 🔬 Checked science

- With two colours, three socks always hold two of the same colour, while two socks might not match.[^1]
- The same rule covers toys in boxes: with more things than boxes, one box holds at least two.[^2]

## 📝 Changelog

- **v1.1** — Redraw the walkthrough.
- **v1.0** — Introduce *Socks in the dark* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [MIT OpenCourseWare 18.200, Pigeonhole Principle](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/mit18_200_s24_lec01.pdf): "With three socks and only two colors, there must be two socks of the same color (but with 2 socks, you might not have a matching pair)." Fetched 2026-12-24.

[^2]: [MIT OpenCourseWare 18.200, Pigeonhole Principle](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/mit18_200_s24_lec01.pdf): "If m objects (or pigeons) are put in n boxes (or pigeonholes) and m > n, then at least one box contains more than one object." Fetched 2026-12-24.
