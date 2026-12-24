# Resuming the project

Read [the aims and settled decisions](docs/decisions.md) first. Git holds everything needed to continue. `.private/MASTER.md` adds private history when available. Treat historical proposals and unverified assumptions as background.

- Communicate with the family in Czech unless they request another language. Preserve the family credit **Borovec et al.**
- Use English for project documentation, code, file names and directory names.
- Start each H1 and H2 in reader-facing Markdown with a relevant emoji. Preserve working heading links. Use GitHub alerts sparingly in READMEs. Put the marker such as `> [!NOTE]` on its own line, then start the next line with `>`. Structure agent instructions with headings, lists and fenced examples.
- Write activities, worksheets and the book outline in Czech first. Treat `langs/cs.yaml` as the source and `langs/en.yaml` as the English translation. Keep activity identifiers stable across languages.
- Keep `OUTLINE.md` as the English translation of `content/langs/outline.cs.md`. Preserve the numbered chapter symbols. Show actual distinct guide counts from each chapter manifest in both summary tables. Keep selection targets in the introductory prose.
- List experiments in the same order in both outlines. Give each experiment one bullet with its **bold name** followed by one sentence describing what the child will try or observe.
- Keep at least 20 distinct ideas per chapter, with no upper limit while each idea stays distinct. Select at least 20 guides per chapter, with at least 22 for Outdoor survival skills. Check neighbouring chapters before adding an idea. Growing the number of labs is welcome; avoid oversampling. Replace a lab only when another lab already shows the same phenomenon in the same way. Keep or add a close relative when it takes an opposite or creative approach to the phenomenon, or uses very different materials or tools, so a child who lacks one set of supplies can still try the idea. A change of size or a minor material swap alone belongs in 🚀 Improve. The aims behind every choice: teach children nature science, keep them busy and teach playfully, and collect inspiration. Keep the outline totals, README and private appendix in sync. After the standalone proofs pass and the lab joins its chapter, place a plain ✓ before its bold name in both outlines, as in `- ✓ **Ruler seesaw** – …`. Keep pending ideas unmarked. This denotes implementation only.
- Keep coordination and working documents in `.private/`, and uploads and downloaded references in `.references/`. Keep both directories out of version control. Write each lasting rule, decision or open check into the versioned guide that owns the subject, as [what belongs in Git](docs/decisions.md#-what-belongs-in-git) describes. Never make a versioned file depend on a private one. Maintain ignore rules in `.gitignore` only.

> Do not commit without an explicit user instruction.

## Setup and builds

Follow the setup in `README.md`. Preview system dependencies before installation.

```bash
DRY_RUN=1 make install
```

The family runs `make install` on macOS or APT-based Linux. Windows setup is skipped.

- Run `make list` for names. Use `make lab <name>` or `make chapter <name>` for focused builds.
- Run `make cs` for the whole Czech book. Use `make en` when producing an English edition. Routine render validation uses Czech only.
- Keep Python dependencies, package metadata and tool settings in `pyproject.toml`. Run focused pytest cases in `tools/_tests/` while editing and `make test` before handoff.
- Run `make lint` for the project's pre-commit checks.
- Inspect the generated A4 book in `build/<language>/`, chapters in `build/chapters/<language>/` and labs, templates and page extracts in `build/labs/<language>/` and preserve original samples. Verify that clean builds use only versionable sources.

### Print editions

- **Default** — Use realistic, locally rendered opening images for books, chapters and labs. Show one render of the finished object on each lab opening. Give book and chapter covers a collage of five to eight different experiments. Keep everything else vector-only.
- **Vector** — Add `VECTOR=1` to a book, chapter or lab build to use SVG artwork throughout. Insert `vector/` before the language in each output path. The vector edition must contain no embedded bitmaps.
- **Illustrated book only** — Use `make illustrated` as an alternative to produce just the illustrated book in `build/illustrated/<language>/`.

For example, compare the same lab in the default and vector editions.

```bash
make lab rubber-band-car
make lab rubber-band-car VECTOR=1
```

### Publication layout

- Edit shared PDF colours and type sizes in `templates/style.yaml`, common lab panels and spacing in `templates/common.tex`, and cover, introduction and contents layout in `tools/publication.py`. Never restyle an individual lab to fit extra text.
- Follow [the visual guide](docs/brand/README.md) for page design, child-led wording, illustration and proofing. Update that guide when shared conventions change. Verify the one-page card and the construction guide before applying a layout change to a larger batch.
- Alternative materials and mechanisms are welcome when they preserve the learning goal and a fair test. Compare the rendered lab side by side with the matching pilot using the [authoring checks](docs/authoring.md#-proof-and-hand-off). Keep the layout and illustration style consistent and show the actual parts used.
- Give the book and every chapter a cover. Show one total per age group. Count a lab once in every group that overlaps the suggested ages of the full activity. The age range is a promise. It names the ages at which a child can most likely do the whole activity alone, with an adult doing at most a tenth to a fifth of the work. Use whole groups, such as 4–6, 7–12 or 4–12. When an activity needs more help, simplify the build, prepare a part in advance or raise the age. Print one challenge for each group in the range and none for a group outside it. Offer each lab at several levels. The `easier` line gives one simpler start or a real job for a younger child, without an age badge or a place in the count. The challenges make it harder. The `next` entry in `meta.yaml` names one related lab and the `next` line in each language says why to go on, so the labs form a trail. Every lab stays complete on its own. Read age groups, colours and face symbols from `content/project.yaml` for covers and the improvement columns. Show the age range on the cover and lab opening. Wrap each progressively harder challenge around its face at the top left. Use the matching age colour and omit repeated age labels.
- End the book or standalone chapter with one linked contents section listing chapters and labs only. Keep guide subsections in the PDF bookmarks. Link mentions of the printed template in supplies and instructions to the full-size sheet. Check the bookmarks, physical page numbers, inline links, template return and relevant step links. Leave writing and drawing areas completely unruled. Keep the lab title, opening image and sidebar together at the top. Balance spare space below them. Review full-width gaps exceeding 20% of printable height in total, preserving useful response areas and smaller translation buffers. Anchor the whole 🚀 Improve section immediately above the footer.

## Lab authoring

Follow [Write a lab](docs/authoring.md) before drafting. Compare the matching pilot, state the distinct learning goal and check the sources, risks, location, budget and evidence. When delegating, give each lab one owner. The parent integrates shared changes and chapter references, then checks the assembled editions. Use the brief at the end of the guide.

- For parallel labs follow [parallel authoring](docs/authoring.md#parallel-authoring). Each worker edits only the assigned lab, runs only that lab’s builds and checks only owned paths. The parent owns shared files, the handoff, chapter and book assembly and repository-wide lint. Use a settled set of sources for each combined build.
- Before revising more than a few labs, read [Produce many labs well](docs/production.md). Let `tools/repair.py` and the checks do the mechanical work first, pack what each worker needs and measure the cost and the reviewer’s repairs on five labs before starting the rest.

### Talk to the child and explain why

Follow [the writing guide](docs/writing.md) for every lab text and chapter reading. It gives language-neutral rules, the evidence and a checklist. Worked examples sit in one file per language. Write the Czech source first and keep each translation at the same causes and register.

- **Voice.**
  - Speak to one child, in the informal form where the language has one, in the present tense with active verbs. Write one idea per sentence.
  - Use the same word for the same part throughout a lab. Prefer concrete nouns the child can point to. Name an abstract word only after the child has seen what it names.
  - Be warm and direct. Humour is welcome, baby talk is not. Never make the science false to save words.
- **Explain a cause.** The 💡 `reason` and each reading `principle` state "X does Y, so Z." A name for the effect or a restatement of the result is not an explanation.
  - Start from what the child saw in the test and close the loop on their prediction.
  - End with one everyday place where the same cause acts.
  - Keep decoration and side facts out of the explanation.
  - Use at most one analogy, and say where it stops. If the model works differently from the real thing, say how.
  - Let the test confront a common idea. Never call a child's idea wrong.
- **Keep curiosity.** The 🔮 question starts from something familiar and asks about a result the child cannot know yet.
  - Do not reveal the answer in the title, the opening picture or the question.
  - Ask open questions, not yes or no. Treat a wrong guess as useful.
  - Let each 🚀 challenge reopen exploration at the level of its age group: 4–6 notices a change, 7–9 compares a measurement, 10–12 changes one thing and tests a new guess.
- **Steps.**
  - Give one action per sentence and one operation per picture. End each step with something the child can see or check.
  - Give waiting times with ⏳ and say when to stop.
  - For ages 4–6, the pictures must carry every action while an adult reads the text aloud.
- **Anchor the science.** Follow [anchor every scientific claim](docs/provenance.md#-anchor-every-scientific-claim). List each claim in a lab's README section `## 🔬 Checked science` or in the chapter's `references.md` with a footnote that names the source, a quote of at most 25 words and the date fetched. Fetch, read and match the page in the same session. Never cite from memory or from a search result. If you cannot verify a claim, write `unable to verify`, never invent a link, and change the card to what a source supports. Use only the allowed sources.
- **Readings.** A reading goes from question to principle to three everyday cases. Link each case back to the principle in words. Make each case title match its text.
- **Language notes.** Follow the file for your language in [writing examples](docs/writing-examples/): [Czech](docs/writing-examples/cs.md) covers perfective verbs and gender-neutral questions, and [English](docs/writing-examples/en.md) covers a faithful translation in British spelling. Add a file named by language code for a new edition.

### Design for a second demonstration

- Apply [craftsmanship children can reproduce](docs/authoring.md#craftsmanship-children-can-reproduce) to working models. Choose a recognisable silhouette made with simple cuts, folds and joints. Show the finished build in the opening and the last assembly picture. Test recognition without the title, then match every part to a pictured action, supply and model check. Keep reusable mechanisms accessible.

- Start from a question the child can answer by showing someone what changes. Favour a working toy, instrument or model worth keeping when it makes the principle easier to see. Give the child a meaningful choice and a way to reset it. Keep a bare mechanism when a body would hide a joint, affect the measurement or add disproportionate work. For a temporary observation, a sketch, pattern or result can be the exhibit.

- Review the [play and demonstration criteria](docs/authoring.md#design-for-an-audience) before building and again on the printed page. Check whether a child can repeat the test alone with the specified adult help, invite a friend to predict, demonstrate one change and explain the result from visible evidence. Preserve solo use and all five phases. A toy, a second child and an extra panel are optional.

- Match the opening render to the actual test site. Check the support surface, scale, contacts, clearance, visible action and contrast against the instructions. Keep the model, materials and drawings consistent. Show a floor run on a floor, tabletop work on a suitable table and water in the specified container. Never move a controlled water test to open water for scenery.

### Keep verification proportional to the change

Start at the smallest affected level. After a shared change, proof the matching pilots before expanding the batch. Keep the same source revision, language and edition throughout each comparison.

1. Proof each changed lab as a standalone Czech PDF in both editions first. Correct the source and verify the affected pages. Record the edition, proof path, checks and unresolved limits once. Reuse unchanged pilot and lab proofs.
2. When a chapter is ready, build that chapter and check its map, age counts, readings, navigation and integration with its labs. Check only affected pages visually. If a defect appears, isolate the smallest failing lab or section, correct and proof it, then repeat the containing check.
3. Build the whole book for final assembly or changes that affect the book itself. Check the book map, chapter boundaries, contents, page numbers and cross-links. Verify that lab bodies agree across standalone, chapter and book exports, allowing for contextual navigation.
4. Reuse an existing proof only when the lab, its drawings and renders, shared templates, labels and build inputs still match. Keep logs and previews local. Pass concise results and failing page references between workers. Avoid repeated whole-book builds, scans and model input for individual lab edits. Recheck a prior result when its source, shared dependencies or assembly context change.

### Learn from each correction

Treat a fault that a person points out as one example of a wider fault.

1. Name the principle it breaks. If the guides lack it, add it in general words to the guide that owns the subject, with the example as an illustration.
2. Examples are evidence of a systematic fault, never the full list. Go through every finished lab, not only the named ones, and through every item of that kind in it. Keep a local record with one row for each item and its verdict, so that you can prove the review is complete. Repair what you find and list what remains.
3. Add an automatic check when the fault can be measured. Otherwise add a question to the visual check.
4. Give the new rule to every worker still running or about to start, and add it to the brief they read. Recheck labs that were finished before the rule existed.

### Blind feasibility check

1. Give a fresh low-effort agent only anonymous, numbered pictures from the changed pages in reading order and the youngest age for the full activity. Use GPT-6 Luna for this diagnostic. Withhold titles, captions, paths, source files, previous reviews and expected outcomes. Keep measurements, part marks and safety symbols visible. Have the agent record the setup, action, change and observation before revealing the text.

2. Reveal the reader-facing page with supplies, instructions and adult help. Ask the agent to simulate building and testing it, flag the first point where it gets stuck and identify any unsafe action or missing part. Have the reviewer describe what they would show a friend, how they would reset it and which observation supports the explanation. Judge by the youngest intended reader. Ages 4–6 need the picture sequence to carry the action. Ages 7–9 follow pictures with short written cues. Ages 10+ can use written steps for routine actions. Show difficult joints, flips, moving parts and measurement points at every age.

3. Record the page, first guess and outcome locally. Distinguish a clear action, one short cue and a blocked or unsafe step. Check each apparent blocker against the actual printed page. Correct confirmed gaps at the source, then repeat the affected check with fresh eyes before assembling the chapter. Never award a verification stamp from a simulated walkthrough.

4. Test reconstruction separately. Start from the listed loose parts, with the hero, title and explanation hidden. Require the reviewer to locate each operation on the printed page and account for every joint, orientation, fastening, clearance and adult handoff. Have them point to the fixed and moving parts, distinguish front and rear, demonstrate both settings and explain the reset and measurement. Reopen the check whenever the build, parts or orientation change. An inferred missing operation, extra hint supplying essential information or unsafe action blocks acceptance even when they guessed the outcome. Recheck corrected pages with a fresh reader.

5. Keep separate outcomes for reconstruction, fair test, geometry, layout and navigation. Record the [handoff evidence](docs/authoring.md#reconstruction-record) for each changed lab. Treat unreviewed pages as pending. Neither page fit nor an attractive finished render establishes buildability.

6. Apply the [first build and visibility checks](docs/authoring.md#first-build-and-visibility) even to simple setups. Require separate results for a novice following the printed actions and for visibility from the illustrated and actual observation positions. Block either failure. Repeat the affected check after illustration-only changes too.

### Authoring assignments and constraints

- Use GPT-6.2 Sol at medium effort for ordinary lab work. For demanding mechanisms, evidence checks or unresolved issues, increase effort or use GPT-6.3 Astra. Reserve GPT-6.1 Terra for very simple, bounded tasks such as checking an existing page for clipping. Use only these models for authoring. Reserve the low-effort exception above for blind diagnostics. Give each worker a concise brief and preserve the same quality checks.
- Design for indoor or outdoor use. Name the test site, check local rules and weather, and specify when to stop. Require direct adult assistance for fire, strongly recommend adult help with water and require continuous close adult supervision at open water or pools. Repeat the relevant precautions in each standalone guide.
- Consider [alternative builds and printable parts](docs/authoring.md#optional-builds-and-printable-parts) when a familiar toy or reused part makes the experiment easier to try or share. Check the fit and keep the basic route available without decoration.
- Prefer reused supplies, including clean drink bottle parts, dry cardboard toilet roll cores and clean empty egg cartons for suitable craft structures, and packaging that arrives in a parcel, such as a sturdy cardboard box or a piece of polystyrene filling. Keep polystyrene pieces large and whole. Never use loose beads, crumbs or flakes, which small children can swallow or breathe in, and tell the child to stay with an adult when cutting it. Plan CZK 50–200 in materials per experiment and up to CZK 500 per reusable tool. Keep specialist equipment optional or borrowed with a low-cost, accessible alternative. Keep budget exceptions rare and spread across chapters. Ask the family about uncertain supplies or tools before requiring them.
- Keep each experiment in `content/labs/<slug>/`. Use the descriptive English directory name as the stable lab identifier in every language and chapter. Keep short codes and versions out of names, slugs and links. Follow the lab revision policy below.
- Choose at least two descriptive English words separated by hyphens for each lab identifier, such as `paper-windsock`. Use at least two words in every localized lab title and outline entry. Check for collisions in the outlines, existing directories and outstanding assignments before reserving a name.
- Refer to experiments by their localized titles in the book. Keep lab headings independent of chapter membership. Use readable names for files, illustrations and sample editions.
- Keep emoji and labels paired according to `content/guide/langs/cs.md` and its English translation. Include 🔮 Predict, 🛠️ Build, 🧪 Test, 💡 Understand and 🚀 Improve in every project.
- Use the shared [five-segment difficulty scale](content/guide/difficulty.svg) beside the label. Fill from the left in progressively darker shades of purple. Show four independent verification stamps without text below adult help. Place the single-line key only on chapter covers, including chapters inside the book. Use a filled stamp for each documented check and a grey outline while pending. In activity instructions reserve the green tick for the Check action. Keep the verification state independent of difficulty. Advance verification only when the relevant evidence is available.

### Lab files

Keep each experiment’s unique Python scripts in its own `scripts/` directory. Keep shared build, typesetting and rendering code in `tools/`.

- Put the layout choice and illustration references in `meta.yaml`. Select the local model with `model`. Use the optional `generator` key only for drawings calculated from measurements. Both names resolve within that lab’s `scripts/` directory, replacing hyphens with underscores and adding `.py`.
- Give each lab one short `layout.tex` to arrange reusable sections. Keep the body language-neutral and all translatable text in the language files under `langs/`. Use the existing `card` or `guide` layout where it fits. Keep the age challenges on the base page. Use the [picture guide](docs/authoring.md#picture-guide) for essential assembly or a spatial setup that is unclear at card size, including simple experiments. Reserve the optional extension for an additional activity or [validated conversion](docs/authoring.md#reusing-a-build). Check for reusable equipment and earlier builds before adding parts. Keep the standalone route complete. Add a shared layout only when the existing formats cannot express the content.
- For cards whose full activity includes ages 4–6, include `drawings/walkthrough.svg`. Add it for older readers when a transition is unclear. The shared card template picks it up by name. Check it alongside the written steps and the comparison at actual print size.
- Keep editable SVGs in `drawings/` and reserve `drawings/generated/` for local output. Use only numbers, unit symbols, part marks and visual symbols in lab SVGs.
- Keep unique trial notes, sources and committed changes in the lab README.

### Chapters and shared files

- Use `content/chapters/<slug>/chapter.yaml` for chapter order, artwork and ordered lab references. Keep chapter numbers for ordering.
- Select five to eight distinct labs for each cover using the ordered `cover` list in `content/project.yaml` or the chapter manifest. Default to the first six labs. In a draft with fewer than five labs, show each available lab once. Overlap picture borders only. Keep the captions legible and the link regions separate. Verify links in standalone chapters and in the book.
- Put a single linked map immediately after each cover. The book map links to chapter covers and repeats each chapter’s three age counts with the same faces and age colours. A chapter map links to every local lab, ordered by difficulty and duration. Fit the full set on one page. Show age faces and range, clock and duration, and the five-part purple scale on the right of each card. Keep faces and clocks equal in size across that map and centre the icons and their value together.
- Use transparent artwork on map cards. Keep water, shadow, night sky or another surface only when it explains the experiment or preserves essential contrast. For a decorative backdrop needed on the lab page or cover collage, mark each self-closing SVG rectangle or path with `data-map="hide"`. Check the thumbnail against the card colour and keep all meaningful parts visible.
- Begin each chapter’s reading section with a short `invitation` that connects familiar situations and sparks curiosity. Write 2–20 illustrated readings in the chapter’s language files. Pair short readings on A4 and enlarge an unpaired reading. Show a principle through a question, story, explanation and three everyday cases. Let ideas connect multiple activities or subjects. Link selected cases using a local lab slug as the key. Use `related_lab` for a useful connection elsewhere in the full book. Only the map needs to include every lab.
- Add a `check` only when drawing, predicting or explaining a new situation tests understanding. Give that topic a full page and use the spare space for an unruled response area. Give another reading a `sketch` only when the question is worth answering or the reading stands alone on a page with much space. It prints in an answer box filling the space left. The build drops it when the box would be too small and spreads the page instead. End each panel just below its text and never stretch an empty one. Keep chapter illustrations in `content/chapters/<slug>/drawings/` and follow the [chapter layout](docs/brand/README.md#chapter-introduction).
- Use `langs/` for translations in labs, chapters and shared content. Keep common labels in `content/langs/<language>.yaml` and symbols in `content/guide/`. Store each reusable symbol in its group as an individual SVG, such as `phases/predict.svg`. Link it directly in Markdown, use its emoji in translations and use `\labicon{phases/predict}` in TeX.
- Keep shared credit and content licensing in `content/project.yaml` and the MIT license at the repository root.
- Maintain shared templates in `templates/` and a single build entry point in `tools/build.py`.

## Models and visual checks

Use editable SVGs and geometry scripts as the primary artwork. Keep generated diagrams, scenes, renders, PDFs, Blender exports, photos and raster previews local, including intermediate bitmaps.

### Editable SVG sources

- Keep versioned SVGs multiline. Prefer one graphical element per line so a small edit produces a focused Git diff. Group related parts with `<g>` where useful.
- Preserve unrelated formatting and element order. When editing a dense drawing, split only the affected markup at element boundaries. Avoid bulk reformatting or changing path precision for readability.
- Keep static artwork usable in print and without JavaScript. For web animations, target meaningful groups with shared CSS and JavaScript. Keep generated frames out of Git.
- If minification is useful, apply it only to generated website copies. Preserve the source SVGs and any IDs, classes and data attributes needed by the renderer or animation.

### Shared symbols and labels

- Never draw a new hand, scissors, pencil or other shared object inside a lab. Copy it from `content/guide/` with a `data-symbol` group and run `.venv/bin/python tools/artwork.py sync <lab>`. When a needed pose or tool is missing, add one shared symbol, inspect it at icon size and reuse it.
- Before drawing or revising a hand, apply the [principles](docs/brand/README.md#place-each-hand-where-a-real-hand-would-be), then answer the [five questions](docs/brand/README.md#check-every-hand) for every hand in the lab. Name the job first, touch the thing where the force acts, hold the whole thing, follow its shape and keep the evidence in view.
- Place each hand where a real hand would act. Push a block from the side behind the movement with `hands/push`. Hold a wide thing from above with `hands/span`. Write and paint with `hands/write`. Hold a board or sheet by its edge with `hands/edge`. Keep `hands/pinch` for a thing that two fingertips really carry, such as a thread, pin or coin. Hold a glass or bottle with `hands/grab` behind it and `hands/grab-front` over it. Turn or mirror the hand so the arm enters from a free side. Follow [the placement table](docs/brand/README.md#place-each-hand-where-a-real-hand-would-be).
- Keep every shared symbol in the one drawing style of the hands. Follow [the shared drawing style](docs/brand/README.md#shared-drawing-style). `make test` checks the outline colours and widths.
- Trace every shared hand from the posed CC0 model named in [the visual guide](docs/brand/README.md#shared-hands-tools-and-numbers). Never redraw one by eye. Check it for slim, slightly jointed fingers, a bare forearm that runs smoothly into the wrist, soft shading and one even brown line. All four fingers leave the knuckles in the same direction and curl together. Trace only photos whose licence allows it, never a stock picture. The thumb is shorter than the fingers, grows from the index finger side and crosses in front of them in a grip. It grows smoothly out of the hand, so no line crosses its root. Creases belong on the inside of the fingers and the palm. A nail faces the reader only on the back of a finger. From the side it is a thin sliver on the back edge, on top when the palm faces down and underneath when it faces up.
- Give every number in a drawing a `data-role`: `measure` with its unit, `count` with ×, `reading` for a scale or `part`. Put a length inside a `data-role="dimension"` group with the line that marks its two ends. Remove any number that points at nothing.
- Draw each dash of a fold line as its own segment. The PDF converter prints `stroke-dasharray` as a solid line, which reads as a cut.
- Match every supply to its picture in `content/guide/supplies.yaml`.
- Run `.venv/bin/python tools/artwork.py check <lab>` before every proof. `make test` demands zero faults in every lab. Repair the lab, never the rule, unless the rule itself is wrong. When you add or change a rule, repair every lab it finds in the same change.

### Geometry and illustrations

- Build an internal 3D model for every experiment. Store its dimensions in centimetres in `dimensions.yaml` and its unique geometry and fit checks in a Python script in the lab’s `scripts/` directory. Share scene setup and rendering in `tools/studio.py`.
- Run `make model <name>` to measure the assembled geometry, including the variants children compare. Record the measurements in the lab README and mark `geometry` only after a pass. Recheck after changes to dimensions, the assembly or its model. Keep unchecked concepts out of published guides. Run `make render <name>` to inspect the finished object. Choose a background that contrasts with the object.
- Use schematic SVGs for building steps, measurements and cutting sheets. Prefer editable SVG for fixed illustrations. A static illustration needs no generator.
- Follow the [building step guide](docs/brand/README.md#building-steps). Pair cropped details with a marked whole assembly, show both sides of a flip and use a model-checked oblique view for depth. Check the sequence with the paragraphs covered.
- In the small whole-model view, keep one target in full colour inside a blue ring with a white rim. Fade the surrounding assembly and connect the ring to its detail with two thin blue lines. Apply the same rule to hand-drawn and generated SVGs. Verify the focus in colour and greyscale at A4 size.
- In enlarged or partial views, mark continuing material with a thin wavy break line. Preserve actual edges and corners. Keep break lines off cutting templates.
- Use Python for geometry that depends on measurements. When dimensions change, check calculated drawings, hand-edited SVGs, captions, translations and printed scale together.

> A static render cannot establish physical performance.

### A4 page checks

- Make the child the builder and experimenter. Put instructions in light panels. Place adult guidance in a pale box directly below difficulty in the right column. Mark adult-only operations in the relevant steps and return the next action to the child.
- Use the shared vertical stack for age, time and difficulty with verification separate. Use the shared two-row preparation table for materials on the left and reusable tools on the right. Keep the darker headers and lighter lists in the shared palette. Give each item an icon, the item name and any necessary dimensions. Put suitable alternatives in parentheses when available.
- Give every troubleshooting symptom its own schematic of the visible fault above the title and a remedy below. Verify each rendered box in both Czech editions. Hide the text and check that the fault is recognizable and matches the remedy. Confirm the step link. Recheck the affected boxes in the chapter and book at assembly. Allow different widths in a row and align the dividers and bottoms.
- Use the localized book name from `content/langs/<language>.yaml` throughout the PDF. Set the 8 pt footer with the book name on the left and `Borovec et al. / CC BY 4.0` on the right. Keep navigation between them. On lab pages link the chapter number and title on the left to the chapter map and the lab name on the right to its opening. Use the book name for a standalone lab.
- Use Noto Sans with a sans-serif fallback. Aim for bold 14 pt dimension labels and verify at least 13 pt at final print size.
- Check fitting, contrast and the 1:1 calibration square on the Czech illustrated and vector pages. Use `make lab <name> PAGES=2-3` to inspect selected pages. Keep the English translation complete and check matching keys, list lengths, measurements and safety guidance from source. Report the edition actually proofed.

## Lab changelogs and versions

Keep process decisions in this file as the workflow evolves. Keep a `## 📝 Changelog` section in each lab README for committed changes only. During drafting, leave it unchanged. Keep pending notes in `.private/` if needed.

Use the fixed `initial_lab_version` from `content/project.yaml` for every new lab. Keep one version across languages and editions. Print it in small type beside the linked lab title on every lab page, including templates.

When the user explicitly authorizes a commit, follow these steps.

1. Review the complete lab changes since the previous commit, including new files.
2. Consolidate all edits to each affected lab into one concise English entry describing the net changes. Omit intermediate revisions, reverted work and changes with no remaining effect.
3. For an existing lab, set `version: vX.y` in its `meta.yaml` once for the combined reader-facing changes. Increment X and reset y to zero for a new feature or extension. Increment y for fixes alone. Leave the version unchanged for drafts, rebuilds and shared presentation changes. Include the version in the entry and check the rebuilt header.
4. Keep earlier entries intact and list the newest first. Include the entry in the same commit as the lab changes.
5. If a commit is cancelled or fails, keep the proposed entry and version in private notes until retrying. Restore the previous published version and do not increment twice.

Use Git's committer timestamp as the sole time record. Use `git log --format='%cI %s' -- content/labs/<slug>/` with the actual directory name to look up committed versions. Do not timestamp drafts, invent release dates or add a separate commit to record a timestamp.

> This process never grants permission to commit.
