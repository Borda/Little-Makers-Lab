# 🖐️ Finger-pull hand

Bend only your ring finger and watch its neighbours. Then build a cardboard hand whose index, middle and ring fingers each have their own string. Mechanical hand tests gripping with a thumb. Finger with a string tendon changes which hinge a single cord crosses. This hand compares one tab with two tabs through three separate routes, and the oldest group joins two routes on purpose.

The hand is one piece. The palm, wrist, thumb and little finger are glued to a stiff board, so the outline cannot shift and nothing has to be taped to the table. Fingers A, B and C fold along one printed line and lie on the board. The thumb and little finger stay fixed because five strings would overload a child of 7 and the question needs only three. The younger start builds finger B alone.

The adult cuts the board beforehand. A child of 7 cuts thin card, paper straws and string alone, so the adult only stays near. A plastic straw is an adult cut. The printed sheet is glued onto thin card before cutting. It stiffens the hand and carries the fold line, the straw places and the crosses with it. Folding the fingers up and back five times loosens the crease. Each string end is folded back over its tape and taped again.

The child slides a card tab away from the palm with one fingertip against its double upright part and holds the board with the other hand. A + B uses two fingertips of one hand. Before every pull the fingers lie flat, the strings are straight and the tabs stand at their pencil lines. Stop when a finger stands up or a string catches.

Allow 40–70 minutes. Estimated consumables cost CZK 0–50 from a cereal box, a parcel box, paper, string, straws, glue and tape. The family has not tried the build yet.

## 📐 Geometry evidence

The [outline](scripts/hand_outline.py) feeds the [model](scripts/finger_pull_hand.py). The drawings in `drawings/` are fixed files traced from the same outline, so redraw them after any change of [dimensions](dimensions.yaml).

The Blender model measures the 30 × 21 cm board, the 19.0 × 15.3 cm hand, the 7, 8 and 7.5 cm fingers and the 3 cm straws. Neighbouring tabs keep 0.60 cm, the cut between two fingers is 0.08 cm wide at the crease and each string has 0.23 cm of radial clearance in its straw. The strings are taped 2.5 cm from the fingertips. In the starting pose the tabs lie 0.49 to 1.49 cm behind the wrist and have at least 5.51 cm of board behind them.

From flat to a posed 45° bend the straight string span shortens by 0.45 cm for A and C and 0.46 cm for B. The same calculation gives B a bend of about 48° after 5 mm and 77° after 1 cm, so the fingertip would stand about 5.9 cm and 7.8 cm high. These are geometric values. Crease stiffness, the grip of the tape, friction, slack in the string and repeatable release still need a family trial.

## 🔬 Checked science

- Forearm muscles bend the fingers.[^1] Their tendons run over the wrist into the hand.[^2] The model has one string for each finger and a crease that the child flattens by hand. A real finger has several joints and also has muscles that open it.
- The card asks what the neighbours of the ring finger do and gives no reason for it, because no allowed source could be opened: unable to verify.

## 📝 Changelog

- **v5.0** — Replace the square palm and loose strips with a one-piece hand glued to a board. Fold the index, middle and ring fingers along a printed line. Add double card tabs, start lines and an 8-step picture guide. Move the simpler start to a single finger. Update the template, model and time. Set the time to 40–70 minutes.
- **v4.0** — Add a simpler start and a link to *Mechanical hand*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Palm, fingers and tabs* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Finger-pull hand* and revise the trial instructions.
- **v1.0** — Introduce *Finger-pull hand* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: 11.5 Muscles of the Pectoral Girdle and Upper Limbs, OpenStax Anatomy and Physiology 2e. <https://openstax.org/books/anatomy-and-physiology-2e/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs>. "The deep anterior compartment produces flexion and bends fingers to make a fist." Fetched 2026-12-24.

[^2]: 11.5 Muscles of the Pectoral Girdle and Upper Limbs, OpenStax Anatomy and Physiology 2e. <https://openstax.org/books/anatomy-and-physiology-2e/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs>. "The tendons of the forearm muscles attach to the wrist and extend into the hand." Fetched 2026-12-24.
