# 🟧 Tile pattern

Which gap takes the dot? A child finds the shortest repeating group in a row of paper tiles and uses it to predict three missing marks. Allow about 20 minutes for ages 4–12 with an adult. Timing and age suitability are estimates.

## 🧪 Family trial

1. Work indoors at a clear table. An adult cuts a 10 × 10 cm orange scrap and a 10 × 20 cm teal scrap into 5 cm squares, then puts the scissors away. Draw a large black dot on each of the four orange tiles and a plus-shaped cross on each of the eight teal ones. The marks keep the two types distinct in greyscale.
2. Copy the illustrated row, leaving positions 7, 9 and 11 empty. Set the three loose tiles below it. Count all twelve places from the left, including the gaps. Pause and rebuild from the picture if a tile slips. Help younger children by pointing to each place as they count.
3. Keep the row fixed while the child draws guesses for positions 9, 7 and 11, in that order. Recording all three first prevents the number of tiles left from giving away the last answer.
4. Fill the gaps and split the row into four consecutive groups of three. Place the groups one below another without changing the order. Compare each column with the first group. Correct mismatches and draw the verified marks next to the guesses.

The first six tiles show two full repeats. A single mark cannot reproduce both shapes, and a two-tile repeat would put a dot in position 3. The shortest repeat is therefore a dot followed by two crosses. The answers in table order are cross, dot, cross. Moving the dot to the middle of every group changes position 11 from a cross to a dot.

## 📐 Geometry

The [model](scripts/tile_pattern.py) checks all twelve [paper squares](dimensions.yaml) against the tabletop and one another. Each measured 5 × 5 × 0.025 cm. At positions 9, 7 and 11, each measured gap was 5.50 cm. Centring a 5.00 cm spare leaves 0.25 cm on either side. Thickness and spacing are illustrative. The child only needs room for one tile in each gap.

The static scene shows the puzzle before any answers are placed. A physical build and a child trial are pending. Check whether a child can count the gaps, keep the order while making columns and record the results without a prompt.

## 🧰 Supplies and sources

Estimated additional cost is CZK 0 with coloured paper offcuts and a borrowed ruler, marker and scissors. No retail prices were checked.

- [NCETM, Pattern](https://www.ncetm.org.uk/classroom-resources/ey-pattern/) describes finding a repeating unit and spotting missing objects in ABB patterns. This activity pairs each colour with a mark and checks predictions by aligning groups.
- [Leicestershire Partnership NHS Trust, Let me cut with scissors](https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2) gives guidance on supervising cutting and putting scissors down before changing activities. In this activity the adult cuts all twelve squares.

## 🔬 Checked science

- The key to a pattern is its smallest repeating part, called the unit of repeat.[^1] Here the unit is a dot followed by two crosses.
- A pattern whose unit has two equal items and one different item, such as red, blue, blue, is a recognised pattern type (ABB).[^2] The source says it is harder than a plain alternating pattern.
- A child with scissors needs an adult watching all the time.[^3] The adult cuts all twelve squares here.
- Scissors are put down before the next activity.[^4]

## 📝 Changelog

- **v1.1** — Add checked-science sources on repeating patterns and reword the reason and scissors safety.
- **v1.0** — Introduce *Tile pattern* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Pattern, NCETM (National Centre for Excellence in Teaching Mathematics). <https://www.ncetm.org.uk/classroom-resources/ey-pattern/>. "The key aspect of understanding patterns is identifying the smallest part of the pattern, or the ‘unit of repeat’". Fetched 2026-12-15.

[^2]: Pattern, NCETM (National Centre for Excellence in Teaching Mathematics). <https://www.ncetm.org.uk/classroom-resources/ey-pattern/>. "ABB is more challenging because they have two items within the same unit of repeat, e.g. red, blue, blue; red, blue, blue…". Fetched 2026-12-15.

[^3]: Let me cut with scissors, Leicestershire Partnership NHS Trust. <https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2>. "Children with scissors should be supervised at all times." Fetched 2026-12-15.

[^4]: Let me cut with scissors, Leicestershire Partnership NHS Trust. <https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2>. "Scissors should be put down before moving onto the next activity." Fetched 2026-12-15.
