# 📣 Whistle round the corner

Ages 4–12 with an adult, about 30 minutes. How many of three calls and how many of three whistle blasts reach a friend who sits round a wall corner, from 15, 30 and 45 steps away? The child changes one thing, the kind of signal, and the friend shows the count with fingers. The [wall echo](../wall-echo/README.md) also counts sounds at three distances, but there the distance changes what the child hears of one clap. Here the distance stays fixed for both signals and the signal changes. [Sound direction](../sound-direction/README.md) asks where a sound comes from, not how far it carries.

## 🧪 Family trial

Use a garden or park beside a solid wall at least 12 m long and taller than an adult, such as the side of a house or a shed row, away from roads. A hedge or a fence with gaps does not stop sound well enough. Bring a plastic whistle without a cord, three pebbles or sticks from the ground (put them back afterwards) and a pencil. Plan about CZK 30 for a plastic whistle. Everything else is reused. This is an estimate with no purchase or price survey.

1. An adult picks the wall and counts 15, 30 and 45 child steps from the corner along the wall, about 1 m from it, with the child. The child puts a mark at each count.
2. The friend sits 3 steps from the corner and 1 m from the wall, round the corner, facing away from the building, so that the wall is between the friend and every mark. The friend raises one finger for each sound heard. The adult stands where both children are in view and tells the caller the count.
3. At the first mark the caller faces the corner and calls "Hello" three times with the same effort, then whistles three times. The listener shows the fingers after each set. Write both counts.
4. Repeat at the 30 and 45 step marks. Keep the caller, whistle, direction, effort, wall, listener's place and number of sounds the same. Only the signal changes.

Zero is a valid result, and so is three at every mark. In that case use the third challenge and add a mark further away. Voice effort, wind, traffic and birds change the result, so repeat a mark when something loud passes, and stop in strong wind or at dusk.

**Why it carries.** Sound is a shaking of the air that spreads away from the source and weakens with distance. A solid wall in the way leaves a quieter shadow behind it, and low sounds bend round an edge better than high ones (textbook acoustics, for example Rossing, Moore and Wheeler, *The Science of Sound*, not re-read for this card). A typical whistle puts its energy into a narrow band of high tones near the pitch the human ear hears best (ISO 226 equal-loudness contours). The card gives the cause and leaves the outcome to the child. A whistle is probably the louder signal at the same distance. Whether it is also heard more often round the corner is for the trial to show.

**Why three.** Three sounds make a short count the youngest child can show on one hand. The count of three is a design choice, not a standard signal. The card does not teach three blasts as a call for help or any other rule. The caller agrees the friend's signal (one finger per sound) before the test.

**Safety.** A plastic whistle is loud close to the ear, so it is blown away from people. The first mark is 15 steps from the corner by design. Hold the whistle in the hand without a neck cord. Keep a small whistle out of reach of children under three. Keep the children in sight, away from roads, and stop at dusk, in strong wind, in heavy traffic noise or if other people are disturbed. Check local rules for the site.

## 📐 Geometry

The [model](scripts/whistle_signal.py) reads [centimetres](dimensions.yaml). Running `make model whistle-signal` measured a 1,400 cm wall, 600 cm deep, with its south and east faces meeting at the origin. One step is taken as 45 cm. The marks lie 675, 1,350 and 2,025 cm from the corner on a line 120 cm south of the wall. The listener sits at 100 cm east and 135 cm north of the corner.

| Mark (steps) | Distance to corner (cm) | Straight gap to listener (cm) | Path round the corner (cm) | Line of sight to listener |
| ------------ | ----------------------- | ----------------------------- | -------------------------- | ------------------------- |
| 15           | 675                     | 816                           | 854                        | blocked by wall           |
| 30           | 1,350                   | 1,472                         | 1,523                      | blocked by wall           |
| 45           | 2,025                   | 2,140                         | 2,197                      | blocked by wall           |

The marks are drawn 40 cm wide so that they show in the opening view. Real pebbles are smaller. The nearest mark is 816 cm from the listener, more than the 675 cm ear gap. The adult at 300 cm east and 250 cm south of the corner sees every mark and the listener. The checks establish geometry only: a 12 m wall hides the listener from all three marks. Child step length varies, the surroundings of a real site differ and the loudness and audibility of voice and whistle need a physical trial. No sound measurement, family trial or child trial has been recorded.

## 🔬 Checked science

- Sound gets weaker with distance because its energy spreads over a larger area as it moves away from the source.[^1] The source describes an idealised spherical wave; outdoors wind, ground and the wall change the real numbers, which is why the card asks the child to measure.
- Low sounds bend round obstacles better than high ones.[^2] This is the reason a wall leaves a quieter shadow behind it, but the card does not say how much quieter, and a 12 m wall is a large obstacle, so whether the whistle or the voice is heard more often round the corner is left to the trial.
- The human ear is most sensitive to tones between about 2000 and 5000 Hz.[^3] Whether a plastic whistle sounds mainly in that range is unable to verify: no allowed source for the whistle's pitch was opened, so the card's remark that the whistle's sharp tone stands out remains a guess for the child to test.
- Loud sound close to the ear can damage hearing, so the whistle is blown away from people and the first mark is 15 steps away.[^4] The 15 steps is a design choice, not a measured safe distance.
- Strings and straps can strangle young children if they twist around the neck, so the whistle is held in the hand and has no neck cord.[^5]
- Small parts can choke young children, so keep a small whistle out of reach of children under three.[^6]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Whistle round the corner* and revise the trial instructions.
- **v1.1** — Show how the adult relays separate counts around the corner and when the listener resets.
- Replace the neck-cord source and cite the small-parts precaution.
- **v1.0** — Introduce *Whistle round the corner* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 17.3 Sound Intensity, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/17-3-sound-intensity>. "the energy of the sound wave is spread over a larger area as distance increases, so the intensity decreases" Fetched 2026-12-15.

[^2]: Diffraction of Sound, HyperPhysics, Georgia State University. <http://hyperphysics.phy-astr.gsu.edu/hbase/Sound/diffrac.html>. "you can hear low frequencies around obstacles better than high frequencies" Fetched 2026-12-15.

[^3]: 17.6 Hearing, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/17-6-hearing>. "The ear has its maximum sensitivity to frequencies in the range of 2000 to 5000 Hz" Fetched 2026-12-15.

[^4]: Noise-Induced Hearing Loss (NIHL), National Institute on Deafness and Other Communication Disorders. <https://www.nidcd.nih.gov/health/noise-induced-hearing-loss>. "A good rule of thumb is to avoid noises that are too loud, too close, or last too long." Fetched 2026-12-15.

[^5]: Strings and Straps on Toys Can Strangle Young Children, U.S. Consumer Product Safety Commission, Publication 5100, p. 1. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "can strangle a young child if they become twisted around the neck." Fetched 2026-12-16.

[^6]: Small Parts and Choking Hazard Labeling FAQs, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs>. "prevents deaths and injuries to children under three from choking on, inhaling, or swallowing small objects" Fetched 2026-12-16.
