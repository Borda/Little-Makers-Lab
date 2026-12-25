# 🧶 Cardboard loom

What changes when the weft misses one dip? In this 35–70-minute estimate for ages 7–12, build a small loom to keep, then count the longest run of blue strands crossed on top by a single orange strand. A change to one crossing can join separate visible stretches. The hook-and-loop card in this chapter explores a different mechanism, the grip of paired surfaces.

## 🧪 Family trial

Use an indoor table. An adult cuts the box cardboard, the two bars and the 14 notches. The child cuts the yarn, tape and thin-card shuttle, marks the card, glues the bars, winds the yarn and weaves. Keep the yarn loose while handling it and put away offcuts. Wind it round the card only, never round a finger or hand.

1. Snip the notches while the card is a single flat layer, then glue the bars 1 cm from the long edges so that every notch stays free. The first yarn end is taped behind notch 1. The yarn runs over both bars in front and passes behind the card only from one notch to the next. Pull it straight without bending the card.
2. Read the row instructions and predict each maximum before weaving. Keep the same face up, the same blue spacing and three equal orange wefts. Work each row from the left and leave the rows separate. The shuttle carries one strand along the whole row, so its path can be checked before it is pulled through.
3. Compare the top and bottom rows. They start the same way and differ only at the fourth strand, where the bottom row skips one dip. The middle row shows the ordinary reversal between adjacent rows. Count consecutive crossings where orange is on top, excluding the loose ends. For the oldest group, weave the bottom row again and skip two dips. Skipping the second and fourth gives a run of five, the second and sixth a run of three, so the choice changes the result.

To reset, pull out the orange strands. The blue yarn stays on the loom for the next pattern. If it jumps out of a notch, push it back to the bottom and stick tape over the notch from behind. The template offers the card outline with the notches and bar lines, one bar to trace twice, the shuttle and the three paths.

The family trial is pending. Check whether the notches grip the yarn in use, whether the yarn holds the bars down before the glue is dry, whether the shuttle slides under the blue strands without help, and whether a child can tell which yarn is on top. Record any help needed and the real time. No strength or durability claim follows from the count.

## 📐 Model

The [model](scripts/cardboard_loom.py) uses the [cut lengths](dimensions.yaml) and allows for yarn bending at the crossings. The card measures 16 × 10 × 0.3 cm and each bar 16 × 1 × 0.3 cm. One blue yarn of 120 cm and three orange strands of 20 cm are shown with an illustrative diameter of 0.3 cm. The orange ends hang over both sides.

`make model cardboard-loom` checked 2 cm between the blue strands and contact at all 21 crossings. The blue yarn needs 94.4 cm through 14 notches with two taped ends of 4 cm, so about 25 cm are spare. The bars leave 0.3 cm under the blue yarn for a 0.05 cm shuttle, keep clear of the notches and leave room for three rows. The orange strand passes above blue positions 1, 3, 5 and 7 in the top row, 2, 4 and 6 in the middle, and 1, 3, 4, 5 and 7 at the bottom. The corresponding longest runs are 1, 1 and 3 strands. The opening scene shows two woven rows and the third strand on the shuttle in front of the card, so the picture does not give away the count. The static scene leaves yarn stretch, grip, glue and handling untested.

## 🧰 Supplies and sources

Allow an estimated CZK 0–20 in consumed materials with a reused box, a cereal box, leftover yarn and household glue and tape. Borrow scissors, a ruler and a pencil. No purchase or local price check is recorded.

- The [Utah Museum of Fine Arts rug activity](https://umfa.utah.edu/third-saturday-online/rug-weaving/) explains the alternating warp and weft. This version uses three individual lengths to isolate a single change.
- An adult cuts the box cardboard and the notches because stiff cardboard can be hard for a child to cut.

## 🔬 Checked science

- The warp is the set of strings that run up and down on the loom.[^1]
- Weaving moves the weft over and under each warp string in turn.[^2]
- Each row of weft goes over different warp strings than the row before it.[^3]
- Skipped threads draw slanted lines on jeans. Staggered skips make the diagonal line of a twill,[^4] and jeans are a twill.[^5]
- Leaving out one dip joins two visible stretches. This follows from the drawn path and the model checks it. The count of the longest run is our own measure.

## 📝 Changelog

- **v5.0** — Rebuild *Cardboard loom* as a loom to keep: one blue yarn wound through 14 notches and over two raised bars, and a thin-card shuttle that carries each orange strand. Replace the loose-notch remedy, add a build step, and redraw the template and pictures. Set the time to 35–70 minutes.

- **v4.0** — Add a simpler start and a link to *Fabric on the bias*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.

- **v3.0** — Add the printable *Loom, shuttle and patterns* sheet and revise the illustrated instructions.

- **v2.0** — Add family play and discovery tasks to *Cardboard loom* and revise the trial instructions.

- Drop cutting and craft supervision links and keep the practical notes.

- **v1.1** — Replace inaccessible sources for *Cardboard loom* and update the supporting notes.

- **v1.1** — Add checked-science sources and explain how a pattern forms in the reason.

- **v1.0** — Introduce *Cardboard loom* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Rug Weaving, Utah Museum of Fine Arts. <https://umfa.utah.edu/third-saturday-online/rug-weaving/>. "The warp is the set of strings that run vertical or up and down on the loom." Fetched 2026-12-15.

[^2]: Rug Weaving, Utah Museum of Fine Arts. <https://umfa.utah.edu/third-saturday-online/rug-weaving/>. "Weaving involves moving the yarn or weft alternating over and under each warp string." Fetched 2026-12-15.

[^3]: Rug Weaving, Utah Museum of Fine Arts. <https://umfa.utah.edu/third-saturday-online/rug-weaving/>. "Each row of weft changes which yarn it goes over" Fetched 2026-12-15.

[^4]: Weaving Patterns, National Park Service. <https://www.nps.gov/articles/000/weaving-patterns.htm>. "Twills can often be identified by the distinct diagonal line created by the staggered skips of the weft" Fetched 2026-12-24.

[^5]: Weaving Patterns, National Park Service. <https://www.nps.gov/articles/000/weaving-patterns.htm>. "Jeans are made from denim, a particular kind of cotton twill made with an indigo (dark blue) warp and white weft." Fetched 2026-12-24.
