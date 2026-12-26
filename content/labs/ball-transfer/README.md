# ⚽ Passing motion between balls

## 🧪 Family trial

Release soft ball A just below the upper tape of a cardboard ramp into an identical stationary ball B. The tape marks the same start for every run. Keep the two centres aligned and the lane, ball pair and start fixed through three runs. Mark each centre at the contact pose. Measure from each mark to that ball's own resting centre. Redo glancing hits. This tests where motion goes in a collision, while Rebound energy follows one ball through successive floor impacts. [OpenStax on collisions](https://openstax.org/books/physics/pages/8-3-elastic-and-inelastic-collisions) explains how kinetic energy is transferred and why real collisions may lose some of it. Rollout distance is an observation under these conditions. It also depends on floor resistance and ball spin.

## 🏠 Supplies and site

Choose a smooth, level indoor floor with about 3 m of clear lane from the lower edge of the ramp and a soft boundary at its end. The 3 m is a planning estimate and the real rollout needs a trial. The child tapes the ramp. An adult clears the area with the child and checks that the ramp holds. Stop when a ball leaves the cleared area. Estimated expendables cost CZK 5–20 for scrap cardboard and removable tape. Borrow a pair of identical soft balls if unavailable. Reuse the book, measure, pencil and felt pen.

## 📐 Model

The [scene](scripts/ball_transfer.py) checks the floor contact at both balls and the ramp, the 5 cm ramp rise and 5 cm ball-centre separation at collision. The stationary ball is 10 cm beyond the foot. The static scene establishes alignment only. Rollout, physical assembly, print and child use await trials.

## 🔬 Checked science

- When two balls bounce off each other, the kinetic energy of the pair is the same before and after, so energy that ball A loses can only go to ball B.[^1] The source states the total; the card's "A gives B some of its energy" is the same idea for a ball that starts at rest.
- A real collision is never perfectly elastic: some energy is lost to friction, so B rolls less far than a perfect hand-over of A's energy would suggest.[^2] The card's simple picture of a hand-over therefore holds only roughly for rolling balls.
- Ball A slows down because it has passed some of its energy on. In the ideal case it stops completely.[^3] The card says only that A slows down, because a rolling, soft ball need not stop.
- A ball on a pool table is set rolling in the same way by a head-on hit.[^4]

## 📝 Changelog

- **v3.2** — Bring the build closer in the opening picture.
- **v3.1** — Clarify the supplies, the adult help and building step 1. Correct the English wording of the question.
- **v3.0** — Add a simpler start and a link to *Energy in a bounce*. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Passing motion between balls* and revise the trial instructions.
- **v1.2** — Add checked-science sources behind each claim, including energy loss in real collisions.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Passing motion between balls* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.4 Types of Collisions, OpenStax University Physics Volume 1. <https://openstax.org/books/university-physics-volume-1/pages/9-4-types-of-collisions>. "resulting in the same kinetic energy of the system before and after the collision" Fetched 2026-12-15.

[^2]: 8.3 Elastic and Inelastic Collisions, OpenStax Physics. <https://openstax.org/books/physics/pages/8-3-elastic-and-inelastic-collisions>. "some kinetic energy is always lost, as it is converted into heat transfer due to friction" Fetched 2026-12-15.

[^3]: Elastic Collision, Equal Masses, HyperPhysics, Georgia State University. <http://hyperphysics.gsu.edu/hbase/colsta.html>. "For a head-on collision with a stationary object of equal mass, the projectile will come to rest" Fetched 2026-12-24.

[^4]: Elastic Collision, Equal Masses, HyperPhysics, Georgia State University. <http://hyperphysics.gsu.edu/hbase/colsta.html>. "like a head-on shot with the cue ball on a pool table." Fetched 2026-12-24.
