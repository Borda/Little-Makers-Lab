# 👂 Playground echo

How far from a wall do you hear your clap a second time? The [damped bell](../damped-bell/README.md) compares how long a source vibrates. Here, the child changes the distance sound travels after a brief clap.

## 🧪 Family trial

Use one broad, flat masonry wall and a quiet, dry, clear stretch of playground that allows all three distances away from traffic. Check rules, permissions and weather at the actual site. Bring the card, pencil and a borrowed or household tape measure. Plan CZK 0 with reused supplies, or about CZK 20–50 for washable chalk, an estimate rather than a purchase. Mark supplied distances where marking is allowed, or pick existing landmarks by the measured points. Take the supplies home. If the area is busy or windy, postpone the trial and trace the paths on the card. [Workshop outdoor guidance](../../guide/langs/en.md#-taking-the-workshop-outside)

Use the same child, wall, direction and clap at 10, 20 and 40 m. Listen for 2 s between claps. Count how many of three claps were heard twice at each position. Zero is a valid observation, including at the most distant mark. Sound can reflect without a separately audible echo. At about 340 m/s the round-trip times at these stations are approximately 0.06, 0.12 and 0.24 s. The distances span estimated delays below and above the rough 0.1 s rule of thumb for hearing two separate sounds. The child records whether the sounds are distinct by ear. Wall shape, background sound and clap strength also affect what the child hears. [Yale-New Haven Teachers Institute on echoes](https://teachersinstitute.yale.edu/curriculum/units/2003/4/03.04.04/7)

## 📐 Model

`make model wall-echo` measured 1,000, 2,000 and 4,000 cm from the exposed wall face to the marked centres. It also checked the 3,000 cm challenge position, which is hidden in the render. The positions are collinear, the marks sit on and fit within the pavement, and the wall meets the ground. The implied return paths are 20, 40 and 80 m for the main trial and 60 m for the challenge. The wall dimensions and width of the chalk marks are illustrative. No physical listening or child trial has been recorded.

## 🔬 Checked science

- An echo is sound that reflects off a hard surface such as a cliff, mountain or wall and comes back later.[^1]
- A delay of about 0.1 s is a rule of thumb for hearing a separate echo.[^2]
- At 340 m/s the sound travels 34 m in 0.1 s. The outward and return trips are equal, giving a wall distance of 17 m, so the 10 m spot is expected to give no separate echo, the 20 m spot is just above the limit and the 40 m spot is well above it.[^3] The speed of sound changes a little with temperature, and the 17 m limit is not sharp.
- A nearby wall returns the clap sooner. When the delay is short, the clap and its reflection can blend together.[^1][^2]
- A smooth, flat wall reflects sound at the angle at which it arrives.[^4] A broad wall is a practical choice for this test.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Playground echo* and revise the trial instructions.
- **v1.1** — Replace the echo references and clarify the approximate delay for hearing a separate echo.
- **v1.1** — Add checked-science sources and reword the distance and clap steps.
- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Playground echo* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The Physics of Sound: How We Produce Sounds, Yale-New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/2003/4/03.04.04/7>. "Echoes can be heard from almost any large surface such as a large wall, building, or cliff." Fetched 2026-12-15.

[^2]: Nature, Behavior, and Properties of Sound, Georgia Tech Physics Book, Reflection. <https://www.physicsbook.gatech.edu/Nature%2C_Behavior%2C_and_Properties_of_Sound>. "If a reflected sound wave reaches the ear within 0.1 seconds of the initial sound" and "the sound is prolonged." Fetched 2026-12-20.

[^3]: 1.2 Waves, UC San Diego, pp. 1 and 5. <https://courses.physics.ucsd.edu/2010/Spring/physics1ca/documents/1.2Waves_001.pdf#page=1>. "Sound waves in air (speed = 340 m/s)" Fetched 2026-12-20.

[^4]: Sound – An Interactive eBook, §6.2.1 Reflection, Physics LibreTexts. <https://phys.libretexts.org/Bookshelves/Waves_and_Acoustics/Sound_-_An_Interactive_eBook_%28Forinash_and_Christian%29/06%3A_Wave_Behavior/6.02%3A_Mirrors_and_Reflection/6.2.01%3A_Reflection>. "reflecting off of objects and surfaces at the same angle that they strike the surface." Fetched 2026-12-15.
