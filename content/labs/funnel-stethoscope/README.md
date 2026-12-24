# 🫀 Funnel stethoscope

Ages 7–12, about 30 minutes. An adult cuts the hose beforehand, washes the parts and times three runs of 30 seconds. How many heartbeats does a friend have in 30 seconds at rest, and how many right after 20 jumps? The child builds a listening tube from two kitchen funnels and a hose, hears the heart through it and counts one mark per double thump. The counts are compared at rest, after the jumps and after two minutes of rest.

The closest labs are [sound direction](../sound-direction/README.md), where the ear compares sound from two sides, and the [cup telephone](../cup-telephone/README.md), where a string carries a vibration. Here a column of air in a hose carries a quiet body sound to the ear, and the same body reacts to effort.

## 🧪 Family trial

Use a quiet room at a table. Provide two kitchen funnels with a mouth of 6–8 cm and a stem of about 1 cm across, 50 cm of bought clear hose with a bore of about 9 mm, which stretches over a funnel stem about 1 cm across (the thin aquarium air hose is too narrow), sticky tape for two 10 cm strips, a sheet of paper, a pencil, scissors, a ruler and a stopwatch or kitchen timer.

1. An adult cuts 50 cm of hose, washes the funnels and the hose with warm water and dish soap and lets them dry. The child stands a funnel mouth down on the table, holds the cone and twists the hose 3 cm down onto the stem. The other end goes onto the second funnel in the same way. If the hose will not go on, the child holds its end under warm tap water for a minute, dries it and twists it on at once. That remedy is a design assumption and has not been tried.
2. The child cuts two 10 cm strips of tape and wraps each joint so that the tape covers the end of the hose and the bare stem beside it. A gentle tug on both funnels checks that they hold.
3. Ask the friend first. The friend sits still and presses the whole rim of one funnel on the chest, left of the middle, over a T-shirt. The child rests the mouth of the other funnel against the outer ear and listens for a double thump. Nothing goes into the ear. Nobody shouts or blows into the funnel.
4. The child writes a guess for each row of the table and chooses a mark for one beat. When the beats are clear, the child says "now". An adult starts the stopwatch and says "stop" after 30 seconds. The child draws one mark on the paper for each double thump, counts the marks and writes the number in the table. Each measurement gets its own row on the paper.
5. The friend does 20 jumps on the spot, sits down at once and takes the funnel back to the same place. The child counts again. After two minutes of rest the child counts a third time.

For the challenge for ages 10–12 the friend rests for another two minutes, then does 10 jumps instead of 20. Only the number of jumps changes.

Keep the same friend, the same spot on the chest, the same sitting posture, the same listener and the same 30 seconds in every row. The first and third rows show how much two resting counts differ, so the child can judge whether the change after jumping is larger than that spread. Stop at once if anyone feels dizzy or in pain. A child who should not jump, for example on medical advice, can march slowly on the spot instead or listen at rest only. Expected counts are planning estimates and no values were measured for this lab.

**Why it speeds up.** Working muscles need more oxygen, which the blood carries, so the heart pumps faster and each 30 seconds holds more beats. The sources are listed under Checked science. The card gives no heart-rate numbers.

**Why the funnel helps.** This is a design assumption that needs a physical trial. A wide mouth pressed to the chest collects the faint sound of the heart. The hose keeps the sound in a column of air and carries it to the other funnel. The funnel at the ear shuts out part of the noise of the room. Whether a kitchen funnel and hose make a heartbeat clearly audible, and which hose bore and funnel size work best, are not yet tested. If nothing is heard, press the mouth flat against the T-shirt all round. A fault box on the card shows a tilted mouth. The picture guide asks for a quiet room.

**Safety.** The mouth of the ear funnel is at least 6 cm across and rests against the outside of the ear. The narrow stem points away from the head and is covered by the hose. Nothing is pushed into the ear canal. Do not shout, blow or tap into the funnel while someone listens. Share nothing that touches the ear: one listener per ear funnel, and wash the funnels and hose before another person uses them. The adult times the 30 seconds and watches for dizziness or pain. Keep the hose away from babies and toddlers, and keep the small tape pieces away from children under three. No fire or water is used.

**Estimated budget.** Allow about CZK 90: two funnels at about CZK 25 each, 50 cm of clear 9 mm hose at about CZK 40 (a guess: hose of this bore may cost more, and the price is unchecked) and tape from the household. The funnels can be borrowed from the kitchen. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/funnel_stethoscope.py) reads [centimetres](dimensions.yaml). Running `make model funnel-stethoscope` measured the following.

| Measurement                              | Value (cm) |
| ---------------------------------------- | ---------- |
| Funnel mouth across                      | 7          |
| Cone height                              | 5          |
| Stem across, which stretches the hose    | 1          |
| Hose bore, which is under the stem width | 0.9        |
| Hose sleeve on each stem                 | 3          |
| Hose length                              | 50         |
| Stems apart when the hose lies in a U    | 25.23      |
| Gap between the two mouths               | 18.23      |
| Mouth to mouth through the tubing        | 62.0       |
| Tape reach onto bare stem                | 0.5        |

The stem is 11 percent wider than the hose bore, so the hose stretches over it. Each 10 cm tape strip wraps its joint 2.3 turns. The 3 cm sleeve is shorter than the 4 cm stem, and the tape starts 0.5 cm beyond the hose end on bare stem. The opening shows the finished stethoscope lying on the table. Each funnel rests on its rim and dips 15.6 degrees to the hose, which lies in a flat U. That shape is a staging choice: a real hose will lie in any shape. The route of 62 cm from one mouth to the other is meant to let two children sit side by side. That is a design estimate, not a measurement on children.

The checks establish static fit. Sound, the real bore of the bought hose and kitchen funnels, how well the joints seal, the heart rates reached and completion by a child need a physical trial. No acoustic simulation or family results are recorded.

## 🔬 Checked science

- During exercise working muscles need more oxygen,[^1] and the heart rate rises to deliver it.[^2] The source's 170–210 beats per minute is for intense exercise, so the card gives no heart-rate numbers.
- A stethoscope collects body sound with a chest piece and carries it through flexible tubing to the listener's ears, the same job as the funnels and the hose.[^3] A kitchen funnel and a hose are a home model: the source describes medical stethoscopes, and the card's design needs a physical trial.
- Each heartbeat has two sounds, made by the heart valves closing: the first ("lub") by the mitral and tricuspid valves,[^4] the second ("dub") by the aortic and pulmonary valves.[^5] The card counts the double thump as one beat.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Whispers round a corner*. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Funnel stethoscope* and revise the construction steps.
- **v1.0** — Introduce *Funnel stethoscope* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 3.1 Cardiovascular and Respiratory System, Medicine LibreTexts, De Anza College. <https://med.libretexts.org/Courses/De_Anza_College/Fit_Happens:_Essential_Principles_of_Fitness_Wellness_and_Health/03:_Cardiorespiratory_Endurance/3.01:_Cardiovascular_and_Respiratory_System>. "Body cells, particularly working muscles, need to obtain more oxygen and fuel and to eliminate more waste products." Fetched 2026-12-15.

[^2]: 3.1 Cardiovascular and Respiratory System, Medicine LibreTexts, De Anza College. <https://med.libretexts.org/Courses/De_Anza_College/Fit_Happens:_Essential_Principles_of_Fitness_Wellness_and_Health/03:_Cardiorespiratory_Endurance/3.01:_Cardiovascular_and_Respiratory_System>. "Heart rate increases, up to 170–210 beats per minute, during intense exercise." Fetched 2026-12-15.

[^3]: Electronic Stethoscope Filtering Mimics the Perceived Sound Characteristics of Acoustic Stethoscope, PubMed Central, National Institutes of Health. <https://pmc.ncbi.nlm.nih.gov/articles/PMC7917155/>. "acoustic stethoscopes now use a chest piece to capture acoustic energy from the body and transmit the sound through flexible tubing to the listener’s ears" Fetched 2026-12-15.

[^4]: 17.4C Heart Sounds, Medicine LibreTexts (Boundless). <https://med.libretexts.org/Bookshelves/Anatomy_and_Physiology/Anatomy_and_Physiology_(Boundless)/17:_Cardiovascular_System:_The_Heart/17.4:_Physiology_of_the_Heart/17.4C:_Heart_Sounds>. "makes a “lub” sound caused by the closure of the mitral and tricuspid valves as ventricular systole begins" Fetched 2026-12-15.

[^5]: 17.4C Heart Sounds, Medicine LibreTexts (Boundless). <https://med.libretexts.org/Bookshelves/Anatomy_and_Physiology/Anatomy_and_Physiology_(Boundless)/17:_Cardiovascular_System:_The_Heart/17.4:_Physiology_of_the_Heart/17.4C:_Heart_Sounds>. "makes a “dub” sound caused by the closure of the semilunar (aortic and pulmonary) valves following ventricular systole" Fetched 2026-12-15.
