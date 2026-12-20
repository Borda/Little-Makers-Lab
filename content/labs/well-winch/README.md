# 🪣 Well winch

Wind line onto a crank-driven axle to bring a dry cup to the well's blue rim. Compare the number of turns from three measured depths. The clothesline pulley changes the direction of a pull, while this model winds and stores line on the axle. The card adapts the frame, crank and bucket in the workshop example for a dry tabletop with one lightweight cup. [DiscoverE's winch activity](https://discovere.org/engineering-activities/a-winch-lightens-the-load-instructor-guide/)

## 🧰 Setup

Keep the axle, line, cup and rim mark fixed. Start at the three marked distances with the full number of turns reset and count from the handle as a position reference. Keep one layer of cord and use the same winding direction each time. If the line overlaps during a run, unwind and repeat. [OpenStax’s wheel and axle example](https://openstax.org/books/physics/pages/9-3-simple-machines) relates the distance moved in one turn to the axle circumference. Here the cord winds in a single layer, so estimate the circumference at the centre of that layer.

At a dry indoor table, an adult pierces the holes and checks that the box is stable. Keep fingers clear of the moving shaft and stop if the frame shifts. Estimated cost for consumed card, tape and string is CZK 5–20 using a reused box and cup. Borrow the pencil, scissors, ruler and awl.

## 📐 Geometry

The model checked 4, 8 and 12 cm starting depths. The cup had 8.75, 4.75 and 0.75 cm of bottom clearance respectively and there was 3.10 cm between the cup handle and the axle at the rim. Recheck with `make model well-winch`. The figures describe design geometry. Cord grip, fit in reused cardboard, measured turn counts, child trials and the print check are pending.

## 🥫 Drum from a roll or can

The optional [drum sheet](drawings/craft.svg) threads a fatter drum onto the same pencil, so the child can compare turns with the drum width. The card route is unchanged. Its last challenge now asks for a guess with a roll drum, and the card footer links to the sheet.

- The drum is a toilet roll or a can narrower than 7 cm. An adult opens the can smoothly at both ends, checks both rims and tapes them. A can is never pierced.
- The full-size centring rings run from 4 to 7 cm across. Picture 2 shows the order: the child stands the drum on the rings, an adult cuts out the ring it covers, the child lays that paper disc on cereal-box card and draws round it twice, and an adult cuts out the two card discs and pierces each centre with the awl. The child tapes one disc to each end. Both pairs of scissors and the awl have the adult symbol beside them.
- The child pulls the pencil out, sets the drum between the walls and pushes the pencil back through wall, drum and wall. Tape round the pencil at both discs is meant to make the drum turn with it. This grip is untested.
- The line moves from the pencil to the top of the drum and hangs from its front, as it does on the pencil. An enlarged detail in picture 4 shows the line end taped to the front of the drum.
- The full-size dial is 3.4 cm across, so it sits inside the foot of the crank tab at any angle. At each 12 cm start the child sticks it in the middle of the crank disc with a tape loop, 0 at the top. The eighth marks show the part of a turn at the top.
- The child holds the crank while reading, because a loaded wide drum may turn back when released. This has not been tried.
- The adult box adds taping the can. The hint and picture 1 repeat that an adult opens the can smoothly and tapes the rims.

Model results from `make model well-winch`. The script threads each drum on the modelled pencil, checks it at the modelled holes and at the middle of the side, then hides it, so the opening image is unchanged.

| Check                                                       | Roll 4 × 10 cm   | Can 6.8 × 11 cm  |
| ----------------------------------------------------------- | ---------------- | ---------------- |
| Gap to each side wall (cm)                                  | 1.70             | 1.20             |
| Gap under the top of the box, line included (cm)            | 1.65             | 0.25             |
| Gap to the back wall, modelled holes / middle holes (cm)    | 4.25 / 2.75      | 2.85 / 1.35      |
| Cup past the open front, modelled holes / middle holes (cm) | 0.80 / 0.00      | 2.20 / 0.70      |
| Cup rim below the drum when it reaches the line (cm)        | 3.01             | 1.82             |
| Cup bottom above the box floor at the 12 cm start (cm)      | 0.75             | 0.75             |
| Turns from 4, 8 and 12 cm (count)                           | 0.31, 0.62, 0.93 | 0.18, 0.37, 0.55 |

- The bare pencil needs 1.41, 2.83 and 4.24 turns from the same starts. These counts assume one layer of line and no slip.
- The dial has 8 parts and keeps at least 0.2 cm from the tab foot. The 7 centring rings span both drum sizes in 0.5 cm steps.
- A can 7 cm wide leaves less than 0.2 cm under the top of the 26 cm box once the line is on it. Use the roll if the can is that wide.
- The sheet uses the values in `dimensions.yaml`. Redraw it if they change.

This is a geometry check. The roll and can sizes are design assumptions, and whether a given can opens at its base depends on the can. The card text asks for the holes in the middle of the side, while the model puts them 1.5 cm towards the opening. Both positions pass the drum check. Disc grip on the pencil, line slip on card or metal, measured turn counts, the print scale of the dial and rings and a child trial are pending. Reused rolls, cans and card keep the material cost at the card's CZK 5–20 estimate. No prices have been checked.

## 🔬 Checked science

- A hand crank on an axle with rope wrapped around it is a wheel and axle.[^1] The source gives the ideal force ratio of a wheel and axle. The card compares turns, not force, and keeps one layer of cord so the axle size stays the same.
- Each turn winds up about the same length of string: unable to verify. No allowed source stating the cord length per turn was found in two attempts. The card says "about" and asks for side-by-side winding, which keeps the layers from growing the axle.
- A bucket comes up from a well the same way: unable to verify. The source names a hand-powered windlass as a wheel-and-axle example but does not mention wells. Listed for the family.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Well winch* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Winch drum*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Replace inaccessible sources for *Well winch* and update the supporting notes.
- **v1.1** — Add a checked-science source on wheel and axle and reword the steps and prompts.
- **v1.0** — Introduce *Well winch* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "Any crank-operated device is an example of a wheel and axle." Fetched 2026-12-15.
