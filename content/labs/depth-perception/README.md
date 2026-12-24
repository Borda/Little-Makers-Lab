# 👀 Depth perception

Can you touch two paper straw ends together on the first move? The [National Eye Institute’s pencil test](https://www.nei.nih.gov/eye-health-information/healthy-vision/nei-for-kids/cool-eye-tricks) compares one open eye with two. This version uses blunt paper straws low over a tabletop, two starting marks and three paired rounds.

## 🧪 Family trial

1. Sit at a clear indoor table. Use two straight paper straws of the same size with intact, flat ends. Draw two dots 10 cm apart from centre to centre on a sheet of A4 paper. Put the ruler aside. Write a guess for each view at the bottom of the sheet.
2. Lay the straws in one line with their open ends on the dots. Close one eye before lifting them. Hold one in each hand and lift both 2 cm above the paper. Have an adult check the height. Keep the straws low and away from faces. Stop if uncomfortable.
3. Bring the ends together once. Count a rim touching the other rim on that first move as 1. Count passing by, touching the side or needing a correction as 0. Put the straws back on the dots, open both eyes and record the score. Repeat with both eyes open.
4. Play three complete rounds. Keep the same seat, lighting, grip, starting height and choice of eye to close. Compare the two totals out of three with the guess. Try reversing the order to explore the effect of practice.

Practice and hand coordination can also affect the scores. A tie is possible, because three tries are few and shadows still give clues to one eye. These six attempts cannot assess eyesight. A younger child who prefers to watch can call out touches for another player.

Paper straws replace pencils so that no sharp or rigid point comes near a face. Keep sharp or rigid implements out of the game. Use a crayon for marking and scoring.

Allow an estimated 15 minutes. Estimated additional cost is CZK 0 with two unused paper straws, a sheet of paper, a crayon and a shared ruler already at home. No purchases recorded.

## 📐 Model

Running `make model depth-perception` checked the [straw meshes](scripts/depth_perception.py) against the [dimensions](dimensions.yaml). The 18 cm tubes have a 1.1 cm outside diameter and a 1.01 cm bore. The model checks three poses. The straws rest on the sheet with their rims over marks 10 cm apart, they hang 2 cm above the sheet at the same gap, and they meet at the midpoint after each moves 5 cm. The saved pose and both openings show the resting start. The gap and the lift are prescribed. The straw length is only an example. Both viewing conditions use the same setup.

The static poses leave out the hands. Motion, handling and trial results with children remain unverified.

## 🔬 Checked science

- Two eyes help you judge depth and distance, so touching two pencil ends together is harder with one eye closed.[^1]
- Each eye sends a slightly different view of the same object, and the brain uses the difference to judge how far away things are.[^2] The explanation picture exaggerates the sideways shift of the nearer straw end between the two views.
- With one eye you can still judge depth from clues such as light and shadow.[^3] This is why the one-eye rounds are harder, not impossible.
- Two eyes help when you pour a drink: thirty young adults spilled less water with both eyes open than with one.[^4] The study measured the result and does not credit the two different views alone.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Pendulum through a dark lens*. Redraw the illustrations in the shared style. Revise the question, steps and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Depth perception* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Depth perception* and update the supporting notes.
- **v1.1** — Add checked-science sources behind each depth claim.
- **v1.0** — Introduce *Depth perception* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Cool Eye Tricks, NEI for Kids, National Eye Institute. <https://www.nei.nih.gov/eye-health-information/healthy-vision/nei-for-kids/cool-eye-tricks>. "Having two eyes helps you judge depth and distance." Fetched 2026-12-15.

[^2]: Perception of Depth, Webvision, University of Pittsburgh. <https://www.webvision.pitt.edu/book/part-viii-psychophysics-of-vision/perception-of-depth/>. "it is the lateral displacement of the eyes that provides two slightly different views of the same object (disparate images)" Fetched 2026-12-15.

[^3]: Perception of Depth, Webvision, University of Pittsburgh. <https://www.webvision.pitt.edu/book/part-viii-psychophysics-of-vision/perception-of-depth/>. "Highlights and shadows can provide information about an object’s dimensions and depth" Fetched 2026-12-15.

[^4]: The Role of Visual Performance in Fine Motor Skills, Granados-Delgado et al., Life 14(11), 1354, 2024, full text at Europe PMC. <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11595507/fullTextXML>. "When the task was performed under binocular viewing, less water was spilled" Fetched 2026-12-24.
