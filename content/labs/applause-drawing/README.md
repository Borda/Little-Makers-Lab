# 👏 Claps on screen

The [paper amplifier](../paper-amplifier/README.md) compares loudness by listening. This card asks how a stronger clap looks on a recorded graph. Use the supplied drawing at a quiet indoor table. It holds three drawn claps on one centre line, with no physical recording required. The highest tip belongs to A, while the largest swing belongs to C and points down, so a quick look can mislead and the ruler decides.

## 🧪 Family trial

Clap gently and then harder, away from ears, to feel the difference that the graph shows. Look at the graph, then rank the claps from 1 for the weakest to 3 for the strongest. At each clap, measure from the centre line to the highest tip and to the lowest tip. The longer length is the swing. Record it in millimetres and compare the order with the guess. At 100% print scale the swings are about 9 mm for A, 5 mm for B and 11 mm for C. Another print scale changes the lengths and keeps their order. The picture page works through A only. The activity estimate is 15 minutes for ages 7–12, with under CZK 10 in printing and no purchases recorded.

If a family already has a phone with a waveform view, an adult starts one recording of three gentle claps with small differences in strength and quiet gaps in between. Keep the phone on the table and clap from the same spot well away from ears. Compare the three swings at one zoom level. Some phones draw equal bars above and below the line, so either direction will do. If a recording has flattened peaks, the graph rescales between claps or the traces are unclear, return to the supplied drawing. Stop if the sound bothers anyone. Clipping, automatic gain and distance can change apparent peak height. Peak rank describes the signal on one display. The card does not estimate sound level in decibels or establish perceived loudness precisely.

A younger helper follows the graph with a finger and claps at each group of tips. The oldest group draws a clap D with the swing of C turned upwards and tests whether a friend sees that the two are equally strong.

## 📐 Geometry

The [model](scripts/applause_drawing.py) uses [centimetres](dimensions.yaml) at printed size. Running `make model applause-drawing` measures 9 mm up and 6 mm down for A, 5 and 4 mm for B, and 7 and 11 mm for C. It verifies that the swings differ by at least 2 mm, that the highest tip and the largest swing belong to different claps, that each clap has a quiet gap and that the ruler lies 6 mm below the graph on the 21 × 29.7 cm card. The printed graph is drawn from the same points. Print quality, phone recordings and child use await physical checks.

## 📚 Sources and precautions

- [Audacity manual, *The Waveform*](https://www.audacityteam.org/manual/waveform/) describes a trace on a linear amplitude scale, peak measurements and the difference between peaks and perceived loudness. This card makes a relative comparison of three similar, brief sounds and provides an illustrative paper trace. It is also the basis for trying a whisper and a spoken word in a voice message, which the card puts as a question.
- [NIDCD, *Protect Your Child’s Hearing*](https://www.nidcd.nih.gov/health/protect-your-childs-hearing) advises reducing noise and increasing distance from loud sources. The card uses gentle claps without headphones and well away from ears.

## 🔬 Checked science

- A stronger sound moves the air more: the greater a sound wave's pressure amplitude, the more the air is compressed.[^1] The card applies this only to similar claps recorded the same way, because the size of a recorded swing also depends on the microphone and its distance.
- A waveform plots the recorded level against time, so a bigger swing is a bigger recorded level.[^2]
- Swings count in both directions, because the trace runs above and below a zero line.[^5]
- A peak is not the same as loudness: the swing of the highest peak does not match how loud a sound seems, so the card compares three similar, brief claps and does not give a loudness figure.[^3]
- Loud sound can damage hearing, and moving away from it helps, which is why the card says to clap gently, away from ears.[^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Resonance box*. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Claps on screen* and revise the trial instructions.
- **v1.1** — Add checked-science sources and reword the reason on swing size.
- **v1.0** — Introduce *Claps on screen* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 17.3 Sound Intensity, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/17-3-sound-intensity>. "the greater its pressure amplitude, the more the air is compressed in the sound it creates." Fetched 2026-12-15.

[^2]: The waveform, Audacity Manual, Audacity Team. <https://www.audacityteam.org/manual/waveform/>. "The waveform is the default way an audio track draws its audio: level plotted against time, running left to right along the timeline." Fetched 2026-12-15.

[^5]: The waveform, Audacity Manual, Audacity Team. <https://www.audacityteam.org/manual/waveform/>. "above for positive sample values and below for negative ones" Fetched 2026-12-23.

[^3]: The waveform, Audacity Manual, Audacity Team. <https://www.audacityteam.org/manual/waveform/>. "it tracks perceived loudness far better than peaks do" Fetched 2026-12-15.

[^4]: Protect Your Child's Hearing, National Institute on Deafness and Other Communication Disorders (NIDCD). <https://www.nidcd.nih.gov/health/protect-your-childs-hearing>. "The louder the sound, the more damage it can cause, and the faster the damage can happen." Fetched 2026-12-15.
