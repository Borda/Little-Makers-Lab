# 🧶 Cardboard loom

What changes when the weft misses one dip? In this 30-minute estimate for ages 7–12, count the longest run of blue strands crossed on top by a single orange strand. A change to one crossing can join separate visible stretches. The hook-and-loop card in this chapter explores a different mechanism, the grip of paired surfaces.

## 🧪 Family trial

Use an indoor table. An adult cuts the cardboard, yarn and tape. Keep the short strands loose while handling them and put away offcuts. Stop if the tape lifts. Secure it before continuing.

1. Position the seven blue warp strands 2 cm apart, starting 2 cm from the left edge. Tape the top ends together on the card. Straighten the strands gently and tape the bottom ends. Leave enough give to lift each strand with a fingertip.
2. Read the row instructions and predict each maximum before weaving. Keep the same face up, the same blue spacing and three equal orange wefts. Work each row from the left and leave the rows separate.
3. Compare the top and bottom rows. They start the same way and differ only at the fourth strand, where the bottom row skips one dip. The middle row shows the ordinary reversal between adjacent rows. Count consecutive crossings where orange is on top, excluding the loose ends. For the oldest group, weave the bottom row again and skip two dips. Skipping the second and fourth gives a run of five, the second and sixth a run of three, so the choice changes the result.

If a strand slips, have an adult snip 5 mm into the edge at its mark, tuck the end in and tape as before. The template offers the loom outline for tracing, the slits, a 16 cm shuttle of thin card that reaches past all seven strands and the three paths. The model checks the taped front runs. Slit grip and shuttle clearance need a physical trial.

The family trial is pending. Check whether a child can lift the taped warp, tell which yarn is on top and count a stretch without counting the gaps. Record any help needed. No strength or durability claim follows from the count.

## 📐 Model

The [model](scripts/cardboard_loom.py) uses the [cut lengths](dimensions.yaml) and allows for yarn bending at the crossings. The card measures 16 × 10 cm. Seven 10 cm blue strands and three 16 cm orange strands are shown with an illustrative diameter of 0.3 cm. Two 15 cm tape strips follow the blue strands at the ends.

`make model cardboard-loom` checked 2 cm between warp centres, contact at all 21 crossings and tape coverage at 14 ends. The orange strand passes above blue positions 1, 3, 5 and 7 in the top row, 2, 4 and 6 in the middle, and 1, 3, 4, 5 and 7 at the bottom. The corresponding longest runs are 1, 1 and 3 strands. The opening scene then shows two woven rows and lays the third strand in front of the card, so the picture does not give away the count. The static scene leaves yarn stretch, grip and handling untested.

## 🧰 Supplies and sources

Allow an estimated CZK 0–20 in consumed materials with a reused box, leftover yarn and household tape. Borrow scissors, a ruler and a pencil. No purchase or local price check is recorded.

- The [Utah Museum of Fine Arts rug activity](https://umfa.utah.edu/third-saturday-online/rug-weaving/) explains the alternating warp and weft. This version uses three individual lengths and taped ends to isolate a single change without a needle or notches.
- An adult makes all cuts because stiff cardboard can be hard for a child to cut.

## 🔬 Checked science

- The warp is the set of strings that run up and down on the loom.[^1]
- Weaving moves the weft over and under each warp string in turn.[^2]
- Each row of weft goes over different warp strings than the row before it.[^3]
- Skipped threads draw slanted lines on jeans. Staggered skips make the diagonal line of a twill,[^4] and jeans are a twill.[^5]
- Leaving out one dip joins two visible stretches. This follows from the drawn path and the model checks it. The count of the longest run is our own measure.

## 📝 Changelog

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
