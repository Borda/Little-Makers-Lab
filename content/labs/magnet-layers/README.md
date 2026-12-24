# 🧲 Magnet and clip

Through how many layers of thin card can a magnet still lift a steel paper clip? The child adds one strip at a time until the clip no longer holds. The chapter’s magnetic maze steers an object. This experiment measures the lift threshold as spacing changes.

## 🧪 Family trial

Use one ordinary fully enclosed fridge magnet, two 5 cm steel paper clips and six 8 × 4 cm strips cut from one 16 × 12 cm piece of thin card. The second clip is for the 7–9 challenge. Work indoors on a wooden table, since a metal one attracts the magnet. Hold the strips by their ends and keep them level so the magnet stays centred. Never pinch the clip with the card. The clip stays free to fall.

1. Lift one clip with the magnet alone, about 5 cm above the table. If this fails, turn the magnet over or change the clip before testing any strips.
2. Write a guess. Lay one strip across the clip, centre the magnet above the clip and lift by both ends. A lift counts only if the entire clip clears the table for two seconds.
3. Set everything down, add a strip under the magnet and lift again. Record the last number of strips that held the clip. Start again from one strip for each of the three trials.
4. If all six strips hold, record 6 and add more strips from the same box.

The 10–12 challenge turns the magnet upside down. Its case then adds to the gap, and the face turned down may differ too, so the card states no expected result.

The [University of Kentucky distance activity](https://www.pa.uky.edu/sciworks/emmod/em/magnet2.htm) explains why orientation matters and the pull weakens with distance. Here equal layers set the spacing and a timed lift gives a visible outcome. [Vanderbilt University’s Floating Paperclip Lab](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/336/2020/11/19175528/Floating-_Paperclip_Kit.pdf#page=2) tests cardboard and other materials in a fixed gap between a magnet and a paper clip (unable to verify: the page could not be fetched on 2026-12-24). The card acts as a spacer. This test gives a result for one set of materials and does not measure force in newtons.

## 🧑 Safety and supplies

An adult supervises and checks the enclosure before use. Exclude small, loose or high-powered magnets. Keep all parts away from mouths, noses and younger children. Stop if the case is damaged or any part comes loose. Seek immediate medical care for suspected magnet ingestion, even without symptoms. See the [US Consumer Product Safety Commission warning](https://www.cpsc.gov/Newsroom/News-Releases/2021/Ingestion-of-High-Powered-Magnetic-Balls-and-Magnetic-Cubes-Poses-Serious-Risk-of-Severe-Internal-Injury-or-Death-in-Children-and-Teens).

The 20 minutes and ages 7–12 are estimates. Allow CZK 0 with a reused cereal box, existing stationery and a suitable household or borrowed magnet. No purchases or prices have been verified.

## 📐 Geometry

The [model](scripts/magnet_layers.py) checked the [dimensions](dimensions.yaml) with Blender. The clip measures 5 × 1.4 cm and the wire diameter is 0.12 cm. Each centred 8 × 4 cm strip extends 2 cm beyond the 4 cm magnet on either side for fingers. With a model thickness of 0.05 cm per strip, the measured gaps from wire to case at contact grew from 0 cm without a strip to 0.3 cm with all six. Real carton thickness varies.

The opening shows the parts laid out before the test. One strip carries the magnet, five spare strips lie in a pile and the clip lies in front. The drawings exaggerate layer thickness. The geometry check measures only spacing. A family lift trial is still needed to find how many strips an ordinary magnet can lift through.

## 🔬 Checked science

- Adding equal card layers increases the distance from the magnet to the steel clip. Magnetic attraction weakens as separation increases.[^magnet-distance]
- The adult excludes small or powerful magnets, checks the case and seeks immediate medical help if a magnet may have been swallowed.[^magnet-safety]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Static electricity with a comb*. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Magnet and clip* and revise the trial instructions.
- **v1.1** — Keep the same magnet face down and check each lift from the side after two seconds.
- **v1.0** — Introduce *Magnet and clip* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^magnet-distance]: Range of the Magnetic Force, University of Kentucky. <https://www.pa.uky.edu/sciworks/emmod/em/magnet2.htm>. "The magnetic force gets weaker with distance." Fetched 2026-12-20.

[^magnet-safety]: Ingestion of High-Powered Magnetic Balls and Magnetic Cubes Poses Serious Risk of Severe Internal Injury or Death in Children and Teens, US Consumer Product Safety Commission. <https://www.cpsc.gov/Newsroom/News-Releases/2021/Ingestion-of-High-Powered-Magnetic-Balls-and-Magnetic-Cubes-Poses-Serious-Risk-of-Severe-Internal-Injury-or-Death-in-Children-and-Teens>. "Seek immediate medical attention if you suspect your child may have swallowed a magnet." Fetched 2026-12-20.
