# 🏢 Balcony without pillars

How far can a cardboard balcony project from between two books while holding a small figure at its free end? The [paper bridge](../paper-bridge/README.md) holds a load between two supports. This shelf projects from a single book edge and tests three lengths with the same tip load.

## 🧪 Family trial

Use a dry, level indoor table. Cut a 25 × 6 cm strip from a clean cereal box with adult oversight. Stack two books of about 18 × 12 cm. Run the strip parallel to their long edges and align the short edges at the balcony end. Slip the card between them so it points into the middle of the table. Use a little modelling clay to form one light figure about 2 cm tall with a flat base. Reuse that figure throughout.

1. Predict the longest overhang that will hold. Start at 5 cm. Place the ruler upright beside the exposed end and measure its height above the table without the figure.
2. Place the figure at the far end, centred side to side and with its feet fully on the card. After 3 s, read the height again. Subtract the second height from the first to find the drop in cm. Record a pass only when the figure stays put and the drop is 1 cm or less.
3. Lift the figure before changing the overhang to 10 cm and then 15 cm. Use the same books and keep their leading edges aligned. Stop immediately if the figure slides or the card creases. Use the longest passing length from the trials and compare it with the original guess. If the last passing and first failing overhangs are known, try a length between them with the same load and undamaged card.

Age 7–12 and 25 minutes are estimates. Allow under CZK 50 for reclaimed cereal-box card and a small amount of clay. Borrow the books, ruler and scissors. No purchases or prices were verified.

## 📐 Geometry

The [model](scripts/cantilever_balcony.py) reads [centimetres](dimensions.yaml). The 25 × 6 cm deck is flush between aligned book covers. It grips 18, 15 and 10 cm at overhangs of 5, 10 and 15 cm. The two feet of the 2 cm figure are flush with the tip in every trial. Their centres are 4.375, 9.375 and 14.375 cm from the book edge. The static scene shows 10 cm at the instant of placement.

The 1 cm limit is the chosen pass criterion. Card deflection, grip, figure stability and child handling need physical trials. Print proof is pending.

## 📚 Sources

- [PBS Building Big, Arm Cantilever](https://www.pbs.org/wgbh/buildingbig/educator/act_mini_cantilever.html) demonstrates the effect of placing the same load farther from a single support. This card keeps the figure at the edge and changes the length of the card projection.
- [OpenStax University Physics, Torque](https://openstax.org/books/university-physics-volume-1/pages/10-6-torque) explains how the moment of a force increases with its perpendicular lever arm. Here the figure's weight acts farther from the book edge as the overhang increases.
- Use rounded tips. An adult supervises cutting in this activity.

## 🔬 Checked science

- A cantilever is a structure supported at one end, and it supports loads by bending; it carries more weight closer to its fixed end.[^1]
- Balconies are examples of cantilevers.[^2]
- A larger lever arm gives a larger torque, so a door opens slowly if you push close to its hinges.[^3][^4]
- The bending moment of a loaded cantilever is greatest at the wall.[^5] The sign in the quote is a convention; the size of the moment is largest at the wall. The card's claim that balconies are thickest at the wall had no source and was removed.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Balcony without pillars* and revise the construction steps.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources and replace the tip-height measuring with a tape mark on the ruler.
- **v1.0** — Introduce *Balcony without pillars* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Educators' Guide: Hands-On/Mini-Activity: Arm Cantilever, Building Big, PBS and WGBH. <https://www.pbs.org/wgbh/buildingbig/educator/act_mini_cantilever.html>. "A cantilever can support more weight closer to its fixed end." Fetched 2026-12-15.

[^2]: Educators' Guide: Hands-On/Mini-Activity: Arm Cantilever, Building Big, PBS and WGBH. <https://www.pbs.org/wgbh/buildingbig/educator/act_mini_cantilever.html>. "Examples of cantilevers in structures include balconies and awnings." Fetched 2026-12-15.

[^3]: University Physics Volume 1, 10.6 Torque, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/10-6-torque>. "Note that the greater the lever arm, the greater the magnitude of the torque." Fetched 2026-12-15.

[^4]: University Physics Volume 1, 10.6 Torque, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/10-6-torque>. "we know that a door opens slowly if we push too close to its hinges" Fetched 2026-12-15.

[^5]: Appendix (Lecture #2): Review / Summary of Cantilever Beam Theory, MIT 3.052 course reader. <https://web.mit.edu/cortiz/www/3.052/3.052CourseReader/8_AppendixLecture2.pdf>. "varies linearly from a maximum of zero at the free end to a minimum of -FL at the wall" Fetched 2026-12-15.
