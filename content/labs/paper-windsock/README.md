# 🌬️ Paper windsock

Ages 7–12, about 25–60 minutes. Can the child tell which way the air moved by watching the first swing of a tapered paper windsock? A [plumb line](../plumb-line/README.md) gives a reference once it stops. Here the first movement matters because the return swing could suggest the opposite direction.

The child does nearly the whole activity alone. A pencil taped across the cap of a full bottle carries the windsock, so nobody has to keep a hand still and nothing sticks out from the table edge. All tape goes on while the sheet lies flat. The spare centimetre of each strip then closes the tube, and the three strips make stripes and stiff hoops. The adult closes the windows, helps to carry the bottle and keeps the string away from toddlers. The finished instrument can stay on its bottle.

## 🧪 Family trial

Use a level table indoors away from draughts. Provide an A5 sheet of light paper or half an A4 sheet, 16 cm of cotton string, tape about 2 cm wide, a flat piece of card and a 1.5 l bottle filled with water and closed. A clean piece of cereal box works as the hand fan. Strips of 15, 19 and 22 cm go on the windsock. Two short pieces hold the pencil, two hold the bottle and two mark the distances.

1. Lay the pencil across the cap with the eraser towards the child, 13 cm from the middle of the cap. Hold it with two pieces of tape over the cap. Tape the bottle to the table on two sides. Slide the loop just past the eraser, about 1.5 cm from the free end. The windsock should hang clear of the bottle. Predict the result for each row and watch first with no stroke.
2. Hold the broad face of the card towards the tail below the mark, 20 cm from the pencil. Wait until the tube is still. Make one stroke and stop halfway to the pencil. Record the first movement as left, right or none before bringing the card back.
3. Repeat from the other side. Keep the height, distance, stroke length and pace as alike as possible. Discard a try after any contact. If the tube moves before a stroke, check for a draught.
4. For ages 7–9 compare the first swing from 20 cm and 30 cm. Hand strokes vary, so repeat before drawing conclusions. For ages 10–12 start with the card close to the tail and pull it away quickly. The card asks where the tail goes and gives no answer, because this result has no trial yet.

The [Federal Aviation Administration activity](https://www.faa.gov/sites/faa.gov/files/education/educators/curriculum/k12/Elem_Aviation_Science_Activities.pdf) shows how the small end of a windsock points downwind. This hanging paper model uses sideways air pressure to demonstrate the direction of a short puff. It cannot measure wind speed. The arrows show the intended comparison. The actual first swing is for the child to check.

Keep string away from babies and toddlers during and after the activity following the [CPSC string warning](https://www.cpsc.gov/safety-education/safety-guides/toys/strings-and-straps-toys-can-strangle-young-children). Put the bottle away from the table edge.

**Estimated budget.** Allow CZK 0–20 for the paper, string and tape used. Reuse card and a bottle and borrow the ruler, scissors and pencil at no cost. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/paper_windsock.py) reads [centimetres](dimensions.yaml) and rolls the flat sheet into an exact cone. Running `make model paper-windsock` measured 21.00 cm around the mouth, 13.00 cm around the tail and a closed seam. The strips of 22, 19 and 15 cm reach 1.00, 1.46 and 0.92 cm past the sheet. The straight edges of the sheet make both rims dip slightly at the front.

Each end of the 16 cm string lies under 2 cm of tape, 5 cm from an upper corner of the flat sheet. The taut string is 16.00 cm long and passes over the pencil. The mouth hangs 4.51 cm below the pencil axis and the tail 12.71 cm above the table. The loop hangs 11.5 cm from the middle of the cap, which leaves 4.06 cm between windsock and bottle.

The 15 cm square card starts 20.00 cm from the pencil on either side, which is 17.78 cm from the tail, or 30.00 cm for the challenge. A stroke that stops halfway from 20 cm leaves 7.78 cm to the resting tail and stays 10.21 cm above the table. The stored scene shows the left start. Hands are omitted.

The bottle holds about 1.54 l. Without tape it leans 16 degrees before it tips, which takes about 1.7 N at the cap or an estimated wind of 11 m/s. The two pieces of tape at its foot are an extra hold and are not counted.

The checks establish static fit. Adhesion, fan response, repeatability, print readability and completion by a child need a physical trial. No motion simulation or family results are recorded.

## 🔬 Checked science

- Moving air exerts a force on a hanging flag.[^1] The paper model uses the same effect. The child checks the direction of the first swing while the pencil holds the loop still and the stroke stops clear of the tube.
- An airport windsock can swivel to point downwind. The model instead hangs vertically at rest and indicates a short puff by its first swing.[^2]

## 📝 Changelog

- **v4.0** — Taper the sleeve of *Paper windsock*, add a third tape stripe and hang it from a pencil on a full bottle instead of the table edge. Redraw the pictures and print the time as 25–60 minutes.
- **v3.0** — Add a simpler start and a link to *Cup anemometer*. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Paper windsock* and revise the trial heading.
- **v1.1** — Show how to secure the hanging loop and compare the tail at rest and under opposite airflows. Cite the FAA wind activity.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Paper windsock* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Aviation Science Activities for Elementary Grades, Federal Aviation Administration, activity 72, Wind May Vary in Force. <https://www.faa.gov/sites/faa.gov/files/education/educators/curriculum/k12/Elem_Aviation_Science_Activities.pdf>. "It may hang limp when wind of little force is present or be blown about by winds of greater force." Fetched 2026-12-20.

[^2]: Aviation Science Activities for Elementary Grades, Federal Aviation Administration, activity 76, p. 23. <https://www.faa.gov/sites/faa.gov/files/education/educators/curriculum/k12/Elem_Aviation_Science_Activities.pdf>. "the small end will point away from the direction from which the wind is blowing" Fetched 2026-12-20.
