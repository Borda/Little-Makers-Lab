# 👏 Claps on screen

The [paper amplifier](../paper-amplifier/README.md) compares loudness by listening. This card asks how a bigger recorded signal looks. Use the supplied drawing at a quiet indoor table. It has three illustrative clap shapes at a shared scale, with no physical recording required.

## 🧪 Family trial

Ask the child to guess which clap looks strongest. Measure the greatest vertical distance to the centre line in each trace, allowing for a peak on either side. Rank the three values and compare them with the guess. The drawing is already part of the card. A household ruler and pencil cover the task. The activity estimate is 15 minutes for ages 7–12, with under CZK 10 in printing and no purchases recorded.

If a family already has a phone with a waveform view, try one recording of three gentle claps with small differences in strength and quiet gaps in between. Keep the phone on the table and clap from the same spot well away from ears. Compare the three peaks at one zoom level. If a recording has flattened peaks, the graph rescales between claps or the traces are unclear, return to the supplied drawing. Stop if the sound bothers anyone. Clipping, automatic gain and distance can change apparent peak height. Peak rank describes the signal on one display. The card does not estimate sound level in decibels or establish perceived loudness precisely.

## 📐 Geometry

The [model](scripts/applause_drawing.py) uses [centimetres](dimensions.yaml). Running `make model applause-drawing` verifies that the peaks A, B and C (0.8, 1.8 and 1.2 cm on the model) fit the shared axis on the 16 × 6.4 cm card and that the ruler clears the card by 0.375 cm. The print drawing shares the peak order but has its own output scale. Print quality, phone recordings and child use await physical checks.

## 📚 Sources and precautions

- [Audacity manual, *The Waveform*](https://www.audacityteam.org/manual/waveform/) describes a trace on a linear amplitude scale, peak measurements and the difference between peaks and perceived loudness. This card makes a relative comparison of three similar, brief sounds and provides an illustrative paper trace.
- [NIDCD, *Protect Your Child’s Hearing*](https://www.nidcd.nih.gov/health/protect-your-childs-hearing) advises reducing noise and increasing distance from loud sources. The card uses gentle claps without headphones and well away from ears.

## 🔬 Checked science

- A stronger sound moves the air more: the greater a sound wave's pressure amplitude, the more the air is compressed.[^1] The card applies this only to similar claps recorded the same way, because the size of a recorded swing also depends on the microphone and its distance.
- A waveform plots the recorded level against time, so a bigger swing is a bigger recorded level.[^2]
- A peak is not the same as loudness: the swing of the highest peak does not match how loud a sound seems, so the card compares three similar, brief claps and does not give a loudness figure.[^3]
- Loud sound can damage hearing, and moving away from it helps, which is why the card says to clap gently, away from ears.[^4]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Claps on screen* and revise the trial instructions.
- **v1.1** — Add checked-science sources and reword the reason on swing size.
- **v1.0** — Introduce *Claps on screen* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 17.3 Sound Intensity, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/17-3-sound-intensity>. "the greater its pressure amplitude, the more the air is compressed in the sound it creates." Fetched 2026-12-15.

[^2]: The waveform, Audacity Manual, Audacity Team. <https://www.audacityteam.org/manual/waveform/>. "The waveform is the default way an audio track draws its audio: level plotted against time, running left to right along the timeline." Fetched 2026-12-15.

[^3]: The waveform, Audacity Manual, Audacity Team. <https://www.audacityteam.org/manual/waveform/>. "it tracks perceived loudness far better than peaks do" Fetched 2026-12-15.

[^4]: Protect Your Child's Hearing, National Institute on Deafness and Other Communication Disorders (NIDCD). <https://www.nidcd.nih.gov/health/protect-your-childs-hearing>. "The louder the sound, the more damage it can cause, and the faster the damage can happen." Fetched 2026-12-15.
