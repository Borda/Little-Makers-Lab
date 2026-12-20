# 🎵 Vibrating ruler

Which edge setting gives the highest note? This 15-minute card for ages 7–12 compares pitch by ear. A ruler seesaw explores balance, while a resonance box changes how loudly a vibration is heard.

## 🧪 Family trial

Use one intact, flexible plastic ruler at a sturdy table in a quiet room. Borrow one pair of properly fitting safety glasses per person. Estimated additional cost is CZK 0 with a household ruler, table, pencil and borrowed glasses. No purchase or actual expenditure has been recorded.

1. Predict the order from low to high. Put the zero end over the edge and align the 12 cm mark with the edge. An adult presses firmly just inside the edge for every trial. Keep faces clear and stop if the ruler slips or cracks.
2. With glasses on, press the same tip down about 2 mm with a finger and release it. Repeat at 10 and 8 cm. Keep the same grip and small movement. If the note is unclear, record a question mark and try again in quiet surroundings. Do not bend the ruler further.
3. Compare the pitch order with the prediction, then try the 9 cm mark. The curves in the [comparison](drawings/notes.svg) show more or fewer cycles in the same time. They illustrate relative rates only. Without glasses, use the picture to hum low and high notes together and defer the ruler test.

## 📐 Geometry

The [model](scripts/vibrating_ruler.py) checks the printed ticks against the table edge and the underside against the tabletop. The [example ruler](dimensions.yaml) extends 0.3 cm beyond each end of its 30 cm scale. The card gives scale readings so rulers with different margins can be used.

| Mark at edge (cm) | Free length (cm) | Supported length (cm) |
| ----------------- | ---------------- | --------------------- |
| 12                | 12.3             | 18.3                  |
| 10                | 10.3             | 20.3                  |
| 8                 | 8.3              | 22.3                  |
| 9                 | 9.3              | 21.3                  |

All four settings passed the static mesh checks. Both opening views show the 10 cm mark. The model leaves pitch, audibility, safe handling and the suggested duration for a family trial.

## 📚 Sources

- The [National Science Teaching Association’s Sound All Around guide, printed p. 27](https://static.nsta.org/pdfs/EbookTeachersGuideSample-SoundAllAround.pdf#page=7) links a shorter projecting length to faster vibration and higher pitch and calls for eye protection.
- Young Engineers & Science Clubs Scotland’s *Sensational Science*, Good Vibrations, p. 26, warns to hold the ruler tightly and take care that it does not snap. Here an adult holds the ruler directly, following the hand placement in [Cal Poly Pomona’s sound lesson, p. 10](https://www.cpp.edu/respect/resources/documents_1st/sound/gr1.sound_lesson1a.pdf#page=10). The selected marks and small fingertip movement are design choices.

## 🔬 Checked science

- A shorter free end of a ruler vibrates faster and gives a higher note.[^1] The source shows the order of the notes only. The earlier card wording that a shorter end "is stiffer" is not in any source read, so the card now says only that a shorter end vibrates faster.
- Faster vibration, meaning a higher frequency, is heard as a higher pitch.[^2]
- A flexible strip held at a table edge can slip or snap, so eye protection is advised.[^3] The adult hold and the 2 mm press are design choices of this card, not science.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Ruler on the table edge* and revise the trial instructions.
- **v1.1** — Cite the Yale explanation of pitch and frequency.
- **v1.1** — Clarify the 2 mm press as two marks and rewrite the pitch reason.
- **v1.0** — Introduce *Ruler on the table edge* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Sound All Around, Teacher's Guide (p. 27), National Science Teaching Association (a teachers' association, not a listed source kind). <https://static.nsta.org/pdfs/EbookTeachersGuideSample-SoundAllAround.pdf>. "will increase in speed of vibration and rise in pitch according to the length of the ruler overhanging the table". Fetched 2026-12-15.

[^2]: Physics of Sound: How We Hear Sounds, Yale-New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/2003/4/03.04.03/8>. "A high pitch sound will have a high frequency" Fetched 2026-12-15.

[^3]: Sound All Around, Teacher's Guide (p. 27), National Science Teaching Association. <https://static.nsta.org/pdfs/EbookTeachersGuideSample-SoundAllAround.pdf>. "Students must wear eye protection (safety glasses or goggles) when participating in this activity." Fetched 2026-12-15.
