# 🏢 Balcony without pillars

How far can a cardboard balcony project from between two books while holding a small figure at its free end? The [paper bridge](../paper-bridge/README.md) holds a load between two supports. This shelf projects from a single book edge and tests three lengths with the same tip load.

## 🧪 Family trial

Use a dry, level indoor table. Cut a 25 × 6 cm strip from a clean cereal box with adult oversight. Draw lines across it 5, 10 and 15 cm from the balcony end, so the child slides the card to a mark instead of measuring each overhang. Stack two equal books of about 18 × 12 cm with the strip between them, parallel to their long edges. Align their short edges at the balcony end and point the card into the middle of the table. Roll a 15 mm ball of modelling clay into one figure about 2 cm tall with a wide, flat base. Reuse that figure throughout.

1. Predict the longest overhang that will hold. Start with the 5 cm mark at the edge of the books. Stand the ruler on the table just beyond the free end without touching it. Stick tape on the ruler with its lower edge level with the top of the card. This start mark also cancels any sag of the bare card.
2. Place the figure at the far end, centred side to side and with its feet fully on the card. After 3 s, count the millimetres from the lower edge of the tape down to the top of the card. Record 0 when no drop is visible. Record a pass only when the figure stays put and the drop is 10 mm or less.
3. Take off the figure and the upper book before sliding the card to the 10 cm and then the 15 cm mark. Replace the book, keep the leading edges aligned and move the ruler and tape to the new end. Stop immediately if the figure slides or the card creases. Use the longest passing length from the trials and compare it with the original guess. If the last passing and first failing overhangs are known, try a length between them with the same load and undamaged card.

If a stiff card shows no drop even at 15 cm, add clay to the figure and repeat all three overhangs. Card varies, so the trial must confirm that the drops can be told apart.

Age 7–12 and 25 minutes are estimates. Allow under CZK 50 for reclaimed cereal-box card and a small amount of clay. Borrow the books, ruler, pencil and scissors. No purchases or prices were verified.

## 📐 Geometry

The [model](scripts/cantilever_balcony.py) reads [centimetres](dimensions.yaml). The 25 × 6 cm deck is flush between aligned book covers. It grips 18, 15 and 10 cm at overhangs of 5, 10 and 15 cm. The two feet of the 2 cm figure are flush with the tip in every trial. Their centres are 4.375, 9.375 and 14.375 cm from the book edge. The pencil marks sit 5, 10 and 15 cm from the tip. The static scene shows the first setting, 5 cm, at the instant of placement, so the opening does not hint at the longest balcony.

The 10 mm limit is the chosen pass criterion. Card deflection, grip, figure stability and child handling need physical trials. Print proof is pending.

## 📚 Sources

- [PBS Building Big, Arm Cantilever](https://www.pbs.org/wgbh/buildingbig/educator/act_mini_cantilever.html) demonstrates the effect of placing the same load farther from a single support. This card keeps the figure at the edge and changes the length of the card projection.
- [OpenStax University Physics, Torque](https://openstax.org/books/university-physics-volume-1/pages/10-6-torque) explains how the moment of a force increases with its perpendicular lever arm. Here the figure's weight acts farther from the book edge as the overhang increases.
- Use rounded tips. An adult supervises cutting in this activity.

## 🔬 Checked science

- A cantilever is a structure supported at one end, and it supports loads by bending; it carries more weight closer to its fixed end.[^1]
- Balconies are examples of cantilevers.[^2]
- The card compares the balcony with a real one only in being held at one end. It makes no claim about how real balconies are reinforced.
- The *next lab* line points to door hinges. A larger lever arm gives a larger torque, so a door opens slowly if you push close to its hinges.[^3][^4]
- The bending moment of a loaded cantilever is greatest at the wall.[^5] The sign in the quote is a convention; the size of the moment is largest at the wall. The card's claim that balconies are thickest at the wall had no source and was removed.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Adjustable doorstop*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the steps, supplies and explanation.
- **v2.0** — Add family play and discovery tasks to *Balcony without pillars* and revise the construction steps.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources and replace the tip-height measuring with a tape mark on the ruler.
- **v1.0** — Introduce *Balcony without pillars* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Educators' Guide: Hands-On/Mini-Activity: Arm Cantilever, Building Big, PBS and WGBH. <https://www.pbs.org/wgbh/buildingbig/educator/act_mini_cantilever.html>. "A cantilever can support more weight closer to its fixed end." Fetched 2026-12-15.

[^2]: Educators' Guide: Hands-On/Mini-Activity: Arm Cantilever, Building Big, PBS and WGBH. <https://www.pbs.org/wgbh/buildingbig/educator/act_mini_cantilever.html>. "Examples of cantilevers in structures include balconies and awnings." Fetched 2026-12-15.

[^3]: University Physics Volume 1, 10.6 Torque, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/10-6-torque>. "Note that the greater the lever arm, the greater the magnitude of the torque." Fetched 2026-12-15.

[^4]: University Physics Volume 1, 10.6 Torque, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/10-6-torque>. "we know that a door opens slowly if we push too close to its hinges" Fetched 2026-12-15.

[^5]: Appendix (Lecture #2): Review / Summary of Cantilever Beam Theory, MIT 3.052 course reader. <https://web.mit.edu/cortiz/www/3.052/3.052CourseReader/8_AppendixLecture2.pdf>. "varies linearly from a maximum of zero at the free end to a minimum of -FL at the wall" Fetched 2026-12-15.
