![Little Makers Lab — Small hands. Big discoveries. Borovec et al.](docs/brand/banner.svg)

# 🧪 Little Makers Lab

A family workshop book for children who want to build and test their own ideas. Adults lend a hand with specific tasks. Predict what will happen, build something from everyday materials, then measure the result indoors or outside. Read the [field, water and fire guidance](content/guide/langs/en.md) before choosing a site. The [Czech outline](content/langs/outline.cs.md) and its [English translation](OUTLINE.md) contain 435 ideas across 20 chapters. Run `make list` to see the available guides. The expanded selection has 402 projects, with 20 in each of the first 19 chapters and 22 in Outdoor survival skills. The other 33 ideas remain available for future editions. The 402 activities include 222 cards with a large illustrated assembly page, 172 compact cards, one bridge card with an extra challenge and seven longer construction guides. The chapters also include 108 illustrated readings.

> [!NOTE]
> The guides are awaiting family trials. Every picture on a book or chapter cover opens a guide in that edition.

## 📖 Reading the guides

### Choose an activity

Look for your age on the cover. For ages 4–6, follow the pictures together and read the safety notes aloud. For ages 7–9, pair each picture with its short instruction. Older readers can follow written steps and use the drawings to check tricky connections and measurements. Follow the underlined picture guide for a larger view of each step. Try [converting the rubber band car](content/labs/rocking-axle/README.md) or [reusing the brake ramp](content/labs/surface-race). Browse the [lab folders](content/labs/) for individual trial notes. Each lab opens with three stacked boxes on the right showing age, time and difficulty. Match the four stamps below the adult panel to the key on the chapter cover. One to five purple segments show how demanding the build is. A filled stamp shows a completed check. A grey outline means the check is pending. The four stamps cover fit, simulation, a physical build and a child completing the activity.

| Lab                                                       | Age (years) | Estimated time (min) | Difficulty | Verification status |
| --------------------------------------------------------- | ----------- | -------------------- | ---------- | ------------------- |
| [Rubber band car](content/labs/rubber-band-car/README.md) | 7–12        | 60–90                | 5/5 Master | 🔵 Geometry checked |
| [One-sheet bridge](content/labs/paper-bridge/README.md)   | 4–12        | 20                   | 1/5 Easy   | 🔵 Geometry checked |

![Difficulty from light to dark purple](content/guide/difficulty.svg)

### Follow the five phases

![Predict](content/guide/phases/predict.svg) ![Build](content/guide/phases/build.svg) ![Test](content/guide/phases/test.svg) ![Understand](content/guide/phases/understand.svg) ![Improve](content/guide/phases/improve.svg)

🔮 Predict → 🛠️ Build → 🧪 Test → 💡 Understand → 🚀 Improve. The [Czech key](content/guide/langs/cs.md) and [English key](content/guide/langs/en.md) explain all ten action symbols, the five verification states and five difficulty levels.

![Challenge](content/guide/sections/challenge.svg) ![Kit](content/guide/sections/kit.svg) ![Observe](content/guide/sections/observe.svg) ![Record](content/guide/sections/record.svg) ![Age groups](content/guide/sections/age-groups.svg) ![Clock](content/guide/sections/clock.svg)

The peach panel below difficulty shows where an adult helps. Pack the materials on the left for each child. Share the tools on the right. Alternatives appear in parentheses. The mint panel highlights what to look for.

### Pick a challenge

The same three faces mark the cover and the columns in **Improve**. Follow 👶 **4–6** to observe, 🧒 **7–9** to measure and compare, or 🤓 **10–12** to change one thing and test a prediction. A younger child can try a short challenge even when the main build is for older children.

### Navigate and print

- **Book.** Select a project on the cover to open its guide. On page two, choose a chapter by picture or by the number of activities in each age group. Each card links to its chapter cover. The linked contents at the end list chapters and experiments. Use the PDF bookmarks to jump to a section within a guide.
- **Chapter.** Each chapter opens with a question and counts by age. Select any picture or its caption to open that experiment. The next page is a clickable map of every activity in that chapter, ordered by difficulty and then time. One guide may suit several age groups. The illustrated pages pair short readings about everyday situations. Select a case marked with an arrow to open the experiment. A standalone chapter PDF ends with its own linked contents.
- **Page numbers.** The footer shows the physical page number in the current book or chapter PDF. Use this number when printing a range. The arrows turn the page, and the links on the left take you to the contents or back to the cover.
- **Extra challenge.** Look for a link at the bottom of the [bridge card](content/labs/paper-bridge/README.md). Its second page shows how to add a central support and measure what changes.
- **Construction guide.** The header shows the lab name and version. Select the underlined **Template** in the materials or instructions, or use the footer to open the cutting sheet. Select **Back to guide** to return. The step links beneath the troubleshooting pictures take you back to the relevant instructions. Print the sheet on A4 at 100% and check that the square measures 5 × 5 cm before cutting.
- **Optional cutouts.** Open **Auto** in the footer of the [rubber band car](content/labs/rubber-band-car/) or **Vystřihovánka** on the [paper helicopter](content/labs/paper-helicopter/). The car template PDF has the chassis and wheels on the first sheet and the three-piece racing body on the second. Print single-sided. The helicopter works with a plain paper strip or the printed rescue design.

### A demonstration to share

A strip of card and two matching sides turn the [rubber band car](content/labs/rubber-band-car/) into a racing coupé. The [tipper](content/labs/tipping-truck/) uses a hinge to unload, and the [train](content/labs/bending-train/) can try different couplings on the same bend. Follow the [craft guide](docs/authoring.md#craftsmanship-children-can-reproduce) when adapting a model.

What would you show a friend? Let them predict where the snow will go or which way the little boat will turn. Try it, reset the model and change one setting. Point to the track or the water to explain what happened. When working alone, compare the result with your first guess. Keep a favourite model on a shelf, or show a drawing of something that lasted only a moment.

### Family trials

Use the latest PDF and follow the trial notes for the [car](content/labs/rubber-band-car/README.md#-first-family-trial) or [bridge](content/labs/paper-bridge/README.md#-family-trial). Record the trial date, guide revision, elapsed time and any step that needed more explanation. Compare predictions with measurements and change one thing at a time. Advance verification only when the evidence supports it. Estimate difficulty separately.

## 🖨️ Build a PDF

### Setup

Run the following commands at the repository root with GNU Make already installed. Preview the changes first. The [installer](tools/install.sh) uses the host package manager for system software and keeps the project's Python packages inside `.venv/`.

```bash
DRY_RUN=1 make install
make install
make list
make test
make cs
```

- **macOS** requires [Homebrew](https://brew.sh/). The installer checks for uv, [BasicTeX](https://formulae.brew.sh/cask/basictex) or another XeLaTeX installation, Inkscape, Blender and Noto Sans. It uses uv to prepare Python 3.13 for a new environment.
- **Linux** requires APT, Python 3.10+ in the distribution and sudo access for non-root users. The installer updates the package index, installs Python and venv, XeTeX, Latin Modern, Noto Sans, Inkscape and Blender, then uses uv if available or the virtual environment’s pip.
- **Windows** skips installation. Other systems without a supported package manager receive a diagnostic.

An existing compatible environment is reused. An incomplete or incompatible one stops setup before any package installation. Run the installer as your usual user. The system package manager may request administrator approval.

### Tools and dependencies

| Tool                                                                       | Purpose                                                                                                                                            |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| GNU Make and Python                                                        | Run the [Makefile](Makefile). To use another prepared environment, pass `PYTHON=/path/to/python`.                                                  |
| [uv](https://docs.astral.sh/uv/)                                           | Create the environment and install [PyYAML, PyMuPDF and pytest](pyproject.toml) for YAML, SVG, PDF assembly and inspection.                        |
| BasicTeX or MacTeX                                                         | Provide `xelatex`, fontspec, geometry, graphicx, array, colortbl, xcolor and Latin Modern Sans. On macOS, ensure `/Library/TeX/texbin` is on PATH. |
| [Noto Sans](https://formulae.brew.sh/cask/font-noto-sans) Regular and Bold | Match the pilot typography and drawing labels. The lab templates fall back to Latin Modern Sans.                                                   |
| [Inkscape](https://formulae.brew.sh/cask/inkscape)                         | Optional visual editor for the original SVGs. PyMuPDF handles SVG conversion during the build.                                                     |
| [Blender](https://formulae.brew.sh/cask/blender) with Cycles               | Generate dimensioned scenes, realistic previews and illustrated editions. Vector editions build independently.                                     |
| Preview or another PDF viewer                                              | Read the guides and check print scaling.                                                                                                           |

Blender with Cycles is required for the default edition. The vector edition needs the Python dependencies, XeLaTeX and a supported font.

On macOS, Blender automatically uses Metal when Cycles can see a compatible GPU. Otherwise it renders on the CPU. The choice applies only to the local Blender process. Run `BLENDER_DEVICE=METAL make render paper-bridge` to require Metal or `BLENDER_DEVICE=CPU make render paper-bridge` to use the CPU. Look for `Cycles Metal` or `Cycles CPU` in the render log. The first GPU render may take longer while shaders compile. Changing the device alone leaves cached illustrations intact.

### Build commands

After [setup](#setup), run one selection at a time from the repository root. The default edition shows a realistic render of the finished object on each lab opening and groups projects on chapter covers. Czech is the default language. Add `LANG_CODE=en` to a lab or chapter command for English.

| Command                                               | Result                                                                               |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `make` or `make cs`                                   | Czech book at `build/cs/book.pdf`, plus its chapters and labs                        |
| `make en`                                             | English book at `build/en/book.pdf`, plus its chapters and labs                      |
| `make list`                                           | Available chapter names, their ordered references and all standalone labs            |
| `make chapter vehicles`                               | `build/chapters/cs/chapter-vehicles.pdf` and its lab files                           |
| `make chapter structures LANG_CODE=en`                | `build/chapters/en/chapter-structures.pdf` and its lab files                         |
| `make lab rubber-band-car`                            | `build/labs/cs/rubber-band-car.pdf` and `build/labs/cs/rubber-band-car-template.pdf` |
| `make lab paper-bridge`                               | `build/labs/cs/paper-bridge.pdf`                                                     |
| `make lab rubber-band-car PAGES=2-3`                  | A separate extract in `build/labs/cs/parts/rubber-band-car-2-3.pdf`                  |
| `make model paper-bridge`                             | Checked Blender scene in `build/models/paper-bridge/model.blend`                     |
| `make render rubber-band-car`                         | Fresh scene, `preview.png` and `lab.png` in `build/models/rubber-band-car/`          |
| `make illustrated` or `make illustrated LANG_CODE=en` | Book only, with the same illustrations in `build/illustrated/<language>/book.pdf`    |
| `make cs VECTOR=1`                                    | Vector book at `build/vector/cs/book.pdf`, plus vector chapters and labs             |

The book cover and linked chapter map are pages 1 and 2 of `book.pdf`. The full build also writes each chapter with its own cover, map, page numbers and linked contents. Chapter PDFs go to `build/chapters/<language>/`. Lab PDFs and full-size templates go to `build/labs/<language>/`, with page extracts in its `parts/` subdirectory. Vector builds insert `vector/` before the language, for example `build/chapters/vector/cs/chapter-vehicles.pdf` and `build/labs/vector/cs/rocking-axle.pdf`. Existing extracts stay in place.

Use `PAGES=3` for one lab page or a contiguous range for a section. The original guide stays in place. Missing or outdated lab and chapter images are rendered locally. Run `make render <name>` to refresh a particular image manually. When several authors render in parallel, set a per-process limit such as `make render paper-bridge BLENDER_THREADS=2` to share CPU time. The default uses Blender’s usual processor count.

> [!TIP]
> For a quick lab proof without Blender, run `make lab paper-bridge VECTOR=1`. The same option works for a chapter or the whole book and keeps the illustrated PDFs intact.

### PDF checks

The [builder](tools/build.py) compiles in temporary copies, checks A4 dimensions and restricts bitmaps to the book, chapter and lab openings in illustrated editions. Step diagrams and cutting sheets stay vector-only. The builder replaces the selected PDFs only after the checks pass.

Before publishing a new or changed design, run `make model <slug>`, review the assembled dimensions and record the results in the lab README. Include `geometry` in the verification record once the checks pass. Vector builds use the recorded result without launching Blender.

After editing a lab, proof its Czech A4 PDF in both editions. Check for clipped artwork, missing symbols and text overflow. Build the chapter when it is ready and the book at final assembly or when a book-wide change needs checking. Follow the [proof sequence](docs/authoring.md#-proof-and-hand-off) to isolate problems and verify corrections. Keep the English source in sync and use `make en` when you need the English edition.

### Source checks

Run `make test` for the [pytest suite](tools/_tests/). The [project configuration](pyproject.toml) defines the Python requirements, test extra and tool settings. For a focused check, run `.venv/bin/python -m pytest -p no:xdist tools/_tests/test_cards.py`.

Run `make lint` to check tracked files and new, non-ignored sources. Run `pre-commit install` once per checkout to enable the same rules on staged changes. The first run may download hook environments. Formatters can update files in place. Inspect the changes and rerun the checks.

For [parallel authoring](docs/authoring.md#parallel-authoring), assign distinct lab directories. Reserve repository-wide lint and combined builds for the person integrating the finished labs.

The [pinned hooks](.pre-commit-config.yaml) check YAML, XML including SVG, JSON, TOML, spelling, file hygiene, Python and Markdown. English spelling checks skip Czech content. The installer includes pre-commit. Two hooks use Python 3.11. Homebrew setup includes this interpreter. On Linux, ensure `python3.11` is on PATH for linting.

## 🗂️ Where to edit

Keep project documentation, code, directory names and file names in English. Write learning content in Czech first. The English directory name identifies the lab in every language. Use at least two words for each lab name, both in the directory (e.g. `paper-windsock`) and in each translated title (e.g. *Větrný rukáv* and *Paper windsock*).

![Czech source and translations feed reusable labs and ordered chapters. Make builds a lab, a chapter or the full book as illustrated or vector A4 PDFs.](docs/workflow.svg)

### Shared files

| Change                                 | Edit                                                                                                                                                                                                                                                                                                           |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Age groups, credit and content license | [Project settings](content/project.yaml)                                                                                                                                                                                                                                                                       |
| Chapter and layout labels              | [Czech](content/langs/cs.yaml) and [English](content/langs/en.yaml)                                                                                                                                                                                                                                            |
| Printed symbols                        | [Phases](content/guide/phases/), [actions](content/guide/actions/), [markers](content/guide/markers/), [verification](content/guide/verification/), [age groups](content/guide/ages/), [sections](content/guide/sections/), [supplies](content/guide/supplies/) and [difficulty](content/guide/difficulty.svg) |
| Shared PDF palette and type sizes      | [Print style](templates/style.yaml)                                                                                                                                                                                                                                                                            |
| Typography and page layout             | [Common styles](templates/common.tex), [comparison card](templates/card.tex), [picture guide](templates/construction.tex) and [construction guide](templates/guide.tex)                                                                                                                                        |
| PDF generation                         | [Typesetting](tools/typeset.py), [book assembly](tools/build.py) and [covers and navigation](tools/publication.py)                                                                                                                                                                                             |

### Chapters and labs

Browse the [chapters](content/chapters/) by subject. Each introduction pairs illustrated questions with small examples from everyday life. The two examples below show how chapter and lab files fit together. Run `make list` for current chapter membership.

| Chapter                                                                  | Czech introduction                                           | Lab                                                       | Czech instructions                                               |
| ------------------------------------------------------------------------ | ------------------------------------------------------------ | --------------------------------------------------------- | ---------------------------------------------------------------- |
| [02 · 🚗 Vehicles and transport](content/chapters/vehicles/chapter.yaml) | [Vozidla a doprava](content/chapters/vehicles/langs/cs.yaml) | [Rubber band car](content/labs/rubber-band-car/meta.yaml) | [Autíčko na gumičku](content/labs/rubber-band-car/langs/cs.yaml) |
| [05 · 🏗️ Structures](content/chapters/structures/chapter.yaml)           | [Stavby](content/chapters/structures/langs/cs.yaml)          | [Paper bridge](content/labs/paper-bridge/meta.yaml)       | [Most z jednoho listu](content/labs/paper-bridge/langs/cs.yaml)  |

### Inside a lab

```text
content/labs/paper-bridge/
  README.md           Trial notes, sources and committed changes
  meta.yaml           Format, illustration and activity settings
  layout.tex          Ordered sections using shared TeX commands
  langs/              cs.yaml first, then en.yaml
  drawings/           Editable, language-neutral SVGs
  scripts/            Blender model and optional SVG generator
  dimensions.yaml     Physical measurements in centimetres
```

### Add content

Follow [Write a lab](docs/authoring.md) for the source files, page formats, Czech and English text, model checks and a brief for a delegated lab. Start with the [bridge card](content/labs/paper-bridge/layout.tex) for a short comparison or the [car guide](content/labs/rubber-band-car/layout.tex) for a multi-page build with a cutting sheet.

The [visual guide](docs/brand/README.md) shows how to use the shared [print style](templates/style.yaml) and [panels](templates/common.tex). Change those shared files once and rebuild the affected editions. Each lab’s `layout.tex` only selects and orders sections.

### Assemble a chapter

Add each lab slug to the ordered `labs` list in `content/chapters/<chapter>/chapter.yaml`. Give each chapter a unique positive `number` and a nonempty list of distinct labs. The builder renders each lab once per book and inserts it into every chapter that references it. Unlisted labs remain available through `make lab`.

- **Covers.** The builder counts each distinct lab once per overlapping age group using `age` in the lab metadata and `age_groups` in [project settings](content/project.yaml). Each chapter counts only its own guides. A guide shared across chapters counts once per matching group in the book. Each group shows one total.
- **Artwork.** Choose five to eight lab names for the `cover` list in [project settings](content/project.yaml) or a chapter manifest. The default shows the first six distinct labs, or all available labs in a shorter draft. Each picture and title opens its own guide. Both editions use the same selection.
- **Introduction.** Start with a short `invitation` connecting everyday observations across subjects. Give each principle its own illustration. Two readings share a page unless an optional `check` needs space for a prediction or sketch. Link selected examples with a local lab slug as the case key, following the [chapter guide](docs/brand/README.md#chapter-introduction). A chapter map lists all activities. Set `related_lab` in `chapter.yaml` to connect another subject in the full book.

### Translate an edition

Shared labels live in `content/langs/`. Chapters and labs each keep their own `langs/` alongside the manifest. The symbol keys live in `content/guide/langs/`.

For another language, copy the Czech YAML files for shared labels, chapters and labs to the new language code. After translating the values, build a German edition with `make book LANG_CODE=de` or a single card with `make lab paper-bridge LANG_CODE=de`. Missing translations stop the build.

## 🎨 Vector artwork and local files

See the [visual guide](docs/brand/README.md) for the name, banner, colours, illustration styles and print sizes.

### Vector drawings and 3D models

Store each lab’s source SVGs in `drawings/` and reserve `drawings/generated/` for local output. Use native SVG by default so anyone can edit a drawing directly in a vector editor.

Put the Blender model and any generator for drawings calculated from measurements in the lab’s own `scripts/` directory. In `meta.yaml`, select these scripts with `model` and the optional `generator` key. The builder replaces hyphens in each name with underscores and adds `.py`.

- **Authored SVGs.** Edit the [car cover](content/labs/rubber-band-car/drawings/cover.svg) and [bridge drawing](content/labs/paper-bridge/drawings/cover.svg) directly. Keep embedded bitmaps out of SVGs. Preserve emoji in translated text so the typesetter can insert the shared vector symbols.
- **Generated SVGs.** In the car lab, `generator: car-parts` selects the [drawing generator](content/labs/rubber-band-car/scripts/car_parts.py). It calculates assembly views and cutting diagrams from the dimensions during each build. Edit the dimensions or the generator to change those images.
- **3D models.** The original examples use `model: paper-bridge` for the [bridge geometry](content/labs/paper-bridge/scripts/paper_bridge.py) and `model: rubber-band-car` for the [car geometry](content/labs/rubber-band-car/scripts/rubber_band_car.py). The [shared Blender studio](tools/studio.py) supplies centimetre units, materials, lights and rendering. In `views`, set the position, target, image size and either a perspective lens or an orthographic scale for each camera. Assembly steps and cutting sheets always use vectors.

### Local files and samples

Keep `build/`, lab `out/`, `drawings/generated/`, Blender scenes, TeX intermediates, PDFs, photos and raster previews local. Preserve original pilot editions in each lab’s `samples/` for comparison. A clean checkout can build without these files.

Use `.private/` for drafts and coordination, `.references/` for uploads and downloads, `.temp/` for scratch work and `.reports/` for verification reports. Maintain local-only patterns in [.gitignore](.gitignore).

### Lab history

Each lab page shows a small version next to the title. New labs inherit `v1.0` from [project metadata](content/project.yaml). A correction gives `v1.1` and a new activity or extension gives `v2.0`. Set the new value in the lab’s `meta.yaml` with a line such as `version: v1.10`. All translations and editions share it.

Each lab README has a changelog for committed revisions. Follow the [project guidelines](AGENTS.md) to consolidate edits at commit time. Git records the timestamp. For example, run `git log --format='%cI %s' -- content/labs/paper-bridge/` to see the bridge history.

## 📜 Credits and licenses

Original texts, illustrations, models and PDFs © **Borovec et al.** are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit the authors, link the license and the source when available, and describe any changes. For example, an adapted card could carry this credit.

> One-sheet bridge — Borovec et al. · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Dimensions adapted and text translated into German.

Scripts and typesetting templates use the [MIT license](LICENSE-MIT.txt). External software and fonts retain their own licenses. Each lab’s notes identify its inspiration.
