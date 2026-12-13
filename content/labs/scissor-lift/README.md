# ✂️ Cardboard scissor lift

Compare platform heights when the lower rails of one moving X are 13, 11 and 9 cm apart. The strips turn at a shared central pin. The upper rails support an empty platform. The [hydraulic lift](../hydraulic-lift/) transfers motion with water. The [crank and piston](../piston-crank/) moves a slider by turning a crank.

## 🧪 Family trial

1. On a clear indoor table, cut two equal 15 × 2 cm strips and one 18 × 8 cm platform from stiff cardboard. Round the strip ends into semicircles. Trim four paper drinking straws to 8 cm. Mark the centre of each strip. An adult makes the holes. Insert a split pin loosely through the overlap and tape its folded legs to the back strip. Verify that both strips swing freely.
2. Keep the strips face to face. Tape a straw across each short end, with the straw touching the end edge, its length pointing through the flat faces. Centre each straw so an end sticks out well beyond the cardboard on both sides. With the lower straws on the table, lay the platform flat across the upper two straws. Tape its underside to one of the upper straws. Leave the other upper straw free to slide underneath.
3. Predict each platform height. Hold only the exposed ends of the bottom straws and put their centres 13 cm apart. An adult reads the vertical height from the table to the top of the deck while the child holds the model still. Move both bottom straws in by 1 cm each to reach a 11 cm spacing, then repeat for 9 cm. Leave the platform empty. Compare all three heights with the predictions.

## 📐 Geometry

The [model](scripts/scissor_lift.py) uses [nominal centimetre dimensions](dimensions.yaml). The 15 cm strips touch the 0.8 cm diameter rails at their ends, giving 15.8 cm between rail centres on a strip. The geometry checks all three poses and retains the middle one for the opening. The nominal platform heights are 10.00, 12.36 and 14.01 cm. The tightest clearance between a rounded strip end and the table is 0.20 cm at the 13 cm spacing. The grip at each end of a straw extends 3.74 cm beyond the nearest cardboard face. The 9 cm minimum trial spacing leaves 8.2 cm of clear space between the outside edges of the lower straws. The pivot itself closes like a pair of scissors and must stay clear of fingers.

The model assumes straight strips and coincident rail axes at either end of each strip. Paper straw compression, tape strength, friction and sideways wobble are pending a physical build. Family and print trials are pending.

## 🧰 Supplies and safety

Reuse stiff packaging card and paper straws. Allow an estimated CZK 5–20 for a split pin, straws and tape from household supplies and CZK 0 for borrowed scissors and a ruler. Use foldable split pins with short legs. An adult pierces the card, folds and covers the metal legs and puts the parts away after the test. Stop if the strips snag or a join peels. Keep fingers and objects away from the pivot and the space below the deck. Use an empty deck and keep small parts away from toddlers. The full-size hazard informed the choice to grip outside the linkage. [Oregon OSHA pinch-point guidance](https://osha.oregon.gov/pubs/newsletters/resource/print/2850-2013-12.pdf#page=17) · [Health Canada toy safety tips](https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html)

## 💡 Background

The cross pin joins the two strips halfway up. The horizontal distance and the height are two perpendicular sides of a triangle whose diagonal stays the same length. When the bottom rails come closer, the strips stand steeper and the top rails push the platform up. The open-top mechanism here uses one crossed pair and a lightweight deck so a child can see both motions. [Science Buddies scissor linkage activity](https://www.sciencebuddies.org/stem-activities/build-a-cardboard-scissor-lift?from=Blog) · [IIT Delhi scissor-lift geometry](https://web.iitd.ac.in/~sbhasin/docs/AmarenThesis.pdf#page=61)

## 📝 Changelog

- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cardboard scissor lift* with Czech and English instructions, printable illustrations and a 3D assembly model.
