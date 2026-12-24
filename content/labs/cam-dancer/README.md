# 💃 Cam-driven dancer

A plate cam turns against a small flat square and makes the dancer rise and fall. A centred circle, an offset circle and a centred oval each turn on the same axle. Change the rotating profile while keeping the follower, hand-turn direction and number of turns fixed. Count complete rises in one slow turn. The piston and crank has a pinned joint and compares stroke lengths. This lab uses a cam edge and a resting follower to compare rises per turn. [Union College’s lecture on cams](https://rbb.union.edu/courses/MER312/content/data/Lectures/MER312%20L21%20CAM%20Introduction.pdf) explains how the rotating cam moves the follower.

## 🧰 Setup

Work at a dry, level indoor table. The suggested age is 10–12 because the child cuts corrugated card, lines up holes and changes a taped cam. The adult makes every hole with an awl, shortens the skewer to 12 cm and blunts both ends. Glue the printed parts to card, so each cam is cut only once. The holes in the cams and the crank grip the pencil, the side holes are 1 cm wide and the straw lets the skewer slide. A short piece of tape around the skewer and the straw holds the skewer up while the child tapes the dancer, threads the pencil or changes a cam. Without it the 12 cm skewer drops out of the straw to the floor of the box. The square is 4 cm wide, which is more than the sideways shift of its contact on any cam. The crank runs close to the box and stops the pencil from sliding left. Stop before adjusting the mechanism and keep fingers out of the box while a cam turns. A turn for cams B and C starts where the dancer is lowest, so each rise is complete. Cost estimate for card, paper, straw, tape, glue and skewer is CZK 5–25 using an old box. Reuse the round pencil and borrow drawing and cutting tools.

## 📐 Geometry

The model has a 14 × 12 × 15 cm box, an axle 7 cm above the table, 7 cm circles, an 8 × 5 cm oval and a 1 cm offset. It swept each cam through one revolution in 5° steps. The centred circle gave 0 rises and 0 cm travel, the offset circle 1 rise and 2.00 cm travel, and the oval 2 rises and 1.50 cm travel. The measured clearance above the follower foot was at least 2.49 cm. The 6 cm crank reaches 5 cm from the axle and clears the table by 2 cm. Recheck with `make model cam-dancer`. The model treats the follower as a rigid piece riding on each cam. Card wear, friction, stability, child trials and the print check are pending.

## 🔬 Checked science

- A cam turns rotation into motion of a follower that rests on it.[^1]
- How high the follower sits depends on where the cam is in its turn.[^2] The source ties the position to the angle of turn. The card's "farther edge makes the dancer jump" is the same idea for a follower resting on the edge, but the source does not state the edge-distance rule itself.
- An off-centre circular cam gives one rise and return per turn.[^3] The source treats the rise and return as a smooth motion curve. The card's 1 cm offset is a design choice, and a flat square follower adds some sideways shift.
- A centred circular disc only holds the follower up (no rise): unable to verify. No allowed source states it. It follows from the edge staying equally far from the axle, which the cam model in `make model cam-dancer` checks.
- A long potato rolled under the palm lifts the hand: unable to verify. No source was sought. The child can test it, and it follows from the same unequal width.
- An oval cam gives two rises per turn: unable to verify. No allowed source states it. The two rises per turn and the 1.50 cm travel per rise come from the lab's own geometry model.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Travelling nut*. Set the suggested age to 10–12 instead of 9–12. Set the time to 60 minutes instead of 40. Redraw the illustrations in the shared style. Rearrange the picture guide into 11 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v3.0** — Add the printable *Cams and support square* sheet and expand the illustrated build to 8 steps.

- **v2.0** — Add family play and discovery tasks to *Cam-driven dancer* and revise the trial instructions.

- Drop cutting and craft supervision links and keep the practical notes.

- **v1.1** — Replace inaccessible sources for *Cam-driven dancer* and update the supporting notes.

- **v1.1** — Clarify the cam reason, reword steps and challenge, and add checked-science sources.

- **v1.0** — Introduce *Cam-driven dancer* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: CAMs, MER312 Dynamics of Mechanisms, Union College, slides 3 and 10. <https://rbb.union.edu/courses/MER312/content/data/Lectures/MER312%20L21%20CAM%20Introduction.pdf>. "Used to transmit motion to the FOLLOWER component through a prescribed motion" Fetched 2026-12-20.

[^2]: CAMs, MER312 Dynamics of Mechanisms, Union College, slide 30. <https://rbb.union.edu/courses/MER312/content/data/Lectures/MER312%20L21%20CAM%20Introduction.pdf>. "y = y(θ) ≡ follower motion" Fetched 2026-12-20.

[^3]: 8.3 Basic Cam Motion Curves, Mechanisms, Middle East Technical University. <https://blog.metu.edu.tr/eresmech/?p=2311>. "simple harmonic motion curve results with a circular cam eccentrically pivoted" Fetched 2026-12-15.
