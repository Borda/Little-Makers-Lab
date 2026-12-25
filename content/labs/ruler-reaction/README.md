# 📏 Falling ruler

Make a stiff ruler from a folded cereal-box strip, colour three zones on it and measure how far it falls in three attempts. Keep the same catching hand, helper, gap between the fingers and silent release. The zero end starts level with the top edge of the thumb, and the scale is read at the same edge, so the reading equals the drop. A missed catch is recorded as a dash. The ruler is kept for later rounds.

## 🔎 Sources and trial limits

[Science World’s Reaction Time Ruler](https://www.scienceworld.ca/resource/reaction-time-ruler/) uses a falling scale to show the delay from seeing a drop to closing the fingers. It asks the helper to let go at varying moments within five seconds, which this card keeps. This version folds one 30 × 6 cm card strip lengthways, print inside, and glues the halves into a 30 × 3 cm ruler. The plain faces outside take the scale, so no paper layer can curl or come loose. The helper can be another child, because nothing is hot, sharp or heavy.

The colours end at 11, 20 and 28 cm. Free fall reaches these marks after 0.150, 0.202 and 0.239 seconds, calculated from the equation below with g = 9.8 m/s². The guide prints them as 15, 20 and 24 hundredths of a second. The zones grow wider because the ruler speeds up. They are times, not grades.

The model script repeats the fall in air for a light card of 300 g/m² per layer. It adds laminar friction on both faces and the pressure on the lower edge. The ruler then lags free fall by 0.01, 0.03 and 0.06 cm at the three marks, far less than half a graduation, so the printed times hold for a straight fall. A strip that tilts or spins is outside this calculation. The child reads the drop in cm. The time follows from it.

A slower catch than 0.24 seconds misses the ruler. A second strip glued over the 2 cm above line 28 and wrapped with tape extends the scale to 56 cm, about 0.34 seconds, and again leaves 2 cm to hold. It reaches 44 cm after 0.30 seconds. Many children may need it.

`make model` measured a 30 × 3 × 0.1 cm ruler with 1 cm graduations over a 28 cm range and 2 cm left above the last mark, and passed the time check. The extension is calculated, not modelled in three dimensions.

A reused box, glue and tape cost about CZK 0–30. The ruler, pencils, scissors and book are reusable household supplies. These are estimates. The time of 25–45 minutes leaves out the second strip, which adds about 10–15 minutes. Physical catch trials, the strength of the glued halves and of the extension joint, and a family print check are pending.

## 🔬 Checked science

- After you see the ruler fall, a signal travels from the eye to the brain and then to the finger muscles before the fingers close.[^1]
- The whole process takes between 150 and 220 milliseconds.[^2] The distance on the card changes with each child and each try.
- A falling object covers a distance that grows with the square of the time, d = 1/2 a t² with a the acceleration due to gravity, so a longer delay means a longer drop.[^3] The guide uses it to give the time at the end of each colour.
- The acceleration due to gravity is 9.8 m/s².[^4]
- Air drag grows with the square of the speed.[^5] The friction of a smooth flow along a flat plate is 1.328 divided by the square root of the Reynolds number.[^6] For the slow, short fall of this ruler it stays below 2% of its weight.

## 📝 Changelog

- **v4.0** — Build the ruler from a folded and glued cereal-box strip instead of a paper sheet. Add three coloured zones with calculated fall times, a glued second strip as the extension and three more guide pictures. Set the time to 25–45 minutes.
- **v3.0** — Add a simpler start and a link to *Two hands at once*. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Falling ruler* and revise the trial instructions.
- **v1.1** — Add checked-science sources on reaction time and free-fall distance.
- **v1.0** — Introduce *Falling ruler* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Reaction Time Ruler, Science World British Columbia. <https://www.scienceworld.ca/resource/reaction-time-ruler/>. "A nerve signal travels from your eye to your brain then to your finger muscles." Fetched 2026-12-15.

[^2]: Reaction Time Ruler, Science World British Columbia. <https://www.scienceworld.ca/resource/reaction-time-ruler/>. "The whole process takes between 150 and 220 milliseconds." Fetched 2026-12-15.

[^3]: Reaction Time Ruler, Science World British Columbia. <https://www.scienceworld.ca/resource/reaction-time-ruler/>. "converted to time using the equation d =1/2 a t² where a is the acceleration due to gravity" Fetched 2026-12-15.

[^4]: Motion of Free Falling Object, NASA Glenn Research Center. <https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/motion-of-free-falling-object/>. "The acceleration is constant and equal to the gravitational acceleration g which is 9.8 meters per square second at sea level on the Earth." Fetched 2026-12-25.

[^5]: Falling Object with Air Resistance, NASA Glenn Research Center. <https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/falling-object-with-air-resistance/>. "The drag force depends on the square of the velocity." Fetched 2026-12-25.

[^6]: Notes on Thermodynamics, Fluid Mechanics, and Gas Dynamics, C. Wassgren, Purdue University, equation 9.65, PDF page 2. <https://engineering.purdue.edu/~wassgren/teaching/ME30800/NotesAndReading/BoundaryLayer_LaminarBL_Reading.pdf>. "is found by integrating the shear force over the plate area" Fetched 2026-12-25.
