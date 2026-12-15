# 🌿 Buds on a twig

Find where a leaf used to attach by comparing three side buds on one bare horse chestnut shoot. The stem stays on the tree. The child uses the twig tip as the direction of reference even if the shoot points down.

## 🧪 Family trial

After leaf fall, an adult checks park access and the forecast, identifies the horse chestnut and helps find a low, bare shoot at the edge of a path. Stay on the ground, choose positions visible without pulling the branch, and leave all material where it grows. Postpone in strong wind or a closure. If no suitable shoot is visible, rehearse entry of a prediction and observation indoors with the illustration and wait for a suitable field visit.

Keep the same shoot, viewing distance and daylight for all three positions. Draw the shoot tip-up, number side buds from the tip back, and record a directional prediction for each before uncovering the close-up. Look for an outlined mark beneath each bud and leave an uncertain observation as a question mark. The three observations describe one shoot. They cannot establish variation between trees.

Allow 20 minutes for ages 7–12 with an adult. Estimated extra cost is CZK 0 with scrap paper and a pencil. A borrowed magnifier is optional and observation in good daylight works without one. No purchases, field trial, physical print proof or child trial are recorded.

## 🔎 Evidence

The [Arnold Arboretum twig-reading lesson](https://arboretum.harvard.edu/education/professional-development/exploring-the-arboretum-for-educators/past-arboretum-for-educators-programs/) identifies the scar as the previous leaf's attachment site, shows its position below a lateral bud and describes the dots left by the former vascular connections. The [Woodland Trust account of horse chestnut](https://www.woodlandtrust.org.uk/trees-woods-and-wildlife/british-trees/a-z-of-british-trees/horse-chestnut) describes the large buds and the inverted horseshoe-shaped leaf scar. Its description informed the original lab drawings.

## 📐 Geometry

The [Blender model](scripts/twig_buds.py) uses [illustrative dimensions](dimensions.yaml). Running `make model twig-buds` checked six bud bases against the bark, their exposed tips and six scar positions against the tapered mesh. The 14 cm shoot has paired side buds at 3.7, 7.5 and 11.6 cm from the base. The side buds are 1.05 cm long and each scar ends at least 0.15 cm towards the base from its bud station. The 1.65 cm terminal bud meets the shoot tip. The scene and close-up emphasise the visible parts. The centimetre values describe this model, and the card asks families to look for visible shapes without measuring.

## 🔬 Checked science

- A leaf scar is the place where the previous season's leaf was attached.[^1]
- Tiny dots inside the scar mark the former connections to the leaf.[^2]
- The bud sits above the leaf attachment, so the scar lies below the bud.[^3] The source puts the bud in the angle between leaf base and stem; the card's "below the bud, towards the branch" is read from that.
- On a horse chestnut the scar looks like an upside-down horseshoe with nail holes.[^4] The source is a conservation charity, not one of the listed kinds of source; it was kept because no allowed page for the horse chestnut scar was opened.
- In strong wind practise indoors: unable to verify. The cited Czech fire service page returned HTTP 503 and could not be read.

## 📝 Changelog

- **v1.1** — Rewrite the scar wording and add checked-science sources.
- **v1.0** — Introduce *Buds on a twig* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Exploring the Arboretum for Educators, Arnold Arboretum of Harvard University. <https://arboretum.harvard.edu/education/professional-development/exploring-the-arboretum-for-educators/past-arboretum-for-educators-programs/>. "Each lateral bud is preceded by a leaf scar—the place where the previous season's leaf used to attach." Fetched 2026-12-15.

[^2]: Exploring the Arboretum for Educators, Arnold Arboretum of Harvard University. <https://arboretum.harvard.edu/education/professional-development/exploring-the-arboretum-for-educators/past-arboretum-for-educators-programs/>. "Within those leaf scars one can glimpse tiny dots known as bundle scars." Fetched 2026-12-15.

[^3]: Biology 2e, section 30.2 Stems, OpenStax. <https://openstax.org/books/biology-2e/pages/30-2-stems>. "An axillary bud is usually found in the axil—the area between the base of a leaf and the stem" Fetched 2026-12-15.

[^4]: Horse chestnut, Woodland Trust. <https://www.woodlandtrust.org.uk/trees-woods-and-wildlife/british-trees/a-z-of-british-trees/horse-chestnut>. "The leaf stalks leave a scar on the twig when they fall, which resembles an inverted horse shoe with nail holes." Fetched 2026-12-15.
