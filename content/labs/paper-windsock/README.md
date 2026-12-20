# 🌬️ Paper windsock

Ages 7–12 with an adult, about 20 minutes. Can the child tell which way the air moved by watching the first swing of a paper tube? A [plumb line](../plumb-line/README.md) gives a reference once it stops. Here the first movement matters because the return swing could suggest the opposite direction.

## 🧪 Family trial

Use a clear table indoors away from draughts. Provide an A5 sheet of light paper, a 16 cm length of cotton string, two ready strips of tape and a flat piece of card. A clean piece of cereal box works as the hand fan. Keep the two short edges of the sheet touching as you wrap the bottom band. An adult can steady the tube while the child presses the top band over the ends of the string.

1. Pinch the midpoint of the string in one fixed spot so that the tail clears the table. Keep the fan below the holding hand. Predict the result for each row and watch first with no stroke.
2. Hold the broad face of the card towards the tube, 20 cm from the lower rim on the left. Wait until the tube is still. Make one short stroke towards it, stopping well clear. Record the first movement as left, right or none before bringing the card back.
3. Repeat from the right. Keep the fan, height, distance, stroke length and pace as alike as possible. Stop after any contact. Reset before trying again. If the tube moves before a stroke, check for a draught or a moving hand.
4. For the distance challenge use the same side and stroke at 20 cm and 30 cm. Compare the size of the first swing. Hand strokes vary, so repeat before drawing conclusions.

The [Federal Aviation Administration activity](https://www.faa.gov/sites/faa.gov/files/education/educators/curriculum/k12/Elem_Aviation_Science_Activities.pdf) shows how the small end of a windsock points downwind. This straight paper model uses sideways air pressure to demonstrate the direction of a short puff. It cannot measure wind speed. The arrows show the intended comparison. The actual first swing is for the child to check.

Supervise the child and choose child-appropriate materials. Keep string away from babies and toddlers during and after the activity following the [CPSC string warning](https://www.cpsc.gov/safety-education/safety-guides/toys/strings-and-straps-toys-can-strangle-young-children).

**Estimated budget.** Allow CZK 0–20 for the paper, string and tape used. Reuse card and borrow the ruler and pencil at no cost. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/paper_windsock.py) reads [centimetres](dimensions.yaml). Running `make model paper-windsock` measured 20.999 cm around the faceted paper rim and a height of 14.8 cm. Each 22 cm strip is 2 cm wide. One turn takes 21.062 cm on the lower rim and 21.152 cm over the string on the upper rim. Both leave tape for overlap. The model omits the second layer at the seam.

Each end of the 16 cm string lies under 2 cm of tape. The two free 6 cm lengths meet 4.95 cm above the rim. The still reference leaves the tail 4 cm above the table. The 15 cm square card starts 20.00 cm from the tail on either side, or 30.00 cm for the challenge. The stored scene shows the left start. Hands are omitted.

The checks establish static fit. Adhesion, fan response, repeatability, print readability and completion by a child need a physical trial. No motion simulation or family results are recorded.

## 🔬 Checked science

- Moving air exerts a force on a hanging flag.[^1] The paper model uses the same effect. The child checks the direction of the first swing while keeping the hand still and the stroke clear of the tube.
- An airport windsock can swivel to point downwind. The model instead hangs vertically at rest and indicates a short puff by its first swing.[^2]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Paper windsock* and revise the trial heading.
- **v1.1** — Show how to secure the hanging loop and compare the tail at rest and under opposite airflows. Cite the FAA wind activity.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Paper windsock* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Aviation Science Activities for Elementary Grades, Federal Aviation Administration, activity 72, Wind May Vary in Force. <https://www.faa.gov/sites/faa.gov/files/education/educators/curriculum/k12/Elem_Aviation_Science_Activities.pdf>. "It may hang limp when wind of little force is present or be blown about by winds of greater force." Fetched 2026-12-20.

[^2]: Aviation Science Activities for Elementary Grades, Federal Aviation Administration, activity 76, p. 23. <https://www.faa.gov/sites/faa.gov/files/education/educators/curriculum/k12/Elem_Aviation_Science_Activities.pdf>. "the small end will point away from the direction from which the wind is blowing" Fetched 2026-12-20.
