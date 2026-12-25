# 🏠 Stars above a house

## 🔍 Trial design

A torch lies under an upturned shoebox and lights its inside. Three 1 cm holes in a short side let a little of that light reach a folded sheet of white paper with a drawn house. The child counts the glowing dots with a desk lamp aimed at the paper and with the lamp off, then once more with the lamp on, which shows that it is the lamp that makes the difference. The torch, the box and the paper stay the same, so only the brightness of the background changes. In *Star brightness* it is the torch that moves.

The torch points away from the paper. The light that reaches the holes has first bounced off the cardboard, which makes it weak and even. A spot on the ceiling was rejected: paper over the torch should spread the light into a vague glow, and a bare torch would probably stay visible under a room lamp.

A rough estimate, not a measurement: a 50 lm torch gives about 200 lx inside the box, and two layers of office paper let about 18 lm/m² through. A 400 lm desk lamp 30 cm away returns about 850 lm/m² from the same paper, so the dots add about 2 %. A dim room returns only a few lm/m², so there the dots are several times brighter than the paper. With a strong torch the dots may stay faintly visible by lamplight, and that count is a valid result as well. A weaker torch or a second folded sheet then makes the difference larger. A physical trial must confirm the torch, the paper and the distance of the lamp.

The child draws the guesses by ordinary light and records the results with the lamp on again, never in the dark. The adult pierces the holes beforehand against a board, the awl first and a coloured pencil after it, turned until the hole is 1 cm wide. The holes are 3 cm from the base of the box, so 9 cm above the table once it is upside down, and the house is about four child fingers and at most 6.6 cm high, so the house does not cover them. The test uses one folded sheet. The second is for the challenge for ages 10–12, or for the test itself if the torch is strong. The box size is a guide, any box with a short side about 20 cm wide and 12 cm high will do.

Everything returns to the household. Estimated consumables CZK 0–5. Drawing and guessing take about 5 minutes, setting up about 4 and the test about 3.

## 📐 Geometry

Run `make model daytime-stars` from the repository root. The model checks that the folded sheet covers all three holes and reaches over the top edge, that the house stays below the holes, that the torch fits under the box with space in front of its glass and that the lamp stands 30 cm from the paper.

## 🔬 Checked science

- By day the Sun makes the sky so bright that the much dimmer stars cannot be seen.[^1] The paper stands for the sky. The comparison stops there: the sky is lit air, not a sheet that reflects a lamp.
- Artificial light scattered in the air brightens the night sky and hides stars because the contrast is lower.[^2] The page adds that light pollution "tends to be most acute in urban environments".

## 📝 Changelog

- **v1.1** — Correct the English wording of the explanation and the adult help. Redraw the walkthrough.
- **v1.0** — Introduce *Stars above a house* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Why do stars only come out at night?, Cool Cosmos, IPAC, California Institute of Technology. <https://coolcosmos.ipac.caltech.edu/ask/212-Why-do-stars-only-come-out-at-night->. "During the day our star, the Sun, makes our sky so bright that we cannot see the much dimmer stars." Fetched 2026-12-24.

[^2]: Light Pollution, National Park Service. <https://www.nps.gov/subjects/nightskies/lightpollution.htm>. "Light scattered through the atmosphere brightens the night sky, making stars and planets impossible to see due to the reduced contrast." Fetched 2026-12-24.
