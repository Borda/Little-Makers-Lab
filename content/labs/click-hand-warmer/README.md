# 🔥 Click hand warmer

Ages 7–12, about 20 minutes. Which corner of a reusable hand warmer turns white last after the metal disc inside it clicks, and how many seconds does that take? The child chooses where the disc lies, numbers the corners, times the white and feels the pad warm up without any flame or hot water. The [mixing water](../mixing-water/README.md) lab shows heat passing from warm water to cold water until both match. Here no warm source touches the pad: the heat was already stored in the liquid and is released as it sets.

## 🧪 Family trial

Use a table indoors. Provide one reusable sodium acetate hand warmer with a metal disc inside, one sheet of A4 paper, a pencil, a 30 cm ruler, a stopwatch or phone timer and one sock or a 25 × 25 cm cloth. The adult needs a pot of water for the reset.

1. The child lays the pad on the paper, traces round it and numbers the corners of the outline 1–4.
2. The child slides the disc through the film to a chosen place and writes a guess for the last corner, the time in seconds and the warmth. Some pads hold the disc in place, and then it stays there.
3. The child picks up the pad, bends the disc with both thumbs until it clicks, lays the pad back on the outline and starts the stopwatch.
4. The child stops the watch when the last corner turns white, covers the pad with the sock and lays a palm on it.
5. The adult resets the pad as the maker describes, usually by simmering it in a pot of water until every crystal has dissolved, then lets it cool undisturbed before the child touches it again. The 20 minutes leave out this reset, because it prepares the pad for the next trial.

The child reads the time off the pad instead of copying the edge of the white at fixed moments, because the edge keeps moving while the child draws and pads differ in speed. The time to lay the pad down is lost from the reading, so compare trials only roughly.

Repeat the trial once more with a second pad or after the reset before drawing conclusions. A pad that was disturbed while cooling, a disc bent only slightly and a cold room change the timing. Read the maker's instructions for the pad you use. Different pads differ in size, the time they take to set and how warm they get, so the table records what the child saw rather than expected values.

**Why it warms.** In the pad, the liquid sodium acetate solution stays liquid even though it is below its normal setting temperature. Bending the disc makes a first crystal. Liquid sticks to that crystal and sets, so the solid spreads out from the disc and reaches a far corner later than a near one. Setting gives off heat. [Wikipedia on sodium acetate](https://en.wikipedia.org/wiki/Sodium_acetate) describes the same sequence: the solution cools to room temperature without crystals, a nucleation centre forms when the disc is pressed, and crystallisation is exothermic. It also describes resetting the pack in boiling water until the crystals dissolve. That page gives the melting point of sodium acetate trihydrate as 58–58.4 °C. The card states the cause and leaves the timing and the feel for the child to observe. The puddle comparison on the card holds for the same reason: freezing water also gives off heat.

**Safety.** The reset in boiling water and the hot pad afterwards are adult jobs. The adult touches the pad first and the child feels the warmth through a sock. Never pierce or cut the pad and never heat it any other way than the maker allows. The disc and any broken parts are small, so keep them away from children under three. These are design choices for this card, taken from the maker's usual instructions and not from a standard. Check the instructions of the pad you buy.

**Estimated budget.** Allow about CZK 60–100 for one reusable hand warmer, which is a planning estimate with no price survey. Paper, pencil, sock, ruler, stopwatch and pot are borrowed or in the house.

## 📐 Geometry

The [model](scripts/click_hand_warmer.py) reads [centimetres](dimensions.yaml). Running `make model click-hand-warmer` measured the following.

| Part           | Measured                                                      |
| -------------- | ------------------------------------------------------------- |
| Pad            | 12 × 8 × 1.1 cm with 0.45 cm rounded edges                    |
| Metal disc     | 3 cm across, 2.00 cm from the end and 2.50 cm from both sides |
| Pencil outline | 12.6 × 8.6 cm, 0.3 cm clear of the pad on each side           |
| A4 sheet       | 29.7 × 21 cm, 5.85 cm clear of the pad on the tightest side   |
| Cloth          | 25 cm square; wrapping needs 20.2 cm round and 14 cm along    |
| Ruler          | 30 cm, longer than the 12 cm pad                              |

The pad size is a design choice. A bought pad has its own size, so the card tells the child to trace round the pad they have. The checks establish static fit only. The time the pad takes to set, its temperature, how long it stays warm and a child following the card need a physical trial. No such trial is recorded.

## 🔬 Checked science

- A reusable hand warmer makes heat when the sodium acetate in its supersaturated solution crystallises.[^1] The click of the metal disc starts it.[^2]
- Freezing gives off heat, which is why a freezing puddle warms its surroundings a little.[^3] The warmer is a salt solution that sets, not water, so the card uses the puddle only as a comparison.
- Small parts can block a child's airway, so the card says not for children under 3.[^4] The source names marbles, beads and button batteries, not the disc, so this is a precaution.
- Reset by simmering in boiling water, as the maker describes: unable to verify. No allowed source found for the reset or for the 58 °C melting point of sodium acetate trihydrate; the family should follow the instructions of the pad they buy.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Ice on cue*. Set the suggested age to 7–12 instead of 6–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies and explanation.
- **v2.0** — Add family play and discovery tasks to *Click hand warmer* and revise the trial instructions.
- **v1.2** — Transfer the visible front to a separate sketch and show the pad changing over time.
- **v1.1** — Brighten the opening render.
- **v1.0** — Introduce *Click hand warmer* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Chemistry 2e, section 11.3 Solubility, OpenStax. <https://openstax.org/books/chemistry-2e/pages/11-3-solubility>. "This hand warmer produces heat when the sodium acetate in a supersaturated solution precipitates." Fetched 2026-12-15.

[^2]: Chemistry 2e, section 11.3 Solubility, OpenStax. <https://openstax.org/books/chemistry-2e/pages/11-3-solubility>. "Precipitation of the solute is initiated by a mechanical shockwave generated when the flexible metal disk within the solution is “clicked.”" Fetched 2026-12-15.

[^3]: Chemistry 2e, section 10.3 Phase Transitions, OpenStax. <https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions>. "The reciprocal process, freezing, is an exothermic process". Fetched 2026-12-15.

[^4]: How to stop a child from choking, NHS. <https://www.nhs.uk/baby/first-aid-and-safety/first-aid/how-to-stop-a-child-from-choking/>. "are just the right size to get stuck in a child's airway and cause choking". Fetched 2026-12-15.
