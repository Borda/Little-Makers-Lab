# 🫘 Sprouting bean jar

Ages 7–12, about 75 minutes of which an hour is waiting, then two short readings after three hours and in the morning. An adult only handles the water. Where is the top bean against a strip of tape after an hour in water, after three hours and in the morning? The child sees a layer of dry beans rise inside a clear jar and reads the change in millimetres from the tape. The closest lab is [seed gel](../seed-gel/README.md), where chia seeds make a jelly coat in water. Here nothing is slimy: the water goes into the bean itself, and the beans together take up more room. The optional last challenge follows one of the same beans to a first root and asks which way it points. A younger child can start with one soaked bean beside a dry one.

## 🧪 Family trial

Use a kitchen table or windowsill indoors, away from a radiator and direct sun. Provide about 80 g of dry white beans in a cup, 250 ml of cold water in a jug, a 5 cm strip of tape, a clear straight-sided jar about 6–7 cm wide and 12 cm tall, a ruler, a clock and a pencil. The last challenge also needs two paper towels.

1. Start in the morning, so that the reading after three hours falls on the same day. Pour dry beans into the jar until the top beans reach 3 cm. Hold the ruler against the glass with zero on the table. Level the layer by tapping the glass with a finger.
2. Stick the tape on the outside of the glass with its top edge at the top beans.
3. Write three guesses. An adult slowly pours cold water 4 cm above the beans. If the beans shift, move the tape to the top beans at once and leave it there. Write down the time.
4. After an hour put the ruler against the glass with zero on the top edge of the tape. Read where the top bean is in millimetres.
5. Read again 3 hours after pouring and in the morning. An adult tops up the water if beans stand above it. To repeat, tip the beans out, rinse the jar and pour in new dry beans to the tape.

Every reading uses the same jar, beans, water temperature and tape. Only the time in water changes. Read with the eye level with the top bean. Do not touch the jar after pouring. The top of a bean bed is uneven, so read the highest bean that lies on the layer and leave out any that float.

**Root watch (optional).** After the morning reading an adult pours off the water. Tip out the beans, stuff the jar with damp paper towel and tuck one bean between the paper and the glass. Keep the paper damp and out of the sun. Draw the guess, then look every day. The time to the first root needs a physical trial.

**Why the layer rises.** The dry coat lets water in and the inside of the bean holds on to it. The bean swells, so the whole bed of beans takes up more room. Seed science describes this uptake of water by a dry seed as imbibition, the first phase before a root emerges (Bewley, Bradford, Hilhorst and Nonogaki, *Seeds: Physiology of Development, Germination and Dormancy*, Springer, 3rd edition, 2013; unable to verify: the book was not fetched, see the checked source on soaking below). How far the layer rises within the hour, the three hours and the night needs a physical trial. The card gives no number. The model holds only an estimate that the bean volume roughly doubles by morning, which is a design estimate for the jar height.

**Why roots point down.** A bean root grows towards the ground whichever way the bean lies, an effect already described by Charles and Francis Darwin in *The Power of Movement in Plants* (1880; unable to verify: the book was not fetched). The card asks the older child to guess and test this. It does not state the result.

**Safety.** Only an adult pours, tops up and drains the water. Raw dried beans are not food, so the card says to leave them uneaten. Small dry beans can choke a child under three, so keep them away from toddlers. Keep the jar open. Beans that swell in a closed or tight container press on the walls. Use a jar with straight sides and no cracks. Pour the soaking water down the sink, wash the hands afterwards and throw the beans away or plant them. No fire is used. These points come from the design and general food-handling practice. No web source was fetched for them.

**Estimated budget.** Allow about CZK 30 for 80 g of white beans from a pack, tape and water. Borrow the cup, jug, jar, ruler and clock. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/bean_sprout_jar.py) reads [centimetres](dimensions.yaml). Running `make model bean-sprout-jar` measured the layout below.

| Check                  | Measured                                                                                                         |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Dry bed                | 95 modelled beans in 5 layers, top at 3.00 cm above the jar floor, 103 ml bulk volume, 0.19 cm clear of the wall |
| Tape                   | 5 by 0.9 cm, top edge exactly on the top of the dry beans                                                        |
| Water                  | 4 cm above the beans, column of 239 ml with the beans in it                                                      |
| First pour (estimate)  | 176 ml when the real bed holds 62% beans by volume                                                               |
| Swollen bed (estimate) | 6.0 cm if the bean volume doubles, with 1.0 cm of water over it and 4.8 cm of headroom under the rim             |

The modelled beans are ellipsoids 1.4 by 0.85 by 0.6 cm in alternating layers. They leave more gaps than a real bed, so a real jar holds about twice as many beans as the model shows. The pour volume, the packing, the doubling and the water cover are design estimates in `dimensions.yaml`, not measurements.

The checks establish static fit. Water uptake, the rise at each time, the effect of room temperature, how a child reads the ruler through the glass and the root direction need a physical trial. No family results are recorded.

## 🔬 Checked science

- Dry beans absorb water and expand as they soak.[^3] The height of the layer at each reading is for the child to measure.
- A bean's first root grows downward.[^1] The source describes a germinating seed; it says nothing about a bean held by a damp towel, so the card only asks the child to predict and look.
- Raw beans are not food: as few as four or five raw kidney beans can make a person ill.[^2] The source names kidney beans (red kidney beans carry the most toxin); the card applies the same caution to every dry bean as a simple safety margin.

## 📝 Changelog

- **v3.1** — Clarify step 1. Correct the English wording of the adult help, the challenges, steps 3 and 4 and building step 3.
- **v3.0** — Add a simpler start and a link to *Gel round seeds*. Set the suggested age to 7–12 instead of 5–12. Set the time to 75 minutes instead of 60. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Compare bean swelling at timed checks and sketch a prediction for the first root.
- **v1.1** — Update the sources for raw bean safety and swelling during soaking.
- **v1.1** — Add a bean symbol and cite water uptake and swelling.
- **v1.0** — Introduce *Sprouting bean jar* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: How to Cook Dry Beans from Scratch, University of Nebraska–Lincoln. <https://food.unl.edu/article/how-cook-dry-beans-scratch/>. "While beans are soaking, they are also doubling to tripling in their size." Fetched 2026-12-20.

[^1]: Biology 2e, section 32.2 Pollination and Fertilization, OpenStax. <https://openstax.org/books/biology-2e/pages/32-2-pollination-and-fertilization>. "As it grows downward to form the tap root, lateral roots branch off to all sides" Fetched 2026-12-15.

[^2]: Natural toxins in food, Lectins, World Health Organization. <https://www.who.int/news-room/fact-sheets/detail/natural-toxins-in-food>. "As few as 4 or 5 raw beans can cause severe stomachache, vomiting and diarrhoea." Fetched 2026-12-20.
