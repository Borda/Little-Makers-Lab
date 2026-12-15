# 🔔 Bell with a damper

Does a note linger after a tap when a fingertip touches the opposite rim? This card explores the decay of a sound after a single tap. A paper buzzer has a continuous input from the player's voice.

## 🧪 Family trial

Use a quiet indoor table away from the stove. Pick a light, cool, all-metal lid with a smooth rolled rim and a secure loop handle. Avoid glass and loose fittings. Have an adult hold both ends of a short cord throughout, keeping hands clear of the space underneath. Put the lid down if the cord slips. Keep the cord away from necks and put it out of young children's reach afterwards. [CPSC toy safety guidance](https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf) identifies sharp edges and cords as hazards.

Use the flat, unsharpened end of a wooden pencil. Keep ears well away from the lid and stop if a tap sounds loud, following [NIDCD hearing guidance](https://www.nidcd.nih.gov/health/protect-your-childs-hearing). Never hit harder to get a clearer result.

1. Predict whether a note will linger with a finger on the rim.
2. Tap the free right rim, withdrawing the pencil straight away. Listen for any tone after the initial click.
3. Once quiet, touch the left rim lightly with a fingertip and repeat. Keep the lid, gap, listening position, tapping point and gentleness the same.
4. Record yes or no for each tap. Compare the three pairs with the prediction. If the results match across columns, report no audible difference under these conditions. A quiet room, the listener and small variations in the taps can all affect this comparison.

Allow about 15 minutes. Estimated additional cost is CZK 0 with a borrowed lid, pencil, ruler and leftover string. No purchase or family trial has been recorded.

## 📐 Geometry

The [model](scripts/damped_bell.py) uses the [dimensions in centimetres](dimensions.yaml). The Blender check measured a 20 cm rim, a 2 cm table clearance and a 20.000 cm cord path around the grip. The posts meet the top of the lid. An 11 cm pencil touches the right rim at x = 10 cm. A temporary fingertip touches the opposite rim at x = −10 cm at the same height. Removing that fingertip leaves the free trial for the illustration.

The pencil length, grip shape and fingertip size illustrate one possible setup. The static check does not establish balance, sound level, audible duration or ease of use. Print and child trials are pending.

## 💡 Sources

[Handbell Ringers of Great Britain](https://handbells.org.uk/ringing-techniques) describe damping a bell with fingers near its rim. [Curriculum Visions, Changing Sounds](https://www.curriculumvisions.com/newhome/literacyWorksheets/science/yr5/5F/5FTG.pdf#page=12) explain how touching a cymbal damps its vibration. This activity adapts those ideas to a suspended lid and compares two finger positions with the same gentle tap.

## 🔬 Checked science

- A ringing bell vibrates and makes the air vibrate.[^1] This model uses a metal lid in place of the bell.
- A damping force removes energy from a vibrating object, so the vibration fades.[^2] The source treats a mass on a spring, so a ringing lid is a simplified picture.
- Touching a ringing cymbal with the fingers damps it, and the sound fades very quickly.[^3] The same page is a school textbook publisher, not a listed source kind. Handbell ringers also damp a ringing bell by touch.[^4] That club is not a listed source kind either.
- Toys with long cords are dangerous for very young children, so the adult holds the cord and puts it away afterwards.[^5]
- Move away from a loud noise to protect hearing, so the lid is held away from the ears.[^6]

## 📝 Changelog

- **v1.1** — Document how a vibrating bell moves air using the Cal Poly Pomona lesson.
- **v1.1** — Add checked-science sources and specify that the string fits through the handle.
- **v1.0** — Introduce *Bell with a damper* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Sound, Lesson 5a: Where Does Sound Go? (p. 11), Cal Poly Pomona and BSCS. <https://www.cpp.edu/respect/resources/documents_1st/sound/gr1.sound_lesson5a.pdf>. "The bell vibrates and then makes the air over there vibrate too." Fetched 2026-12-15.

[^2]: University Physics Volume 1, section 15.5 Damped Oscillations, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/15-5-damped-oscillations>. "the non-conservative damping force removes energy from the system, usually in the form of thermal energy". Fetched 2026-12-15.

[^3]: Science@School: Changing sounds (5F), teacher's guide, Curriculum Visions. <https://www.curriculumvisions.com/newhome/literacyWorksheets/science/yr5/5F/5FTG.pdf>. "damp the vibration and the sound fades very quickly". Fetched 2026-12-15.

[^4]: Ringing techniques, Handbell Ringers of Great Britain. <https://handbells.org.uk/ringing-techniques>. "the sound made by the bell will go on until it fades or is stopped (damped)". Fetched 2026-12-15.

[^5]: Think Toy Safety (publication 281), US Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf>. "Toys with long strings or cords are dangerous for infants and very young children." Fetched 2026-12-15.

[^6]: Protect your child's hearing, NIDCD (US National Institutes of Health). <https://www.nidcd.nih.gov/health/protect-your-childs-hearing>. "Turn down the volume on the TV and on music players, and move away from the noise, when possible." Fetched 2026-12-15.
