# 🕒 Sound-muffling box

Does a folded towel lining change the ticking heard outside the same closed shoebox? The [damped bell](../damped-bell/README.md) touches the vibrating source. Here the lining stays clear of the clock. The child tests changes on the route between the source and listener.

## 🧪 Family trial

Use one reused box with its lid, a 45 × 90 cm towel and a borrowed household clock under 9 cm tall that ticks without its alarm. Plan CZK 0 with reuse. Choose a quiet indoor table. An adult switches off the alarm and checks that the tick can be heard from 30 cm. The child does the rest.

- Stand the right wall of the box 30 cm from the table edge. The table edge then marks the place for the ear in all three runs. Keep the head off the table so that the child hears every run the same way.
- Keep the clock centred and facing the same way. Listen with the lid off, then with the lid on, then with the towel and the lid. Compare the last two runs to isolate the towel. The lid must sit flat in both.
- Fold the towel in half lengthwise three times. A towel 45 cm wide gives a strip about 6 cm high and one 50 cm wide gives a strip just over 6 cm high, so both stay below the rim. Stand the strip along the four walls with the clock on the bare floor and clear of the towel.
- Count to ten in each run and record 0 inaudible, 1 faint or 2 clear. Pause if background noise masks the tick. An equal score is valid. After two ones or two twos the card asks the child to repeat both runs one step further from the table, where a small difference is easier to hear. Two zeros would stay zeros there, so the child instead repeats both runs with the ear half a ruler, 15 cm, closer to the box. Counting steps while backing away, as in the age 7–9 challenge, compares them further.

Children aged 4–6 can place the clock, fold the towel in halves, close the lid and show the score on their fingers while an adult reads the text aloud.

The result depends on the clock, the box, any air gaps and the listening position. The ratings compare how audible the clock is in these setups. They do not measure isolation or absorption coefficients.

## 📐 Model

`make model quiet-box` checked 80.8 cm of folded towel around the walls and the clock on the bare floor. The strip is 5.6 cm high and 2.2 cm thick, an assumed thickness for eight layers. The lid clears the clock by 1.10 cm and the strip by 4.10 cm. The clock stands at least 4.84 cm clear of the towel, and the lid has 0.14 cm play per side and 1.50 cm of skirt overlap. The ruler shows 30.00 cm from the box wall to the table edge. The opening picture shows the lid set aside to reveal the parts. A family build and child trial remain pending.

## 🔬 Checked science

- A closed box stops part of the sound, and it must close tightly to work.[^4]
- Hard walls reflect sound, while porous materials such as textiles absorb it. A lining of absorbent material inside an enclosure is a recommended way to quieten a machine.[^5] The card's clap in a bathroom and by curtains compares a room with hard walls and a soft textile.
- When sound hits a surface, part of it is absorbed and part passes into the surface, and the share lost from the room is the absorption coefficient.[^1]
- Hard poured concrete takes up about 1 to 3 percent of the sound at every pitch listed, so a hard room keeps its sound.[^2] The card says hard walls bounce sound back, which follows from the sound that is not absorbed staying in the room.
- Medium velour curtains take up 30 to 70 percent from 250 Hz upward, much more than a hard wall.[^3] The same table gives 7 percent at 125 Hz, so a towel muffles high ticks far better than a low rumble. The table covers curtains and carpet, and the "fibres" picture was removed from the card because no source read here supports that mechanism.

## 📝 Changelog

- **v3.1** — Clarify step 4. Redraw the walkthrough.
- **v3.0** — Add a simpler start and a link to *Paper amplifier*. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Sound-muffling box* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Sound-muffling box* and update the supporting notes.
- **v1.1** — Clarify the towel placement step and rewrite the muffling reason with sources.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Sound-muffling box* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^4]: Engineering controls for noise, NIOSH. <https://www.cdc.gov/niosh/noise/prevent/engineering.html>. "Enclosures can block the transmission of mid- and high-frequency sounds." and "All doors and openings should close tightly." Fetched 2026-12-23.

[^5]: Engineering controls for noise, NIOSH. <https://www.cdc.gov/niosh/noise/prevent/engineering.html>. "Porous materials – such as textiles and foam – absorb sound." and "Build enclosures with dense material and line them with absorptive material." Fetched 2026-12-23.

[^1]: Reverberation time model, HyperPhysics, Georgia State University. <http://hyperphysics.phy-astr.gsu.edu/hbase/Acoustic/revmod.html>. "a certain fraction of it is absorbed, and a certain amount is transmitted into the surface". Fetched 2026-12-15.

[^2]: Reverberation time model, HyperPhysics, Georgia State University. <http://hyperphysics.phy-astr.gsu.edu/hbase/Acoustic/revmod.html>. "Concrete, poured 0.01 0.01 0.02 0.02 0.02 0.03". Fetched 2026-12-15.

[^3]: Reverberation time model, HyperPhysics, Georgia State University. <http://hyperphysics.phy-astr.gsu.edu/hbase/Acoustic/revmod.html>. "Draperies, medium velour 0.07 0.3 0.5 0.7 0.7 0.6". Fetched 2026-12-15.
