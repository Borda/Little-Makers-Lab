# 🏖️ Tunnel under sand

What shape will the entrance have when the cardboard lining slides out? The child draws the same entrance twice in each trial. The first sketch captures its supported shape. The second shows what remains five seconds after removal.

## 🧪 Family trial

Use a level indoor table. An adult checks that the sand is clean and slightly damp, then the child builds alone. Set aside 350 ml of play sand, a large mugful. The packed bank needs about 250 ml, so some is left over. Stop if the sand gives off dust. Wash hands after play.

1. Squeeze a handful. Build only when it holds together in the open hand. Mix in a spoonful of water when it falls apart.
2. Ask for a prediction. Lay a dry toilet roll tube lengthwise on the tray with 10 cm clear towards the child. Fill both sides first, then pat a 1 cm roof over the top. Leave 2 cm exposed at each end and keep the sand out of the bore.
3. The child chooses gentle or firm packing and keeps to it in all three trials.
4. Sketch the entrance straight on. Slide the tube slowly along the tray and move it aside. Count to five and sketch the view again, even if the opening disappears.
5. Rebuild twice with the same sand and a fresh matching dry tube. Compare all three pairs. A sticking tube can drag sand with it. Repeat that trial.

Allow about 20 minutes for ages 7–12. A younger builder can pat the sand and count to five. With reclaimed clean tubes, play sand already on hand and borrowed household tools, estimated extra spending is CZK 0. No purchase prices or family timings have been recorded. The squeeze test, the spoonful of water and the slower pull are practical suggestions that still need a family trial.

## 📐 Geometry

The [model](scripts/sand_tunnel.py) uses the same [dimensions](dimensions.yaml) for all three starts. Running `make model sand-tunnel` verified contact with the tray, a 4 cm outer diameter, a 10 cm tube, 1 cm of cover and two 2 cm exposed ends. The 6 cm bank fits across a 24 × 20 cm tray with its 16 cm base running across the short side. An 8 cm slide brings the rear end level with the front of the bank, leaving 2 cm of tray for further travel.

The illustrative trapezoidal bank is 5 cm tall with a 5.7 cm crest. Subtracting the cylindrical bore leaves about 250 cm³ of packed sand. The slopes can vary with packing and moisture. The model checks fit only. The render softens and roughens the bank only after these checks. Sand behaviour, the ease of withdrawal, printing and child trials remain unverified.

## 💡 Sources

- [Pakpour and colleagues, How to construct the perfect sandcastle](https://www.nature.com/articles/srep00549) explains how tiny water bridges between grains give moist sand stiffness. The tunnel test adapts this idea to a removable support. It does not measure moisture or predict a collapse.
- [York Region Public Health](https://www.york.ca/resource/outdoor-sandbox-safety-fact-sheet) advises checking sand for contamination before each use and covering outdoor sandboxes between uses. Toronto Public Health includes purchased sand in its guidance on sensory play.[^5]

## 🔬 Checked science

- Tiny bridges of liquid between the grains give damp sand its strength, and soaking the sand in water destroys them.[^1]
- Sand is strongest with only a little water, about 1 % of the volume in the paper's test. The tunnel card says only "slightly damp" and does not measure moisture.[^2]
- Cover an outdoor sandbox when it is not in use to keep the sand clean.[^3]
- Children should wash their hands after playing in sand and before eating.[^4][^5]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *When a cave roof falls*. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Tunnel under sand* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Tunnel under sand* and update the supporting notes.
- **v1.1** — Add checked-science sources on damp sand and clarify the tube placement.
- **v1.0** — Introduce *Tunnel under sand* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^5]: Infection Prevention & Control Measures for Child Care Centres, City of Toronto. <https://www.toronto.ca/community-people/community-partners/early-learning-child-care-partners/infection-prevention-control-for-child-care-centre-operators/infection-prevention-control-measures-for-child-care-centres/>. "Staff and children must wash their hands before and after participating in sensory play or arts and crafts activities." Fetched 2026-12-15.

[^1]: How to construct the perfect sandcastle, Scientific Reports (Nature Portfolio). <https://www.nature.com/articles/srep00549>. "For normal sand however, this will destroy the liquid bridges between grains and thus the strength of the material." Fetched 2026-12-15.

[^2]: How to construct the perfect sandcastle, Scientific Reports (Nature Portfolio). <https://www.nature.com/articles/srep00549>. "we find that the optimum strength is achieved at a very low liquid volume fraction of about 1%." Fetched 2026-12-15.

[^3]: Outdoor Sandbox Safety, York Region Public Health. <https://www.york.ca/resource/outdoor-sandbox-safety-fact-sheet>. "Cover the sandbox with a tight fitting, non-absorbent cover or lid when not in use." Fetched 2026-12-15.

[^4]: About Hand Hygiene as a Family Activity, Centers for Disease Control and Prevention. <https://www.cdc.gov/clean-hands/prevention/index.html>. "It is especially important to remind children to wash their hands after using the bathroom, before eating, after touching pets, after playing outside" Fetched 2026-12-15.
