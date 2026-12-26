# 🎨 Little Makers Lab visual guide

![Little Makers Lab. Small hands. Big discoveries. Borovec et al.](banner.svg)

Use **Little Makers Lab** for the project name, **Borovec et al.** for the credit and *Small hands. Big discoveries.* for the English slogan. The printed series heading is **Rodinná dílna** in Czech and **Family Workshop** in English.

The [repository banner](banner.svg) shows the cardboard car crossing the paper bridge. Keep the rounded lettering, orange dot and underline together. Scale the full 1280 × 360 SVG proportionally on light or dark pages. If the slogan becomes too small to read, use the name in plain text.

## 🧭 Where to change the design

| Decision                                                                   | Shared source                                                           |
| -------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| PDF colours and type sizes                                                 | [Print style](../../templates/style.yaml)                               |
| Age ranges, faces, challenge colours and credits                           | [Project settings](../../content/project.yaml)                          |
| Lab font, margins, columns, panels, spacing and the bottom challenge block | [Common TeX](../../templates/common.tex)                                |
| Section layouts                                                            | [Card](../../templates/card.tex) and [guide](../../templates/guide.tex) |
| Covers, chapter introductions, navigation and contents                     | [Publication layout](../../tools/publication.py)                        |

Change the shared source and rebuild. Keep each lab’s `layout.tex` to section order. Use the [authoring guide](../authoring.md) for field names, safety, audience, sourcing and handoff.

## 📖 Choosing the page

### Book and chapter covers

- **Book.** Show eight different activities below the title and slogan. Mix subjects, shapes and colours using the ordered `cover` list in `content/project.yaml`. Choose clear silhouettes at small sizes.
- **Chapter.** Lead with the chapter number, title and a question. Use five to eight distinct activities from the chapter. Set `cover` in the chapter manifest to curate the selection. Otherwise use the first six, showing only available guides in smaller drafts. Stagger two rows of snapshots with overlapping borders. Keep the objects and localised captions visible and give every card its own non-overlapping link to the guide.
- **Age bands.** Below the artwork, show counts for **4–6**, **7–9** and **10–12**. Centre the face above the small age range on the left. Give the right side to a large bold count, using the smaller count size for three digits. Show one total per band. Count a distinct lab once in each band that overlaps its main age range. A lab for ages 6–8 counts once in 4–6 and once in 7–9. The bridge counts in all three bands. The car counts from age seven, while younger children have their own prediction task.

### Chapter map

Page two of the book is a one-page grid in chapter order. Each card links to its chapter cover. Give the first experiment’s vector drawing and the localized chapter title priority. Leave room for a two-line heading above a compact strip of three age counts. Repeat the three counts on that chapter’s cover with the same faces and colours. Show the ranges in a shared key. Check counts against the main activity ages, including zero and overlapping ranges.

Place one vector map between each chapter cover and its first reading. Fit every activity on this page by adjusting card height and artwork. Let the picture lead each linked card. It takes the left third, without the empty margin of the drawing. Set the name in a narrow column beside it, centred both ways, and reduce the type only for a name that does not fit. On the right stack age faces and range, clock and duration, and the five-segment difficulty bar. Give every face and clock the same size within a map, regardless of how many faces appear. Centre the entire icon-and-value group in its panel. Read across each row. Group by difficulty from easiest to hardest, then by time. Preserve chapter order for ties. Verify all local links in the standalone chapter and the whole book. Keep the final contents in reading order.

Use transparent artwork on map cards. Keep water, shadow, night sky or another surface only when it explains the experiment or preserves essential contrast. For a decorative backdrop needed on the lab page or cover collage, mark each self-closing SVG rectangle or path with `data-map="hide"`. Check the thumbnail against the card colour and keep all meaningful parts visible.

### Chapter introduction

Start with an `invitation` that a child might ask on the way to school or while playing. Connect several experiments or fields through a shared idea. For example, a melting ice cream on a bike ride can lead to hills, wheels, insulation and travel time. Follow with 2–20 illustrated readings. Pair short topics on A4. Place each question above an illustration and a short explanation, followed by three everyday examples. A reading that stands alone uses a full-width image.

Choose a few useful links. The map already lists every experiment. Reserve the optional `check` for a question that reveals understanding, such as predicting the direction and number of turns of a second gear. Show enough information to reason from the picture. The reading then gets its own page with a generous unruled area below the prompt. Another reading may carry a `sketch` in a smaller answer box when the question is a good one. A box under every reading would tire the child.

Panels end just below their longest text. A longer case gets a wider column, so the three cases stay level without empty space inside. `tools/publication.py` hands all the space left on the page to the answer boxes, with the question at the top of each box. A box lower than 100 pt is too small to draw in, so the build drops a `sketch` that would get one. Of two sketches on a page it keeps the later one if only one fits. A reading alone on its page leads with a full-width picture. A pair without a question gets larger pictures and its parts spread over the page. Never stretch a panel to fill a page. `make test` checks this in both languages.

In [Vehicles and transport](../../content/chapters/vehicles/langs/en.yaml), the ordered `lessons` keys match editable, language-neutral artwork such as `drawings/energy.svg` in the chapter directory. Use a 1000 × 360 viewBox. A paired picture prints at about a quarter of that width, so give its labels a `font-size` of at least 42. `make test` rejects a label under 10 pt. Put Czech copy in `langs/cs.yaml` and English in `langs/en.yaml`. Keep lesson and case keys in the same order across translations.

Each lesson has a `title`, a `principle` and three `cases`. State the cause in the principle and link each case back to it, as the [writing guide](../writing.md#-chapter-readings) shows. Give each case a short heading and one or two sentences. Use a local lab slug as its key to make the entire example clickable. The teal arrow marks that link. Other examples stand on their own. Check each Czech pair and the last page at print size. Shorten text that overflows and preserve shared type sizes. Proof English pages when producing that edition.

### One more round

The chapter map opens the first play sheet. Place the sheets after the readings in manifest order and use the same layout for the separate printable download. Each A4 page repeats the chapter, adult help reminder, solo option and column headings. Set up to eight activities on each sheet. The build uses as few sheets as the texts allow and shares the activities as evenly as it can.

Show the picture of the chapter map beside every activity, with the age at the right end of its linked title. Use the warm panel for a family game and mint for an investigation. Leave out boxes for writing, so that more activities fit. Use the same prompts in the online guide below the three age challenges.

Keep one set of columns on a sheet, with the headings directly above them. The build chooses the widest pictures that leave room for the texts and gives a long text a taller row. A long text also leaves its sheet with fewer activities, so keep both prompts short. Never reduce the type size.

Follow the title to the local activity in a chapter or book, and to its web guide in the separate download. Verify the last reading’s cross-chapter link, the map shortcut and every title after assembly. Preserve the book’s existing contents structure. Keep the play pages outside any individual guide’s page range.

### Comparison card

Follow the [bridge card](../../content/labs/paper-bridge/layout.tex) for a short comparison. Fit the opening, supplies, four numbered steps and a comparison drawing on one A4 page. For a card that serves any age from 4 to 6, put the picture sequence in `drawings/walkthrough.svg`. The card prints it to the left of the steps, at 43% of the text width. Keep the written steps to about ten printed lines so the card stays on one page. Use it at other ages when it helps the reader follow the sequence. Put the results table beside the explanation and finish with the age challenges.

On a card with a picture guide, keep the first attempt short. Place four illustrated steps on each following construction page. Continue step numbers across pages and show the page position beside the heading. Keep the return to the experiment visible alongside links to adjacent construction pages. Essential safety and preparation belong before the action they govern.

For a challenge with additional parts or skills, follow the [extension instructions](../authoring.md#optional-illustrated-extension). Keep the original age challenges. Add a full-width diagram, the extra preparation, three actions, a fair test and a blank space to record the result on a separate page.

### Construction guide

Use the [car guide](../../content/labs/rubber-band-car/layout.tex) for a build with several assemblies. Give supplies space on the opening page. Group three illustrated steps and one observation tip on each construction page. Put each drawing to the left of its step number, action and short instruction.

Follow with a trial page, then an explanation, troubleshooting and a challenge that changes one thing. Keep the full-size cutting sheet last so the instructions remain usable after cutting.

## ✏️ Writing for a child at the table

Write in Czech first. Keep the same five phases in translation. Pair each symbol with words from the [Czech key](../../content/guide/langs/cs.md) or [English key](../../content/guide/langs/en.md).

🔮 Predict → 🛠️ Build → 🧪 Test → 💡 Understand → 🚀 Improve

The child leads the experiment. Give one observable action, then a way to check it. The [writing guide](../writing.md) sets the voice and shows how to explain causes. For an adult-only operation, tell the child what to mark, when to ask for help and what to check afterwards. Give younger children their own task, such as choosing a starting line or predicting a distance.

> 📏 Polož knihy 15 cm od sebe. Co myslíš, kolik kostek most unese?
>
> ✅ Podívej se na most z boku. Kde se prohnul nejvíc?
>
> 🧑 Ukaž na střed kola. Popros dospělého, ať udělá otvor. Vyzkoušej, jestli v něm špejle pevně drží.

### Lab opening

![Challenge](../../content/guide/sections/challenge.svg) ![Kit](../../content/guide/sections/kit.svg) ![Observe](../../content/guide/sections/observe.svg) ![Record](../../content/guide/sections/record.svg) ![Age groups](../../content/guide/sections/age-groups.svg) ![Clock](../../content/guide/sections/clock.svg)

Put the child’s question and one view of the finished object on the left. Read the right column from the top.

The opening picture prints as a photo on a white card, held by a strip of tape on each corner. Keep the key parts of the picture away from its corners, because the tape hides up to 3% of it. `tools/typeset.py` draws the frame for both editions. It adds the frame around the full picture where the page has room and shrinks the picture a little on a full page.

1. Stack the age faces and range, the clock and duration, then the difficulty scale. Show age and time as icons with bold values and units only. Keep the small label below the difficulty rating. Fill the [five-segment scale](../../content/guide/difficulty.svg) from left to right. Each position keeps its own shade from light to dark purple. Leave unused segments white with a purple outline. The label and number of filled segments must work in greyscale.
2. Place the peach **For adults** box directly below difficulty. Explain the specific help required. Repeat 🧑 at the relevant step.
3. Give verification its own line below the adult box. Use the [verification pictograms](../../content/guide/verification/) for fit, simulation and a physical build, followed by the [child face](../../content/guide/ages/child.svg). Keep the lab row free of text. Place a single small-print key below the age note on every chapter cover, including standalone exports. Leave the main book cover free of verification symbols. Pair the four stamps with their names in the same order. Give completed checks a filled stamp with a thick rim. Pending checks have thin grey outlines. Every published lab has at least the geometry stamp. Keep ✅ for instructions.

![Cardboard](../../content/guide/supplies/cardboard.svg) ![Skewer](../../content/guide/supplies/skewer.svg) ![Straw](../../content/guide/supplies/straw.svg) ![Elastic](../../content/guide/supplies/elastic.svg) ![Books](../../content/guide/supplies/books.svg) ![Paper](../../content/guide/supplies/paper.svg) ![Blocks](../../content/guide/supplies/blocks.svg)

Use one shared two-row preparation table in both layouts. The first row has a gold materials heading and a turquoise tools heading. Use the lighter shade of each colour behind its list in the second row. Align the tops and bottoms even when one list is longer. Put materials consumed or incorporated in the project on the left. Put reusable tools and equipment on the right, including any tools reserved for adults. A bridge needs a sheet for each trial, but a group can share books and a ruler. Label personal items such as a comb explicitly. Reusable equipment can include items for one child only.

Give each supply an icon, a bold name, quantity, dimensions that affect fit and a suitable alternative in parentheses.

> 📚 **2 books of equal height** (2 matching sturdy boxes)

### Age challenges

![Young](../../content/guide/ages/young.svg) ![Child](../../content/guide/ages/child.svg) ![Teen](../../content/guide/ages/teen.svg)

Anchor **Improve** just above the footer on the card and the guide’s explanation page. Keep the heading, the easier start and the equal-width columns together. Set the next lab beside the heading on the right, with its title on the first line and the reason on the second. Print one column for each age group in the range, so a guide for 7–12 has two. Put the face in the top left of its column. Wrap the first two lines beside the face with a 2 mm gap, then use the full column width. Keep the numbers on the cover and lab opening. The age, order, icon and background colour come from [project settings](../../content/project.yaml) and also appear on covers. Write just the challenge in each translation. Reserve rose, lime and lavender for age groups throughout the book. Draw a round face with a high forehead and a curl, then a schoolchild with a full fringe, then a longer face with glasses. Keep the age differences clear in greyscale.

| 👶 4–6 years · Rose                                    | 🧒 7–9 years · Lime                                         | 🤓 10–12 years · Lavender                                                                  |
| ------------------------------------------------------ | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Notice or predict. Point to the bridge that bent most. | Measure or compare. Count the extra blocks the winner held. | Change one thing or check a calculation. Predict a new ranking at a 20 cm span and try it. |

### Padding inside panels

Anchor the title, opening illustration and facts column at the top. Let a longer prediction wrap naturally above the illustration. Distribute flexible space only below the opening group. Review a page when full-width gaps together exceed 20% of the printable height. Consider enlarging a diagram or adding a useful check, everyday example or trial tip. Preserve writing space, full-scale templates and modest gaps for translation. Keep the footer and bottom challenge block fixed. Use the shared `\panelpadding` for adult guidance, facts and supplies, and `\repairpadding` for the troubleshooting cards. Leave at least 2 mm above the faces and fault drawings and a clear gap below the final line. Keep room around the ends of text in both languages. Shorten wording or rearrange the page when a translation needs more space. Preserve the size of instructions, diagrams and writing areas.

The gaps below the supplies table and the age challenges may each shrink by up to 1 mm to absorb small differences between typesetting environments. Check that the gold rule stays on the same page as the challenges. If a translation needs an extra line on a crowded card, shorten the wording before changing the layout.

### Space for answers

Leave free writing areas blank and unruled. For measurements, use a table with clear row and column headings, units where needed and empty cells large enough for handwritten numbers. Put the bridge prediction beside the result for each shape. For the car, give each turn setting its own row and each run its own column.

### Troubleshooting

Pair cards of equal height. Give the longer text more width and align the dividing lines across the pair. Show the visible fault in a small schematic above a bold symptom on peach. Use arrows to show unwanted movement. Give one action to try on mint below it. Include a step link when revisiting a step would help. A final unpaired card can span the row.

> ![A band slipping around the axle](../../content/labs/rubber-band-car/drawings/slipping-band.svg)
>
> **The band slips**
>
> Unwind it and wipe the axle. Attach it again with fresh tape.

## 🧭 Navigation and shared components

- End each book and standalone chapter with linked contents listing chapters and labs only. Keep each chapter heading with its first lab. Include individual guide sections in the PDF bookmarks. Use translated titles and keep lab headings independent of chapter membership.
- Show the physical page number and total in the book or chapter footer. Use arrows for adjacent pages. The left link opens the contents, then returns to the cover from there.
- Count pages within a construction guide in the header. Underline and link each mention of the printed template in materials, steps and tips. Link **Template** in the footer to the same cutting sheet and **Back to guide** to the lab opening.
- Use 8 pt for the localized book name on the left and the linked credit `Borovec et al. / CC BY 4.0` on the right. In lab headers, link the chapter number and name to its map on the left and the experiment title to its first page on the right. Standalone labs use the localized book name on the left.

Arrange sections from the [card](../../templates/card.tex) or [guide](../../templates/guide.tex) in each lab layout. Reuse the [common styles and panels](../../templates/common.tex), [symbols](../../content/guide/) and [publication layouts](../../tools/publication.py) across editions.

## 🎨 Palette

Use the colour roles in [the print style](../../templates/style.yaml). Ink carries text, teal marks actions and links, and gold marks the footer rule. Pair the materials and tools headers with sun and mint list backgrounds. Keep sky for age, time for duration, mist for difficulty and peach for safety and adult help. Use distinct symptom and remedy fills across all troubleshooting rows. Use everyday for familiar examples, check for checkpoints, observe for diagram reading, explain for principles, starter for younger readers and skill for an additional technique. Chapter and lab contents rows have separate fills.

In a construction instruction, append 💡 followed by a short practical tip or 💥 followed by an unexpected observation. The shared renderer attaches one labelled note to that step. Keep essential actions and safety outside optional notes. The light bulb still marks Understand in a phase heading. The yellow Tip strip and pink Surprise strip have different vector symbols and explicit labels in both languages. Reserve surprises for real effects that the child can observe.

For standalone SVG editing, use the fixed input swatches listed in [`SVG_ROLES`](../../tools/typeset.py) as six-digit `fill` and `stroke` attributes. At PDF build time, hand-drawn diagrams, generated sheets, icons and vector covers take their corresponding print colours. Keep material colours and verification stamps distinct. Editing the print palette leaves original SVGs, the repository banner and realistic renders unchanged.

## 🔤 Type at printed size

- Use the smaller lab size beneath the chapter size in the end contents. Match each page number to its title. Fit chapters of up to 22 guides on one contents page in both exports. Use 27 pt rows by default, tightening only the longer chapters down to 24 pt including the gap. Centre a short list by sharing whitespace around the heading, rows and phase icons.

- Set lab instructions in Noto Sans Regular and headings in Bold. The TeX fallback is Latin Modern Sans. Use bold `font-family="Noto Sans, sans-serif"` for SVG labels. Put the font family, size and weight on each `<text>` element. The PDF converter can lose inherited group fonts or substitute its built-in sans serif.

- Use the shared 12 pt article class for lab instructions, with smaller supporting text. Use the shared title and section sizes from the print style. Make room for a long title by choosing a shorter phrase or the long chapter title setting.

- Prefer solid SVG fills and explicit paths for highlights, hatching and arrowheads. Check the exported vector PDF at print size. Some gradients turn dark and some patterns or markers disappear during conversion.

- Set `font-family="Noto Sans, sans-serif"` and `font-weight="bold"` on individual SVG dimension labels. Put `text-anchor="middle"` directly on each centred `<text>` element. The PDF converter can ignore fonts and alignment inherited from a group. Check the outermost labels for clipping.

- Aim for **14 pt dimension labels**, with a minimum of 13 pt in the finished A4 PDF. At an 80 mm printed width, 10 units on a 160-unit SVG view box give about 14.2 pt. A height limit can shrink a tall figure.

- Move labels outside narrow parts and draw leaders. Spread crowded measurements across steps. Keep the full set on the cutting sheet and preserve its 1:1 scale.

## 🖼️ Two views of the same experiment

### Finished object

Follow [craftsmanship children can reproduce](../authoring.md#craftsmanship-children-can-reproduce). Put the whole finished toy in the opening and show it again at the end of assembly. Choose a low three-quarter view that shows the front, working side, supports and direction of motion. Use an overhead view for alignment or clearance, then return to the whole model. Check the silhouette at map size without its title. A child should be able to point to the moving part and recognise the material they have at home.

Keep the same proportions, folds, hand-drawn markings and attachment points in the pattern, assembly diagrams and rendered scene. Show the real task with a visible load, passenger, pointer or target when useful. Treat optional dressing as an explicit build choice. Never imply that a static wheel rolls, a decorative light works, or a mechanism produces energy without a tested connection.

Build a dimensioned 3D model for every lab. Check how parts meet before rendering. Frame the object at a child's working height with soft light and recognisable materials. Stage the model where a child actually tries it. Use a smooth floor and a clear lane for moving cars, a steady kitchen table with a contrasting work surface for chemistry, and a shallow basin or bath for boats when the guide specifies it. Keep tabletop vehicles on the table when it is the measurement reference. Show a lake only for a supervised outdoor activity designed for that site. Keep waterlines, bottom clearance, steering and the launch direction visible where relevant.

For outdoor skills, show a clear garden path for a walking trial or a steady picnic table for a tabletop model. Match the surroundings to the model scale. Keep foliage behind the materials and check both camera angles for branches or heavy shadows hiding a measurement. Reuse the [garden scene](../../tools/garden.py).

Make the action easy to spot at thumbnail size. Use a few scale cues such as floorboard seams or a basin rim. Keep unrelated props out of the way. The only extras are up to three of the lab's own tools, which `tools/props.py` takes from the Czech supply list: a pencil, ruler, scissors, tape, string or towel. Each must lie on bare table or floor, show whole in both views and stay clear of the build. The camera never steps back for a tool, so a lab without room shows none. The build is the subject of the picture, so keep it large and apart from its background.

- **Fill the frame.** Place loose parts close together and choose a camera that foreshortens empty floor. Let a long carpet, lane or wall run out of the picture before the build shrinks. A distance that the child measures never changes for a picture. `tools/staging.py` moves the camera closer when the whole build lies in the frame, up to 1.4 times, and leaves a 4.5% border.
- **Part the colours.** No visible part may nearly match the ground behind it, such as a blue book above a blue floor. When a part comes closer than 23 units of CIELAB colour distance, `tools/staging.py` gives a plain table or floor another colour from its palette, if that clearly helps. It leaves grass, trays, dark rooms and tables shown with their legs alone. Check there by eye, and choose another material for the part when its drawings allow it.

A cool painted floor separates kraft cardboard from the background. A pale neutral surface suits the yellow bridge and dark teal books. Use the shared [room surfaces](../../tools/playroom.py) when they fit the model. Keep contact shadows visible.

Reserve realistic renders for book, chapter and lab openings. Use SVGs throughout the vector edition. A static render cannot establish motion, load capacity or usability.

For water scenes, show a moulded plastic vessel with a readable rim, wall thickness and supporting surface. Separate the waterline from the rim with reflections, transmitted colour and a visible contact edge. Preserve dyed layers and cloudy samples. Keep deliberate test materials recognizable. Verify that a child can locate the surface, submerged part and outlet in the printed view.

### Shared hands, tools and numbers

Take hands and tools from [hands](../../content/guide/hands/), [actions](../../content/guide/actions/) and [supplies](../../content/guide/supplies/). Take a flat ruler, a clear cup, a probe thermometer, a stopwatch, a pouring jug, an ice cube one red or blue coloured pencil and a brush with a long handle from [scene](../../content/guide/scene/). Scene symbols appear in pictures only, never beside a supply. Choose the hand by what it does: write, point, pinch, open pinch, grip, open grab, hold an edge, press, push, cut, hold or open palm. The hands are traced from a posed three-dimensional hand of the [MakeHuman project](https://github.com/makehumancommunity/makehuman/blob/master/LICENSE.md), whose bundled models are released under CC0 1.0, and painted in the shared style. To add a pose, follow [the hand scripts](../../tools/hands/README.md). Never redraw one by eye. Its `data-anchor` marks the fingertip or blade tip that must touch the object. The build keeps every copy identical to its source.

#### Place each hand where a real hand would be

A picture of a hand is an instruction. The child copies what they see, so the hand must do the job in the drawing as it would on the table. These principles hold for every new drawing and for every revision of a finished lab.

01. **Start from the job.** Pick up the real thing, or a similar one, and act out the step. Name what the hand does: push, lift, hold still, press, turn, guide or show. The job chooses the hand. Remove a hand that does nothing.
02. **Show the action, not only the hand.** A still hand near a thing can mean put, press, pick up or wipe. Show how the thing moves with an arrow, and show what changes: wet and dry, open and closed, before and after. A movement there and back has an arrow with two heads. See the sponge in `content/labs/overflow-cup/drawings/build-4.svg`.
03. **Touch where the force acts.** Push from behind the movement, lift at two opposite sides or from below, and carry by the handle when there is one. A pinch belongs to a thing that two fingertips really carry, such as a thread, a pin, a seed or a coin. A thing with some weight or width rests in the whole hand. Fingers cannot close on the middle of a wide face.
04. **Hold the whole thing.** The thumb and the fingers lie on opposite sides with the thing between them. Every finger rests on the thing or is hidden behind it. No finger begins in the middle of a surface.
05. **Follow the shape.** Turn the hand with a tilted thing. Match its width at the place of contact, its taper and its curves.
06. **Respect front and back.** The thing hides what is behind it, and the hand hides what it covers. Behind a wide thing, most of the hand is out of sight.
07. **Give the hand a possible arm.** The arm comes from a free side, with a straight and comfortable wrist. It never passes through the table, a wall or the thing.
08. **Keep one real size.** Scale the hand by the real size of the thing and keep that scale through the lab. An enlarged detail enlarges the hand and the thing together.
09. **Leave the evidence in view.** The hand never covers the joint, mark, scale, number or arrow that the step is about.
10. **Agree with the words.** The hand does what the step says. The same action has the same hand, side and direction in the steps, the walkthrough and the opening picture. A step for two hands shows two hands.
11. **Ask for a missing pose.** When no shared hand can do the job, add one to the shared set. Never force a wrong one into place.

The same principles apply to tools. A blade meets the cutting line, a pencil touches the paper with its tip, and a spoon is held by its handle.

Choose the hand and its contact from this table.

| The child                                       | Hand                                          | Contact                                                                                                      |
| ----------------------------------------------- | --------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| slides a block, book or box                     | `hands/push`                                  | the side behind the movement, never the middle of the face                                                   |
| slides something small or flat, such as a coin  | `hands/point`, turned                         | the edge behind the movement                                                                                 |
| lifts, sets down or holds a wide thing          | `hands/span`                                  | thumb and fingers on two opposite sides                                                                      |
| holds a thread, pin, seed, coin or bead         | `hands/pinch`                                 | the thin part itself                                                                                         |
| holds a board, tray, book, ruler or stiff sheet | `hands/edge`, the thing, `hands/edge-front`   | the edge nearest the arm, with the thumb on top and the fingers underneath                                   |
| writes, draws or paints                         | `hands/write`, the tool, `hands/write-front`  | the tip of the tool on the paper; the tool leans back into the web of the thumb                              |
| holds a glass, cup, can or bottle               | `hands/grab`, the thing, `hands/grab-front`   | an open hand behind the thing: only the fingertips on the far side and the thumb show                        |
| holds a handle, stick or thin tube              | `hands/grip`, the thing, `hands/grip-fingers` | the fingers close round the thing                                                                            |
| pushes the plunger of a syringe                 | `hands/plunge`                                | two fingers hook in front of the flange and the thumb pushes the end of the plunger                          |
| holds up a thumb to measure or sight            | `hands/thumb-up`                              | the tip of the thumb, with the sleeve over the end of the forearm                                            |
| cuts with scissors                              | `hands/cut`                                   | the thumb goes through the upper loop, two fingers through the lower one, and the blades point along the cut |
| presses down or keeps something from sliding    | `hands/press`                                 | the top, with the arm above the thing                                                                        |
| carries something from below                    | `hands/hold`                                  | the underside                                                                                                |
| sticks down a small piece of tape or a sticker  | `hands/point`                                 | the piece itself, with at least half of it in view                                                           |
| creases a fold                                  | `hands/point`, with a two-headed arrow        | the fold line, with the arrow along it                                                                       |
| turns a disc or wheel                           | `hands/point`, with an arrow along the rim    | the rim, never the centre                                                                                    |
| squeezes the bulb of a dropper                  | `hands/pinch`, with two short arrows inwards  | both sides of the bulb                                                                                       |

- **Direction.** The arrow starts at the thing and points away from a pushing hand and towards a pulling hand. A hand in front of the movement would stop it.
- **Arm.** Turn or mirror the hand until its arm enters from a free side, usually the nearest edge of the picture. The arm never runs through the table, the wall or the thing. Two hands of one child enter from the same side or from the left and right, never from opposite ends.
- **Size.** Change the scale evenly. The open pinch suits a thing about 45 units wide at scale 1. A thing much wider needs two hands or a push.
- **Order.** Draw the thing first and the open pinch over it, so that the fingertips cover its edges.
- **Fingers in front of a wide thing.** When the fingers should show instead of the thumb, draw `hands/grip`, the thing and `hands/grip-fingers`, and give the two layers different places. At scale 1, the contact point of `hands/grip` lies 10 units inside the edge nearest the arm, and that of `hands/grip-fingers` lies 24 units inside the far edge, so that the knuckles bend round that edge. This suits a thing 35 to 60 units wide. A thinner thing keeps one transform for both layers.
- **The thing passes through the hand.** A fist drawn on top of a cup or stick only covers it. Always draw the back layer, the thing and the front layer, also for a thread or a thin stick. When a cup pours, the arm meets its side, never its base.
- **Syringe.** The contact point of `hands/plunge` is the outer face of the plunger disc. The flange stands 23.5 units before it at scale 1, right behind the two fingers, so choose the scale by that distance. The hand pushes to the left as drawn. It suits a plunger pulled out by about 4 cm. With a longer plunger, one hand holds the barrel with `hands/grip` and the other pushes with `hands/push`. The fingers cover the end of the scale, so show a reading in a second picture without the hand.
- **Writing.** The contact point of `hands/write` is the tip of the tool on the paper. Draw the tool at 0.8 of the scale of the hand and turn it by 3 degrees less, because the symbols lean by 45 degrees and the hand holds them at 48. A thicker brush sits further forward in the fingers. The automatic check reports a pinch near the tip of a pencil, pen, crayon or brush.
- **Scissors.** The contact point of `hands/cut` lies between the tips of the blades, at the same place as in `actions/cut`, so one can replace the other. Put it on the cut line and turn the blades along the line, never across the edge being cut. The uncut material lies ahead of the tips. Let the arm enter from outside the part and mirror the hand when it would cover a number, a mark or the adult sign. Use the bare `actions/cut` only as a sign in a list of parts, on a cutting sheet or where the scissors touch nothing. The blades have a straight cutting edge and only their back is curved.
- **Tilted or tapered thing.** Turn both layers of the hand by the same angle as the thing, so that the arm meets its side squarely. Put the contact point on the real slanted edge, below the rim, and keep the thumb off the opening. See `content/labs/water-vortex/drawings/build-3.svg`.
- **All four fingers on the thing.** Every knuckle lies on the outer edge of the thing, the little finger too. On a bottle neck, make the hand smaller or move it until no finger starts on the widening shoulder. A finger that begins in the middle of a surface seems to float.
- **Behind a wide thing.** The palm and most of the fingers are hidden by a glass or bottle. Draw `hands/grab`, then the thing, then `hands/grab-front` with the same transform. The contact point is the edge of the thing nearest the arm, where the root of the thumb crosses it. Choose the scale by the real size of the hand: a child's palm is about 6 to 7 cm across, which is 40 units at scale 1. The fingertips show beyond a thing up to about 45 units wide. Behind a wider thing they stay hidden, and only the thumb and the wrist show. A closed fist in front of a wide thing is wrong.

##### Faults to look for

| In the picture                                                                   | Principle | Repair                                                                |
| -------------------------------------------------------------------------------- | --------- | --------------------------------------------------------------------- |
| a flat hand rests on a thing and nothing shows what happens                      | 1, 2      | the hold that does the job, an arrow and the changed state            |
| a fist lies on a cup, glass or bottle                                            | 4, 6      | open grab behind the thing with the thumb in front                    |
| a pinch in the middle of a block, box or sheet                                   | 3         | open pinch over two sides, or a pinch moved to the edge               |
| a flat hand on top although the thing slides sideways                            | 1, 3      | push from behind the movement                                         |
| a hand on the side of a bucket or pan that has a handle                          | 3         | grip round the handle                                                 |
| a pencil or brush hangs from the fingertips                                      | 1         | the writing hand, with the tool resting in the web of the thumb       |
| a pinch holds a tube, stick, board, box, cup or book                             | 4         | grip, edge, open pinch or open grab, by the shape of the thing        |
| an upright hand on a tilted thing                                                | 5         | turn both layers with the thing                                       |
| a hand larger than the thing in one step, tiny in the next                       | 8         | one scale from the real palm width                                    |
| fingers over the mark, scale or joint                                            | 9         | move or mirror the hand                                               |
| a hand beside the thing, touching nothing                                        | 1, 3      | move the contact point onto the thing, or remove the hand             |
| a tool, jug, ruler or lifted part works or stands by itself                      | 1, 10     | add the hand that holds it, in small and fault pictures too           |
| a step for two hands shows one, or a part is pulled while nothing holds the body | 10        | draw the second hand                                                  |
| a held thread, string or tube ends at the fingertips                             | 4         | let it run on past the hand to its real end                           |
| a movement arrow is blue, far from the moving thing or hidden by the hand        | 2         | teal arrow that starts beside the moving thing, with its head in view |
| a turning arrow lies in the wrong plane or on the far side of the wheel          | 2         | start it at the fingertip and follow the rim                          |
| an enlarged part beside a hand of normal size                                    | 8         | enlarge the hand and the thing together                               |
| a pinch on tape that already lies flat                                           | 3         | press on the tape, with half of it in view                            |
| a pencil or blade in the air beside its line                                     | 3         | move the tip or the open blades onto the line                         |
| a part fixed in one step is missing in the next picture                          | 10        | keep the state of the assembly                                        |
| a finger could point or tap                                                      | 2         | add a short arrow for the tap                                         |
| the small picture shows an arrow, the large step a hand                          | 1, 10     | show the same hand beside the arrow                                   |
| the arm lies where water, a car or the lifted part will go                       | 9         | bring the arm from the side that stays free                           |
| in a view from above, the arm comes from the far side of the table               | 7         | let the arm enter from below, left or right, where the child sits     |
| a hand inside a glass or box is drawn in front of its wall                       | 4         | back rim, thing, hand, then front wall and front rim                  |
| a hand presses where no tape, glue or clip is drawn                              | 3         | draw the fastener beside the fingers                                  |
| a carried thing is held at its leading end                                       | 3         | hold it at the end away from the target                               |
| two things in one view follow different scales                                   | 8         | give the view the scale of its longest marked length                  |
| the picture shows the action and its result at once                              | 10        | draw the part just before its place, its target empty                 |
| two actions that follow each other share one panel                               | 2, 10     | show the first action, or split the panel                             |
| the result picture looks the same as the one before                              | 2         | show the part or change that the step has just added                  |
| liquid slopes with a tilted jug, or a drop falls sideways                        | 2         | level surface that touches the spout, drops fall straight down        |
| 4 × beside a liquid                                                              | 2         | put the spoon or cup that is counted beside the number                |
| a thing at the mouth of a face seen from the front                               | 4, 7      | show the head in profile, with the thing at the lips                  |
| the child’s own arm enters from outside the body                                 | 7         | start the arm at the body and match the thumb to that arm             |
| a loose ruler or template while the other hand draws                             | 10        | add the hand that holds it down                                       |
| a spoon, straw or stick crosses the wall of its cup                              | 4         | let it leave through the opening                                      |
| goggles float beside a bare face after they were put on                          | 10        | draw them worn                                                        |
| a fault picture has an arrow for the remedy                                      | 2         | show only the fault                                                   |

##### Check every hand

`tools/artwork.py check` finds a missing layer and a fist on a thing that is too wide. It cannot judge a natural hold. Look at every hand in the lab at print size with the words covered, and answer five questions.

1. What does this hand do? Say it in one verb from the picture alone, then compare it with the verb in the step. Two possible verbs mean that the action is not shown.
2. Would the thing move, stay or lift as intended if a child held it exactly like this?
3. Where is each finger and the thumb? Does any begin or end in the middle of a surface?
4. Where is the rest of the arm, and is the wrist comfortable?
5. Can you still see what the step is about?

A hand at real size sometimes hides the joint or the mark. Then draw it as large as the evidence allows, at least half of its real size, and give all hands in that view one size. A close crop hides a hand that is too small, so judge the size on the whole drawing.

One "no" or "I cannot tell" means a repair. Then compare the step with the walkthrough and the opening picture.

#### Shared drawing style

Every shared symbol looks as if one person drew it.

- **Line.** Draw one even line, 1.7 wide in a 64-unit box, with round caps and joins. Use 1.2 for fine detail.
- **Line colour.** Outline each part in a darker shade of its own colour. Choose it from the table.
- **Shade.** Light comes from the top left. Give each main part one flat, soft shade along its lower right edge. Give a shiny part one small highlight.
- **Paint.** Use plain shapes with six-digit colours. The PDF converter drops gradients, filters, clips, masks, transparency and dashes.

| Part                       | Line      |
| -------------------------- | --------- |
| Skin, wood, cardboard      | `#8F4A26` |
| Yellow, gold, straw        | `#8A5A12` |
| Red, orange, pink          | `#9C2F22` |
| Green                      | `#1F6B45` |
| Teal                       | `#0B5A55` |
| Blue                       | `#1F4E86` |
| Purple                     | `#5A3A94` |
| White, clear, metal, paper | `#4A6273` |
| Black, rubber, graphite    | `#153449` |

#### Real proportions and numbers

Draw everyday objects in their real proportions. Compare the outline with `dimensions.yaml` before drawing it. A hen's egg is 1.3 times as long as it is wide. Drawn twice as long, it reads as a potato.

A number in a picture answers “how long”, “how many” or “which part”. Give a length its unit and a line with two ends. Use × for a count. Leave out a number that needs the text to explain it.

### Building steps

When a small symbol hides a change of position, use the [large picture guide](../authoring.md#picture-guide). Give each stage nearly half the page width. Keep a stable viewpoint, the whole apparatus and the previous attachment visible. Show the real object on both sides of a change. For flowing water, show both vessels, relative heights, both hose ends, waterlines and the release point. Arrows supplement the visible change. Test the drawings at printed size with the final answer covered.

Draw the assembly as it looks **at this step**. Keep previously joined parts together and leave out parts that come later. Use editable, language-neutral SVGs with numbers, unit symbols, arrows and part marks.

- **Ages 4–6.** Give the child a picture sequence they can follow with the words covered. Show the start, each essential action, what to look for and where to ask an adult. Use the same step numbers in the pictures and the accompanying instructions.
- **Ages 7–9.** Show the action and expected change, with a short written cue for each important step. A clear picture of a simple comparison can serve as the visual guide if it shows what to change and observe.
- **Ages 10 and up.** Written steps can carry familiar actions. Illustrate unfamiliar techniques, orientation changes, joints and measurements when a picture makes the instruction clearer.
- **Show where.** Pair every cropped joint with a small view of the current assembly. Keep a recognisable feature in the same position across views, such as the car’s rear notch on the left.
- **Highlight one spot.** In the small view, leave the active joint in full colour and lighten the rest with a 55% white overlay. Centre a bold blue ring with a narrow white rim on the joint. Connect the ring to the enlarged view with two thinner blue lines clear of the action. At A4 size, check that the joint stands out in greyscale and that the surrounding model is still recognisable.
- **Mark where the picture stops.** In an enlargement or partial view, draw a thin, continuous, freehand wavy break line wherever material continues beyond the picture. Carry it across every cropped layer. Keep real edges, holes, corners and notches in solid outline. A complete part shown larger still has its real outline. Use the same convention in troubleshooting. Keep break lines off cutting templates and distinct from dashed folds, red cuts and blue leaders.
- **Show which way.** For a turn or flip, show the starting and ending views with a recognisable part in both. Show the path of a moving part with an arrow. A child should be able to match the picture to the object without interpreting a rotation axis.
- **Choose the view for the task.** Use a straight view for [measuring a gap](../../content/labs/rubber-band-car/drawings/wheel-spacing.svg). Check against the 3D model and use an oblique view when depth matters, as in [threading the pin](../../content/labs/rubber-band-car/drawings/elastic-loop.svg). Show what passes in front, behind or through the other part. If a joint is hidden, expose just enough to see the connection.
- **Test the picture first.** Cover the paragraph at A4 size. Can you point to the part on the whole object, match the face in view, follow the motion and see the expected fit? If any answer is unclear, change the picture. Keep the text for the action, checks and safety.

Use dashed lines and curved arrows for folds, green hatching for glue and a yellow strip for tape. Keep shapes, line patterns and words distinct in monochrome.

#### Visibility check

1. Pick a viewing direction and name the nearest face. Trace a line from the eye to each important mark, joint, load and moving part. Stop at the first opaque surface. Hide the covered portion, including the far side of a wheel or the middle of a path behind a wall.
2. Trace the arrows too. A leader may point to a visible edge. A motion arrow must follow a possible route and end at the intended position. A dotted line through an opaque panel does not explain where a hidden part goes. Show the approach and exit, turn the object or add a clearly marked cutaway with a matching whole view. Preserve a landmark across the turn. Keep dashed folds distinct from paths and measurement guides.
3. Compare the picture with the model at that step from that direction. Cover the words. Ask which parts are attached, loose, behind something or shown in a separate trial. If two positions look like two objects, split the frames. Check at A4 size in colour and greyscale.

For example, a front view of a van can show a wheel lifting off a board. Its solid front panel hides a parcel on the floor. Show the load placement through the open side first, then use the front view to show the gap under the wheel.

#### Check that it could work

A drawing can be tidy and still show something that cannot exist. Follow every part of the mechanism before you check the style.

1. **Turn about the real axis.** A wheel, lever, door or handlebar keeps its pivot in the same place in every position. Rotate the whole part about that point. Never tilt it about its own middle. The front wheel and the handlebar of a bicycle both turn about the end of the frame.
2. **Keep joints joined and lengths equal.** An axle passes through the middle of its wheel, a string reaches both of its knots and a rod keeps its length when it moves. Parts touch without passing through each other, and nothing floats without support.
3. **Drive in the right direction.** Outer gears turn against each other and an open belt turns both wheels the same way. A lever lifts on the far side of its pivot. An arrow shows the motion that the drawn position allows.
4. **Obey the forces.** Water lies level and flows down, a loose string hangs, a load pulls straight down and a balanced beam rests at its centre of mass. Things sink, float, lean and fall to the side the explanation names.
5. **Get light, circuits and sky right.** Rays are straight between surfaces and bend towards the normal in glass or water. A shadow points away from the light. A circuit is a closed loop between both poles. The lit side of the Moon faces the Sun.
6. **Match the words.** The drawing shows the same number, order, side and result as the step and the 💡 reason.

#### Reference for enlarged details

![A blue ring isolates the pin on the faded car. Two lines lead to the enlarged pin passing through the elastic loop.](../../content/labs/rubber-band-car/drawings/elastic-loop.svg)

In step 13 of the car guide, the rear notch and wheels orient the reader. The ring marks the pin beside the front wheels. The enlargement shows the pin passing through the loop, and the wavy lines show where the cardboard and band continue. Use this same treatment for [measured clearances](../../content/labs/rubber-band-car/drawings/wheel-spacing.svg) and [generated views](../../content/labs/rubber-band-car/scripts/car_parts.py) such as steps 14 and 15.

## 🖨️ Proof before reusing a layout

1. Inspect a complete Czech example at 100% on A4. Compare the English source for matching quantities, instructions and precautions. Check the longest headings, accents, symbols, diagram labels, panel edges and footer for clipping or overlap.
2. Compare illustrated and vector openings. Check the contrast of wheels, supports and folds in colour and monochrome.
3. Follow a cover picture, contents entry, bookmark and return link. Check the printed page number against the destination. Try the cutting sheet links in the guide.
4. Ask a child to identify the first action and which supplies can be shared. Print a sample and try drawing a prediction and writing in every measurement column. Check that each problem lines up with its remedy.
5. Print the cutting sheet at 100% without fitting it to the page. Measure both sides of the **5 × 5 cm** square before cutting. Correct any scaling error and print again.
