# 👂 Playground echo

How far from a wall do you hear your clap a second time? The [damped bell](../damped-bell/README.md) compares how long a source vibrates. Here, the child changes the distance sound travels after a brief clap. The trail goes on to [thunder and lightning](../thunder-distance/README.md), where sound also arrives late.

## 🧪 Family trial

The range is 7–12 because the child sets out the marks, claps, counts and writes. An adult measures 10 m of string beforehand, stands on its near end while it is being laid and stays with the child outdoors. A younger helper can raise a hand on hearing a clap twice.

Use one broad, flat masonry wall and a quiet, dry, clear stretch of playground at least 40 m long and away from traffic. Check rules, permissions and weather at the actual site. Bring the card or a sheet of paper, a pencil, washable chalk and the string. Plan CZK 0 with reused supplies, or about CZK 20–50 for chalk, an estimate rather than a purchase. Use four pebbles where drawing is not allowed. Roll up the string before the claps and take everything home. If the area is busy, windy or a storm is near, postpone the trial. [Workshop outdoor guidance](../../guide/langs/en.md#-taking-the-workshop-outside)

One string length gives mark 1 at 10 m. Moving the near end to the last mark three times gives 20, 30 and 40 m without a long tape measure. Marks 1, 2 and 4 make the base test. Mark 3 is kept for the challenge.

Use the same child, wall, direction and clap at each mark. Listen while counting to two between claps. Count how many of three claps were heard twice. Zero is a valid observation, including at the most distant mark. Sound can reflect without a separately audible echo. At about 340 m/s the round-trip times at 10, 20 and 40 m are approximately 0.06, 0.12 and 0.24 s. The distances span estimated delays below and above the rough 0.1 s rule of thumb for hearing two separate sounds. A sharp clap may already sound double at 10 m, so the card says that the sounds *can* blend there. Wall shape, background sound and clap strength also affect what the child hears. [Yale-New Haven Teachers Institute on echoes](https://teachersinstitute.yale.edu/curriculum/units/2003/4/03.04.04/7)

## 📐 Model

`make model wall-echo` measured the four marks at 1,000, 2,000, 3,000 and 4,000 cm from the exposed wall face. Each gap equals the 1,000 cm string. The marks lie in one row, sit on and fit within the pavement, and the wall and the string meet the ground. The implied return paths are 20, 40, 60 and 80 m. The wall dimensions, the size of the chalk marks and numbers and the thickness of the string are illustrative. The construction pictures shorten the distance with a break in the paving. No physical listening or child trial has been recorded.

## 🔬 Checked science

- An echo is sound that reflects off a hard surface such as a cliff, mountain or wall and comes back later.[^1]
- A delay of about 0.1 s is a rule of thumb for hearing a separate echo.[^2]
- At 340 m/s the sound travels 34 m in 0.1 s. The outward and return trips are equal, giving a wall distance of 17 m, so the 10 m spot is expected to give no separate echo, the 20 m spot is just above the limit and the 40 m spot is well above it.[^3] The speed of sound changes a little with temperature, and the 17 m limit is not sharp.
- A nearby wall returns the clap sooner. When the delay is short, the clap and its reflection can blend together.[^1][^2]
- A smooth, flat wall reflects sound at the angle at which it arrives.[^4] A broad wall is a practical choice for this test.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Lightning and thunder*. Set the suggested age to 7–12 instead of 4–12. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Playground echo* and revise the trial instructions.
- **v1.1** — Replace the echo references and clarify the approximate delay for hearing a separate echo.
- **v1.1** — Add checked-science sources and reword the distance and clap steps.
- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Playground echo* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The Physics of Sound: How We Produce Sounds, Yale-New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/2003/4/03.04.04/7>. "Echoes can be heard from almost any large surface such as a large wall, building, or cliff." Fetched 2026-12-15.

[^2]: Nature, Behavior, and Properties of Sound, Georgia Tech Physics Book, Reflection. <https://www.physicsbook.gatech.edu/Nature%2C_Behavior%2C_and_Properties_of_Sound>. "If a reflected sound wave reaches the ear within 0.1 seconds of the initial sound" and "the sound is prolonged." Fetched 2026-12-20.

[^3]: 1.2 Waves, UC San Diego, pp. 1 and 5. <https://courses.physics.ucsd.edu/2010/Spring/physics1ca/documents/1.2Waves_001.pdf#page=1>. "Sound waves in air (speed = 340 m/s)" Fetched 2026-12-20.

[^4]: Sound – An Interactive eBook, §6.2.1 Reflection, Physics LibreTexts. <https://phys.libretexts.org/Bookshelves/Waves_and_Acoustics/Sound_-_An_Interactive_eBook_%28Forinash_and_Christian%29/06%3A_Wave_Behavior/6.02%3A_Mirrors_and_Reflection/6.2.01%3A_Reflection>. "reflecting off of objects and surfaces at the same angle that they strike the surface." Fetched 2026-12-15.
