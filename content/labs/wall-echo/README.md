# 👂 Playground echo

How far from a wall do you hear your clap a second time? The [damped bell](../damped-bell/README.md) compares how long a source vibrates. Here, the child changes the distance sound travels after a brief clap.

## 🧪 Family trial

Use one broad, flat masonry wall and a quiet, dry, clear stretch of playground that allows all three distances away from traffic. Check rules, permissions and weather at the actual site. Bring the card, pencil and a borrowed or household tape measure. Plan CZK 0 with reused supplies, or about CZK 20–50 for washable chalk, an estimate rather than a purchase. Mark supplied distances where marking is allowed, or pick existing landmarks by the measured points. Take the supplies home. If the area is busy or windy, postpone the trial and trace the paths on the card. [Workshop outdoor guidance](../../guide/langs/en.md#-taking-the-workshop-outside)

Use the same child, wall, direction and clap at 10, 20 and 40 m. Listen for 2 s between claps. Count how many of three claps were heard twice at each position. Zero is a valid observation, including at the most distant mark. Sound can reflect without a separately audible echo. At about 340 m/s the round-trip times at these stations are approximately 0.06, 0.12 and 0.24 s. The distances span estimated delays below and above the rough 0.1 s rule of thumb for hearing two separate sounds. The child records whether the sounds are distinct by ear. Wall shape, background sound and clap strength also affect what the child hears. [Brock University, reflection of audible sound](https://www.physics.brocku.ca/PPLATO/h-flap/phys5_7.html) · [NCERT, Sound Waves, §10.7.1](https://ncert.nic.in/textbook/pdf/iesc110.pdf)

## 📐 Model

`make model wall-echo` measured 1,000, 2,000 and 4,000 cm from the exposed wall face to the marked centres. It also checked the 3,000 cm challenge position, which is hidden in the render. The positions are collinear, the marks sit on and fit within the pavement, and the wall meets the ground. The implied return paths are 20, 40 and 80 m for the main trial and 60 m for the challenge. The wall dimensions and width of the chalk marks are illustrative. No physical listening or child trial has been recorded.

## 🔬 Checked science

- An echo is sound that reflects off a hard surface such as a cliff, mountain or wall and comes back later.[^1]
- Two sounds are heard as separate only when they arrive at least 0.1 s apart.[^2] This is a rough rule of thumb and the source gives no range of uncertainty.
- With sound at 340 m/s, 0.1 s means the wall must be at least 17 m away, so the 10 m spot is expected to give no separate echo, the 20 m spot is just above the limit and the 40 m spot is well above it.[^3] The speed of sound changes a little with temperature, and the 17 m limit is not sharp.
- In a small room the reflections arrive too quickly to be separated from the original sound, which is why a close clap blends in.[^4]
- Hard, smooth surfaces give the strongest echoes, so the card asks for a broad smooth wall.[^5]

## 📝 Changelog

- **v1.1** — Add checked-science sources and reword the distance and clap steps.
- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Playground echo* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Sound Waves: Characteristics and Applications (Grade 9 Exploration, chapter 10, section 10.7.1), NCERT, India. <https://ncert.nic.in/textbook/pdf/iesc110.pdf>. "If we shout near a mountain, a cliff, or in a long corridor we may hear our voice again after some time." Fetched 2026-12-15.

[^2]: Sound Waves: Characteristics and Applications (Grade 9 Exploration, chapter 10), NCERT, India. <https://ncert.nic.in/textbook/pdf/iesc110.pdf>. "If the time gap between two sounds reaching us is at least 0.1 s, we can hear them as separate sounds." Fetched 2026-12-15.

[^3]: Sound Waves: Characteristics and Applications (Grade 9 Exploration, chapter 10), NCERT, India. <https://ncert.nic.in/textbook/pdf/iesc110.pdf>. "Hence, the minimum echo distance is half of this or 17 m." Fetched 2026-12-15.

[^4]: Sound Waves: Characteristics and Applications (Grade 9 Exploration, chapter 10), NCERT, India. <https://ncert.nic.in/textbook/pdf/iesc110.pdf>. "In a small room, wall reflections arrive too quickly for the brain to separate them from the original sound." Fetched 2026-12-15.

[^5]: Sound Waves: Characteristics and Applications (Grade 9 Exploration, chapter 10), NCERT, India. <https://ncert.nic.in/textbook/pdf/iesc110.pdf>. "Echoes are stronger from hard and smooth surfaces that reflect sound." Fetched 2026-12-15.
