# 🎵 Vibrating ruler

Which edge setting gives the highest note? This 15-minute card for ages 7–12 compares pitch by ear. A ruler seesaw explores balance, while a resonance box changes how loudly a vibration is heard.

## 🧪 Family trial

Use one intact, stiff plastic ruler at a sturdy table in a quiet room. Avoid the very bendy, soft kind, as the LIGO guide below advises. Borrow one pair of properly fitting safety goggles per person. Estimated additional cost is CZK 0 with a household ruler, table, pencil and borrowed goggles. No purchase or actual expenditure has been recorded.

1. Guess the order of the notes from low to high and write it in the table. Put the zero end over the edge and align the 10 cm mark with the edge. An adult presses with a flat hand right beside the edge for every trial. The child does everything else. Keep faces clear and stop if the ruler slips or cracks.
2. With goggles on, press the same tip down about 2 mm with a finger, roughly the thickness of the ruler, and release it. Repeat at 8 and 6 cm. Keep the same grip and small movement. If the note is unclear, record a question mark and try again in quiet surroundings. Do not bend the ruler further.
3. Compare the pitch order with the guess and say which animal each note brings to mind. Ages 7–9 fit the 7 cm mark among their notes. Ages 10–12 stay at 8 cm and compare a 1 mm with a 2 mm press. The curves in the [comparison](drawings/notes.svg) show more or fewer cycles in the same time. They illustrate relative rates only. Without goggles, hum low and high notes together and defer the ruler test.

The card shows the four main actions. The [construction pages](langs/cs.yaml) split them into seven stages and show two faults: a hand held too far from the edge, which lets the ruler rattle, and a mark that slipped. The next lab is the [rubber band guitar](../rubber-band-guitar/README.md).

## 📐 Geometry

The [model](scripts/vibrating_ruler.py) checks the printed ticks against the table edge and the underside against the tabletop. The [example ruler](dimensions.yaml) extends 0.3 cm beyond each end of its 30 cm scale. The card gives scale readings so rulers with different margins can be used.

| Mark at edge (cm) | Free length (cm) | Supported length (cm) |
| ----------------- | ---------------- | --------------------- |
| 10                | 10.3             | 20.3                  |
| 8                 | 8.3              | 22.3                  |
| 6                 | 6.3              | 24.3                  |
| 7                 | 7.3              | 23.3                  |

All four settings passed the static mesh checks. Both opening views show the 8 cm mark. The model leaves pitch, audibility, safe handling and the suggested duration for a family trial.

## 📚 Sources

- The [LIGO Grade 4 Wave Packet, p. 32](https://dcc.ligo-wa.caltech.edu/public/0114/T1400443/002/grade4_wave_packet_version_2_0914.pdf#page=32) lets pupils pluck a ruler at 4, 3 and 2 inches, about 10, 8 and 5 cm. The marks on this card stay close to that range. It also says to hold the ruler tightly right at the edge and, on p. 19, warns against the newer flexible rulers.
- The [National Science Teaching Association’s Sound All Around guide, printed p. 27](https://static.nsta.org/pdfs/EbookTeachersGuideSample-SoundAllAround.pdf#page=7) links a shorter projecting length to faster vibration and higher pitch and calls for eye protection.
- Young Engineers & Science Clubs Scotland’s *Sensational Science*, Good Vibrations, p. 26, warns to hold the ruler tightly and take care that it does not snap. Here an adult holds the ruler directly, following the hand placement in [Cal Poly Pomona’s sound lesson, p. 10](https://www.cpp.edu/respect/resources/documents_1st/sound/gr1.sound_lesson1a.pdf#page=10). The small fingertip movement is a design choice.

## 🔬 Checked science

- A shorter free end of a ruler vibrates faster and gives a higher note.[^1][^4] The sources show the order of the notes only.
- Faster vibration, meaning a higher frequency, is heard as a higher pitch.[^2]
- A larger pluck makes the sound louder.[^5] The challenge for ages 10–12 asks about this and leaves the answer to the test.
- A mosquito beats its wings faster than a bumblebee.[^6][^7] The card uses this as a question about pitch.
- A ruler held at a table edge can slip or snap, so eye protection is advised.[^3] The adult hold and the 2 mm press are design choices of this card, not science.

## 📝 Changelog

- **v3.1** — Clarify steps 1 and 4. Correct the English wording of the challenges and the link to the next lab.
- **v3.0** — Add a simpler start and a link to *Rubber band guitar*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Ruler on the table edge* and revise the trial instructions.
- **v1.1** — Cite the Yale explanation of pitch and frequency.
- **v1.1** — Clarify the 2 mm press as two marks and rewrite the pitch reason.
- **v1.0** — Introduce *Ruler on the table edge* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Sound All Around, Teacher's Guide (p. 27), National Science Teaching Association (a teachers' association, not a listed source kind). <https://static.nsta.org/pdfs/EbookTeachersGuideSample-SoundAllAround.pdf>. "will increase in speed of vibration and rise in pitch according to the length of the ruler overhanging the table". Fetched 2026-12-15.

[^4]: Vibrating Ruler, Grade 4 Wave Packet, version 2, p. 53, LIGO Laboratory. <https://dcc.ligo-wa.caltech.edu/public/0114/T1400443/002/grade4_wave_packet_version_2_0914.pdf#page=53>. "The end of the ruler moves up and down faster – it gets very blurry" and "The pitch of the sound gets higher". Fetched 2026-12-23.

[^2]: Physics of Sound: How We Hear Sounds, Yale-New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/2003/4/03.04.03/8>. "A high pitch sound will have a high frequency" Fetched 2026-12-15.

[^5]: The same LIGO page, on plucking harder. <https://dcc.ligo-wa.caltech.edu/public/0114/T1400443/002/grade4_wave_packet_version_2_0914.pdf#page=53>. "The sound gets louder". Fetched 2026-12-23.

[^6]: Infrared light sensors permit rapid recording of wingbeat frequency and bioacoustic species identification of mosquitoes, Scientific Reports via PubMed Central (US National Institutes of Health). <https://pmc.ncbi.nlm.nih.gov/articles/PMC8113239>. "with the lowest frequency observed in Culex restuans (341.87 Hz) and the highest observed in Ur. lowii (736.87 Hz)". Fetched 2026-12-23.

[^7]: Supra-resonant wingbeats in insects (preprint), NSF Public Access Repository, US National Science Foundation. <https://par.nsf.gov/servlets/purl/10657299>. "bumblebees flap at 180 Hz". Fetched 2026-12-23.

[^3]: Sound All Around, Teacher's Guide (p. 27), National Science Teaching Association. <https://static.nsta.org/pdfs/EbookTeachersGuideSample-SoundAllAround.pdf>. "Students must wear eye protection (safety glasses or goggles) when participating in this activity." Fetched 2026-12-15.
