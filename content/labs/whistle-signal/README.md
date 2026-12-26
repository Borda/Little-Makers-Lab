# 📣 Whistle round the corner

Ages 4–12, about 30 minutes. How many of three calls and how many of three whistle blasts reach a friend who sits round a wall corner, from 15, 30 and 45 child steps away? The child changes the kind of signal and the distance. The friend draws one line for each sound heard, so no adult has to carry the result. The [wall echo](../wall-echo/README.md) also counts sounds at three distances, but there the distance changes what the child hears of one clap. [Sound direction](../sound-direction/README.md) asks where a sound comes from, not how far it carries.

## 🧪 Family trial

Use a garden or park beside a solid wall at least 12 m long and taller than an adult, such as the side of a house or a shed row, away from roads. A hedge or a fence with gaps does not stop sound well enough. Bring a plastic whistle without a cord, three pebbles or sticks from the ground (put them back afterwards), a pencil and a book to write on. Plan about CZK 30 for a plastic whistle. Everything else is reused. This is an estimate with no purchase or price survey.

1. The child and an adult choose the wall. The child walks from the corner, about 1 m from the wall, and puts down a pebble after each 15 steps. Counting to 15 three times suits a younger child better than counting to 45.
2. In each box of the table the child puts one dot for each of the 3 sounds the friend is expected to hear. An empty box means none. The friend takes the sheet, the book and the pencil, sits 3 steps along the second wall and 1 m from it, facing away from the building. The adult stands outside the corner where both children are in view and calls out the row.
3. At the first pebble the caller faces the corner, calls "Hello" three times and, after a pause, whistles three times. The friend draws a line for each sound heard.
4. Repeat at the second and the third pebble, then count the lines round the corner.

Zero is a valid result, and so is three at every mark. If every box holds three lines, add a pebble 15 steps further on. Voice effort, wind, traffic and birds change the result, so repeat a mark when something loud passes.

**Why three.** Three sounds make a short count. The count of three is a design choice, not a standard signal. The card does not teach three blasts as a call for help or any other rule.

**Safety.** A whistle is loudest for the child who blows it, so blasts are short and one child makes at most 12: nine in the test and three in the last challenge.[^7] The limit of 12 is a cautious design choice, not a published limit for children. Blow away from people and only from the first pebble on. Hold the whistle in the hand without a neck cord, take it out of the mouth before walking and wash it before another child uses it. Keep a small whistle out of reach of children under three. Keep the children in sight, away from roads, and stop at dusk, in strong wind, in heavy traffic noise or if other people are disturbed. Check local rules for the site.

## 📐 Geometry

The [model](scripts/whistle_signal.py) reads [centimetres](dimensions.yaml). Running `make model whistle-signal` measured a 1,400 cm wall, 400 cm deep, with its south and east faces meeting at the origin. One step is taken as 45 cm. The marks lie 675, 1,350 and 2,025 cm from the corner on a line 120 cm south of the wall. The listener sits at 100 cm east and 135 cm north of the corner.

| Mark (steps) | Distance to corner (cm) | Straight gap to listener (cm) | Path round the corner (cm) | Line of sight to listener |
| ------------ | ----------------------- | ----------------------------- | -------------------------- | ------------------------- |
| 15           | 675                     | 816                           | 854                        | blocked by wall           |
| 30           | 1,350                   | 1,472                         | 1,523                      | blocked by wall           |
| 45           | 2,025                   | 2,140                         | 2,197                      | blocked by wall           |

The marks are drawn 40 cm wide so that they show in the opening view. Real pebbles are smaller. The nearest mark is 816 cm from the listener, more than the 675 cm ear gap. The adult at 400 cm east and 250 cm south of the corner sees every mark and the listener. The checks establish geometry only: a 12 m wall hides the listener from all three marks. Child step length varies, the surroundings of a real site differ and the loudness and audibility of voice and whistle need a physical trial. No sound measurement, family trial or child trial has been recorded.

## 🔬 Checked science

- Sound gets weaker with distance because its energy spreads over a larger area as it moves away from the source.[^1] The source describes an idealised wave; outdoors wind, ground and the wall change the real numbers, which is why the card asks the child to measure.
- Low sounds bend round obstacles better than high ones.[^2] The card therefore says that the deeper voice gets round the corner more easily.
- The human ear is most sensitive to tones between about 2000 and 5000 Hz.[^3] The recorded tweets of a referee whistle lay between 3 and 5 kHz.[^7] The card therefore says that the ear picks up the high tone of a whistle well. A toy whistle may differ. The two causes pull in opposite directions, so the card leaves the result to the trial.
- Loud sound close to the ear can damage hearing, so the whistle is blown away from people and the first mark is 15 steps away.[^4] The 15 steps is a design choice, not a measured safe distance.
- Strings and straps can strangle young children if they twist around the neck, so the whistle has no neck cord.[^5]
- Small parts can choke young children, so keep a small whistle out of reach of children under three.[^6]

## 📝 Changelog

- **v3.2** — Bring the build closer in the opening picture.
- **v3.1** — Clarify step 2. Correct the English wording of step 1. Redraw the walkthrough.
- **v3.0** — Add a simpler start and a link to *Forest sound map*. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Whistle round the corner* and revise the trial instructions.
- **v1.1** — Show how the adult relays separate counts around the corner and when the listener resets.
- Replace the neck-cord source and cite the small-parts precaution.
- **v1.0** — Introduce *Whistle round the corner* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^7]: T. W. Jerome, *Hearing risk of referee whistles*, Physics 492R capstone report, Brigham Young University, 2012. <https://physics.byu.edu/docs/thesis/342>. "The fast Fourier transform of the data show that the frequency content lies in the 3-5 kHz range." "At the ear, the levels are between 120 and 135 dB." Fetched 2026-12-24.

[^1]: 17.3 Sound Intensity, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/17-3-sound-intensity>. "the energy of the sound wave is spread over a larger area as distance increases, so the intensity decreases" Fetched 2026-12-15.

[^2]: Diffraction of Sound, HyperPhysics, Georgia State University. <http://hyperphysics.phy-astr.gsu.edu/hbase/Sound/diffrac.html>. "you can hear low frequencies around obstacles better than high frequencies" Fetched 2026-12-15.

[^3]: 17.6 Hearing, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/17-6-hearing>. "The ear has its maximum sensitivity to frequencies in the range of 2000 to 5000 Hz" Fetched 2026-12-15.

[^4]: Noise-Induced Hearing Loss (NIHL), National Institute on Deafness and Other Communication Disorders. <https://www.nidcd.nih.gov/health/noise-induced-hearing-loss>. "A good rule of thumb is to avoid noises that are too loud, too close, or last too long." Fetched 2026-12-15.

[^5]: Strings and Straps on Toys Can Strangle Young Children, U.S. Consumer Product Safety Commission, Publication 5100, p. 1. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "can strangle a young child if they become twisted around the neck." Fetched 2026-12-16.

[^6]: Small Parts and Choking Hazard Labeling FAQs, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs>. "prevents deaths and injuries to children under three from choking on, inhaling, or swallowing small objects" Fetched 2026-12-16.
