# 🕒 Sound-muffling box

Does a folded towel lining change the ticking heard outside the same closed shoebox? The [damped bell](../damped-bell/README.md) touches the vibrating source. Here the lining stays clear of the clock. The child tests changes on the route between the source and listener.

## 🧪 Family trial

Use one reused box with its lid, a 45 × 90 cm towel and a borrowed household clock under 9 cm tall that ticks without its alarm. Plan CZK 0 with reuse. Choose a quiet indoor table. Keep the clock centred and facing the same way, the listener's ears in the same position 30 cm from the front wall, and the lid seated fully on both closed runs. First listen with the lid off so the child knows which sound is the tick. Compare the next two runs to isolate the towel. Fold the towel into a strip about 8 cm high. Tuck the strip against the walls below the rim with the clock on the bare floor and clear of the towel. Record the three observations as 0 inaudible, 1 faint or 2 clear. Pause if background noise masks the tick. An equal score is valid.

[NIOSH guidance on noise control](https://www.cdc.gov/niosh/noise/prevent/engineering.html) explains how porous textiles absorb sound and reduce reflections from hard surfaces. This activity tests whether a folded towel makes the ticking less audible outside the box. The result also depends on the clock, the box, any air gaps and the listening position. The ratings compare how audible the clock is in these setups. They do not measure isolation or absorption coefficients.

## 📐 Model

`make model quiet-box` checked 84.4 cm of folded towel around the walls and the clock on the bare floor. The lid clears the clock by 1.10 cm and the liner by 1.70 cm. The clock stands at least 5.74 cm clear of the towel, and the lid has 0.14 cm play per side and 1.50 cm of skirt overlap. The opening picture shows the lid set aside to reveal the parts. A family build and child trial remain pending.

## 🔬 Checked science

- When sound hits a surface, part of it is absorbed and part passes into the surface, and the share lost from the room is the absorption coefficient.[^1]
- Hard poured concrete takes up about 1 to 3 percent of the sound at every pitch listed, so a hard room keeps its sound.[^2] The card says hard walls bounce sound back, which follows from the sound that is not absorbed staying in the room.
- Medium velour curtains take up 30 to 70 percent from 250 Hz upward, much more than a hard wall.[^3] The same table gives 7 percent at 125 Hz, so a towel muffles high ticks far better than a low rumble. The table covers curtains and carpet, so the card's statement about rooms with curtains and carpets is supported, and the "fibres" picture was removed from the card because no source read here supports that mechanism.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Sound-muffling box* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Sound-muffling box* and update the supporting notes.
- **v1.1** — Clarify the towel placement step and rewrite the muffling reason with sources.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Sound-muffling box* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Reverberation time model, HyperPhysics, Georgia State University. <http://hyperphysics.phy-astr.gsu.edu/hbase/Acoustic/revmod.html>. "a certain fraction of it is absorbed, and a certain amount is transmitted into the surface". Fetched 2026-12-15.

[^2]: Reverberation time model, HyperPhysics, Georgia State University. <http://hyperphysics.phy-astr.gsu.edu/hbase/Acoustic/revmod.html>. "Concrete, poured 0.01 0.01 0.02 0.02 0.02 0.03". Fetched 2026-12-15.

[^3]: Reverberation time model, HyperPhysics, Georgia State University. <http://hyperphysics.phy-astr.gsu.edu/hbase/Acoustic/revmod.html>. "Draperies, medium velour 0.07 0.3 0.5 0.7 0.7 0.6". Fetched 2026-12-15.
