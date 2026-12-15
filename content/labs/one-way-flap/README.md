# 🌬️ One-way flap

## 🧪 Family trial

Cover a 4 × 4 cm opening in a 12 × 12 cm piece of card with a centred 6 × 6 cm paper square. Tape only the top edge. Keep the same child, valve, upright position and 5 cm distance across three paired trials. Turn the card side to side, keeping the hinge on top. Aim each gentle puff at the centre, wait for the flap to settle and ask a side-on observer to call whether the lower edge lifted.

Work indoors away from draughts. An adult cuts the closed opening and observes from the side. Stop if the flap comes loose or the child feels dizzy. The [Czech Consumers Association guide, section 5.2.3](https://konzument.cz/users/publications/1-pruvodce-spotrebitele/5-bezpecnost-vyrobku-a-technicke-normy.pdf#page=17) recommends close supervision around sharp tools. This activity assigns the enclosed cut to the adult.

The [U.S. Department of Energy mechanical science handbook, drawing 22](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1018-93_VOL2.pdf#page=55) illustrates how forward flow pushes an upper-hinged check valve open and reverse flow seats it. The taped paper and card show that principle with breath. The card can leak air around its edges, and breath strength is approximate. Test for visible lift only.

## 📐 Geometry

The [model](scripts/one_way_flap.py) checks four aperture walls and an open path through the centre. The 6 cm and 8 cm paper squares overlap all sides by 1 cm and 2 cm respectively. Both sit on the frame and hinge above the opening. The lower edges clear the cardboard by 3.527 cm and 4.702 cm in the illustrative 36° open poses. The model establishes fit. A physical trial must check breath strength, hinge stiffness, leakage, repeatability and usability with children.

## 🧰 Cost estimate

Use a flat section of a clean cereal box, scrap copy paper and a short strip of ordinary tape. Estimated materials used are under CZK 10 when using scraps. Borrow scissors, a pencil and a ruler. No purchases recorded.

## 🔬 Checked science

- A check valve opens when the flow goes the right way and closes when the flow reverses.[^1] The source is about pipes and fluids; the paper flap shows the same idea with breath, and a leaky card is not a sealed valve.
- A swing check valve has a disk hinged at the top, like the taped paper.[^2]
- Home exhaust fans use a back-draft damper that is pushed open by the airflow and shuts when the fan is off.[^3] The source covers exhaust fans in homes and links to its bathroom exhaust guide; it does not say every bathroom vent has this flap.

## 📝 Changelog

- **v1.1** — Add checked-science sources and reword the blow test and tape steps.
- **v1.0** — Introduce *One-way flap* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: DOE Fundamentals Handbook, Mechanical Science, Volume 2 (Valves), U.S. Department of Energy. <https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1018-93_VOL2.pdf#page=55>. "The pressure of the fluid passing through the system opens the valve, while any reversal of flow will close the valve." Fetched 2026-12-15.

[^2]: DOE Fundamentals Handbook, Mechanical Science, Volume 2 (Valves), U.S. Department of Energy. <https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1018-93_VOL2.pdf#page=56>. "Straight body swing check valves contain a disk that is hinged at the top." Fetched 2026-12-15.

[^3]: Back-Draft Dampers at Shared Common Exhaust Duct, Building America Solution Center (U.S. Department of Energy). <https://basc.pnnl.gov/resource-guides/back-draft-dampers-shared-common-exhaust-duct>. "When the exhaust fan is operating, the back-draft damper is pushed open by airflow to allow air to exit through the exhaust duct" Fetched 2026-12-15.
