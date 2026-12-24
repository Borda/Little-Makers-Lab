# 🔔 Bell with a damper

How far can a child count before a tapped lid goes quiet, and how far with a fingertip on the opposite rim? This card explores the decay of a sound after a single tap. A paper buzzer has a continuous input from the player's voice.

## 🧪 Family trial

Use a quiet indoor table away from the stove. Pick a light, cool, all-metal lid with a smooth rolled rim and a secure loop handle. Avoid glass and loose fittings. The child threads a short cord through the handle and evens up its ends. An adult lifts and holds both ends throughout, keeping hands clear of the space underneath. The child stands a ruler on the table and checks the 2 cm gap. Put the lid down if the cord slips. Keep the cord away from necks and put it out of young children's reach afterwards. [CPSC toy safety guidance](https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf) identifies sharp edges and cords as hazards.

Use the flat, unsharpened end of a wooden pencil. Keep ears well away from the lid and stop if a tap sounds loud, following [NIDCD hearing guidance](https://www.nidcd.nih.gov/health/protect-your-childs-hearing). Never hit harder to get a clearer result.

1. Predict the count reached before the lid goes quiet, free and with a finger on the rim.
2. Tap the free rim and withdraw the pencil straight away. Count at a steady pace from the tap until no tone is heard. Write the number.
3. Once quiet, rest a fingertip lightly on the opposite rim, tap and count again. Keep the lid, gap, listening position, tapping point and gentleness the same.
4. Repeat both tests twice more. Compare the three pairs with the prediction. If the counts match across columns, report no audible difference under these conditions. A quiet room, the listener and small variations in the taps can all affect this comparison.

A dull click with no tone usually means that the pencil stayed on the rim or that the rim touches the table. Some lids hardly ring, so try the chosen lid first and swap it if needed. The second page shows the threading, the lift and these two faults.

The lid must be held all the time, so the adult has a light but continuous job. The child does the threading, measuring, tapping, touching, counting and recording.

Allow about 15 minutes. Estimated additional cost is CZK 0 with a borrowed lid, pencil, ruler and leftover string. No purchase or family trial has been recorded.

## 📐 Geometry

The [model](scripts/damped_bell.py) uses the [dimensions in centimetres](dimensions.yaml). The Blender check measured a 20 cm rim, a 2 cm table clearance and a 20.000 cm cord path around the grip. The posts meet the top of the lid. An 11 cm pencil touches the right rim at x = 10 cm. A temporary fingertip touches the opposite rim at x = −10 cm at the same height. The script then removes the fingertip and lays the pencil on the table for the opening illustration, because nothing would hold it in the air.

The pencil length, grip shape and fingertip size illustrate one possible setup. The static check does not establish balance, sound level, audible duration or ease of use. Print and child trials are pending.

## 💡 Sources

The Handbell Ringers of Great Britain's technique for damping a bell with fingers near its rim inspired the finger placement. [Purdue University’s cymbal guide](https://www.purdue.edu/bands/wp-content/uploads/2025/07/CymbalAuditionPacket2025_July1.pdf#page=18) explains how resting fingers on a cymbal damps its sound. This activity adapts those ideas to a suspended lid and compares two finger positions with the same gentle tap.

## 🔬 Checked science

- A ringing bell vibrates and makes the air vibrate.[^1] This model uses a metal lid in place of the bell.
- A damping force removes energy from a vibrating object, so the vibration fades.[^2] The source treats a mass on a spring, so a ringing lid is a simplified picture.
- Resting fingers on a cymbal damps its sound.[^3] Handbell ringers also damp a ringing bell by touch.[^4] These musical examples come from a university drumline guide and a handbell teaching guide. The physics of damping is covered above.[^2]
- Toys with long cords are dangerous for very young children, so the adult holds the cord and puts it away afterwards.[^5]
- Move away from a loud noise to protect hearing, so the lid is held away from the ears.[^6]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Quieting vibrations*. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Bell with a damper* and revise the trial instructions.
- **v1.1** — Cite Purdue’s cymbal guide for damping by touch.
- **v1.1** — Document how a vibrating bell moves air using the Cal Poly Pomona lesson.
- **v1.1** — Add checked-science sources and specify that the string fits through the handle.
- **v1.0** — Introduce *Bell with a damper* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Sound, Lesson 5a: Where Does Sound Go? (p. 11), Cal Poly Pomona and BSCS. <https://www.cpp.edu/respect/resources/documents_1st/sound/gr1.sound_lesson5a.pdf>. "The bell vibrates and then makes the air over there vibrate too." Fetched 2026-12-15.

[^2]: University Physics Volume 1, section 15.5 Damped Oscillations, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/15-5-damped-oscillations>. "the non-conservative damping force removes energy from the system, usually in the form of thermal energy". Fetched 2026-12-15.

[^3]: PUDL Audition Packet 2025–2026, Cymbal Sounds, Purdue University. <https://www.purdue.edu/bands/wp-content/uploads/2025/07/CymbalAuditionPacket2025_July1.pdf#page=18>. "make sure your fingers are not resting on the cymbal. This WILL dampen the cymbals and produce a less-effective sound." Fetched 2026-12-20.

[^4]: Guide for Getting Started with Handbells in Schools, p. 7, Handbell Musicians of America. <https://handbellmusicians.org/wp-content/uploads/2023/07/Getting-Started-with-Handbells-in-Schools-Guide.pdf#page=7>. "The sound of the bells are stopped by damping the bell on the shoulder, with the hand or fingers" Fetched 2026-12-20.

[^5]: Think Toy Safety (publication 281), US Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf>. "Toys with long strings or cords are dangerous for infants and very young children." Fetched 2026-12-15.

[^6]: Protect your child's hearing, NIDCD (US National Institutes of Health). <https://www.nidcd.nih.gov/health/protect-your-childs-hearing>. "Turn down the volume on the TV and on music players, and move away from the noise, when possible." Fetched 2026-12-15.
