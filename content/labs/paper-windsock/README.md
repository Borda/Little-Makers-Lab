# 🌬️ Paper windsock

Ages 7–12, about 30 minutes. Can the child tell which way the air moved by watching the first swing of a paper tube? A [plumb line](../plumb-line/README.md) gives a reference once it stops. Here the first movement matters because the return swing could suggest the opposite direction.

The child does the whole activity alone. A pencil taped to the table holds the windsock, so nobody has to keep a hand still. All tape goes on while the sheet lies flat. The spare centimetre of each strip then closes the tube. The adult closes the windows, takes the pencil down afterwards and keeps the string away from toddlers.

## 🧪 Family trial

Use a clear table edge indoors away from draughts. Provide an A5 sheet of light paper or half an A4 sheet, 16 cm of cotton string, tape about 2 cm wide and a flat piece of card. A clean piece of cereal box works as the hand fan. Two 22 cm strips go on the windsock. Four short pieces hold the pencil and mark the distances.

1. Lay half the pencil on the table with the point inwards and the eraser outwards. Hold it with two pieces of tape. Slide the loop just past the eraser, about 2 cm from the free end. The tube should hang clear of the table. Predict the result for each row and watch first with no stroke.
2. Hold the broad face of the card towards the tail below the mark, 20 cm from the pencil. Wait until the tube is still. Make one stroke and stop halfway to the pencil. Record the first movement as left, right or none before bringing the card back.
3. Repeat from the other side. Keep the height, distance, stroke length and pace as alike as possible. Discard a try after any contact. If the tube moves before a stroke, check for a draught.
4. For ages 7–9 compare the first swing from 20 cm and 30 cm. Hand strokes vary, so repeat before drawing conclusions. For ages 10–12 start with the card close to the tail and pull it away quickly. The card asks where the tail goes and gives no answer, because this result has no trial yet.

The [Federal Aviation Administration activity](https://www.faa.gov/sites/faa.gov/files/education/educators/curriculum/k12/Elem_Aviation_Science_Activities.pdf) shows how the small end of a windsock points downwind. This straight paper model uses sideways air pressure to demonstrate the direction of a short puff. It cannot measure wind speed. The arrows show the intended comparison. The actual first swing is for the child to check.

Keep string away from babies and toddlers during and after the activity following the [CPSC string warning](https://www.cpsc.gov/safety-education/safety-guides/toys/strings-and-straps-toys-can-strangle-young-children). The pencil sticks out at the height of a small child, so its point lies on the table and the pencil comes down after the test.

**Estimated budget.** Allow CZK 0–20 for the paper, string and tape used. Reuse card and borrow the ruler, scissors and pencil at no cost. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/paper_windsock.py) reads [centimetres](dimensions.yaml). Running `make model paper-windsock` measured 20.999 cm around the faceted paper rim and a height of 14.8 cm. Each 22 cm strip is 2 cm wide. One turn takes 21.062 cm on the lower rim and 21.140 cm over the string on the upper rim. Both leave tape for overlap. The model omits the second layer at the seam.

Each end of the 16 cm string lies under 2 cm of tape, 5 cm from a short side of the flat sheet. In the tube the ends sit 0.25 cm nearer the seam than the middle, so the tube may lean very slightly towards the table. The model draws it upright. The taut string is 16.00 cm long and passes over the pencil. The pencil axis lies 4.47 cm above the rim.

The 17.5 cm pencil has 8.75 cm on the table and 8.75 cm over the edge. The loop hangs 7 cm from the edge and leaves 3.66 cm between the tube and the table. With a 70 cm table the tail is 51.08 cm above the floor. The 15 cm square card starts 20.00 cm from the pencil on either side, which is 16.65 cm from the tail, or 30.00 cm for the challenge. A stroke that stops halfway from 20 cm leaves 6.65 cm to the resting tail. The stored scene shows the left start. Hands are omitted.

The checks establish static fit. Adhesion, fan response, repeatability, print readability and completion by a child need a physical trial. No motion simulation or family results are recorded.

## 🔬 Checked science

- Moving air exerts a force on a hanging flag.[^1] The paper model uses the same effect. The child checks the direction of the first swing while the pencil holds the loop still and the stroke stops clear of the tube.
- An airport windsock can swivel to point downwind. The model instead hangs vertically at rest and indicates a short puff by its first swing.[^2]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Cup anemometer*. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Paper windsock* and revise the trial heading.
- **v1.1** — Show how to secure the hanging loop and compare the tail at rest and under opposite airflows. Cite the FAA wind activity.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Paper windsock* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Aviation Science Activities for Elementary Grades, Federal Aviation Administration, activity 72, Wind May Vary in Force. <https://www.faa.gov/sites/faa.gov/files/education/educators/curriculum/k12/Elem_Aviation_Science_Activities.pdf>. "It may hang limp when wind of little force is present or be blown about by winds of greater force." Fetched 2026-12-20.

[^2]: Aviation Science Activities for Elementary Grades, Federal Aviation Administration, activity 76, p. 23. <https://www.faa.gov/sites/faa.gov/files/education/educators/curriculum/k12/Elem_Aviation_Science_Activities.pdf>. "the small end will point away from the direction from which the wind is blowing" Fetched 2026-12-20.
