# 💃 Cam-driven dancer

A plate cam turns against a small flat square and makes the dancer rise and fall. A centred circle, an offset circle and a centred oval each turn on the same axle. Change the rotating profile while keeping the follower, hand-turn direction and number of turns fixed. Count complete rises in one slow turn. The piston and crank has a pinned joint and compares stroke lengths. This lab uses a cam edge and a resting follower to compare rises per turn. [Carnegie Mellon’s chapter on cams](https://www.cs.cmu.edu/~rapidproto/mechanisms/chpt6.html) explains how the rotating cam moves the follower.

## 🧰 Setup

Work at a dry, level indoor table. The adult makes holes, blunts the skewer and helps if parts bind. Stop before adjusting the mechanism and keep fingers clear of the axle. Use tape and a snug fit at the cam hole. Use a short straw that lets the skewer slide freely and a square foot wider than the cam's sideward contact shift. Cost estimate for consumed card, paper, straw, tape and skewer is CZK 5–25 using an old box. Reuse the round pencil and borrow drawing and cutting tools. [Health Canada arts and crafts safety](https://www.canada.ca/en/health-canada/services/home-garden-safety/use-arts-crafts-materials-safely.html)

## 📐 Geometry

The model swept each cam through one revolution in 5° steps. The centred circle gave 0 rises and 0 cm travel, the offset circle 1 rise and 2.00 cm travel, and the oval 2 rises and 1.00 cm travel. The measured clearance above the follower foot was at least 1.99 cm. Recheck with `make model cam-dancer`. The model treats the follower as a rigid piece riding on each cam. Card wear, friction, stability, child trials and the print check are pending.

## 🔬 Checked science

- A cam turns rotation into motion of a follower that rests on it.[^1]
- How high the follower sits depends on where the cam is in its turn.[^2] The source ties the position to the angle of turn. The card's "farther edge lifts the figure" is the same idea for a follower resting on the edge, but the source does not state the edge-distance rule itself.
- An off-centre circular cam gives one rise and return per turn.[^3] The source treats the rise and return as a smooth motion curve. The card's 1 cm offset is a design choice, and a flat square follower adds some sideways shift.
- A centred circular disc only holds the follower up (no rise): unable to verify. No allowed source states it. It follows from the edge staying equally far from the axle, which the cam model in `make model cam-dancer` checks.
- An oval cam gives two rises per turn: unable to verify. No allowed source states it. The two rises per turn and the 1.00 cm travel per rise come from the lab's own geometry model.

## 📝 Changelog

- **v1.1** — Replace inaccessible sources for *Cam-driven dancer* and update the supporting notes.

- **v1.1** — Clarify the cam reason, reword steps and challenge, and add checked-science sources.

- **v1.0** — Introduce *Cam-driven dancer* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Chapter 6 Cam Mechanisms, Mechanisms course notes, Carnegie Mellon University. <https://www.cs.cmu.edu/~rapidproto/mechanisms/chpt6.html>. "By rotating the cams in the figure below, the bars will have either translational or oscillatory motion." Fetched 2026-12-15.

[^2]: Chapter 6 Cam Mechanisms, Mechanisms course notes, Carnegie Mellon University. <https://www.cs.cmu.edu/~rapidproto/mechanisms/chpt6.html>. "The translational or rotational displacement of the follower is a function of the rotary angle of the cam." Fetched 2026-12-15.

[^3]: 8.3 Basic Cam Motion Curves, Mechanisms, Middle East Technical University. <https://blog.metu.edu.tr/eresmech/?p=2311>. "simple harmonic motion curve results with a circular cam eccentrically pivoted" Fetched 2026-12-15.
