# 🏭 Produce many labs well

Use this guide when you revise or write more than a few labs, alone or with agents. [Write a lab](authoring.md) says what a good lab is. The [visual guide](brand/README.md) says how it looks. This page says how to reach that quality for many labs without paying twice for the same work.

## 🤖 Let the machine work first

A script costs seconds of computer time. An agent that does the same work costs thousands of tokens and sometimes makes a new mistake. Give people and agents only what needs judgement.

| Work                                                       | Who does it                                                 |
| ---------------------------------------------------------- | ----------------------------------------------------------- |
| Label font, dashed strokes, supply pictures                | `.venv/bin/python tools/repair.py <lab> …`                  |
| Faults in labels, hands, fonts, ages, trail, supplies      | `.venv/bin/python tools/artwork.py check <lab> …`           |
| Shared symbols after a symbol changed                      | `.venv/bin/python tools/artwork.py sync <lab> …`            |
| Geometry, clearances, page count, both languages           | `make model <lab>` and `make lab <lab>`                     |
| Small, packed sheets of pages or drawings to look at       | `.venv/bin/python tools/look.py <lab> pages` or `drawings`  |
| Step pictures composed from shared symbols                 | a short script with `tools/drawing.py`                      |
| One hand exchanged in a finished drawing                   | `.venv/bin/python tools/swap_hand.py <lab>/<drawing>`       |
| Pages that do not fit on the hosted build                  | `make ubuntu` or `make ubuntu LABS="<lab> …"`, needs Docker |
| Shared hands made again or a new pose                      | [tools/hands](../tools/hands/README.md)                     |
| Age a child can keep, clear steps, cause, play, true hands | A person or an agent with eyes on the page                  |
| A new claim about nature                                   | A person or an agent who fetches and reads the source       |

Follow these rules when you add automation.

- Repair by script before the first agent starts. Count the faults by kind. When one kind appears in more than ten labs and one rule decides it, write the rule once in `tools/repair.py` with a test.
- When a reviewer repairs the same measurable fault in two labs, add it to `tools/artwork.py check`. When it needs eyes, add one sentence to the brief and to the guide that owns the subject.
- A script that is not sure leaves the file alone and names the place. It never guesses.
- Look at a sample of about 15 repaired drawings before you trust a repair in every lab. Keep a copy of the files from before.
- Never change shared symbols, icon words or templates while a build or a wave reads them. A build that starts before the change and ends after it fails for no reason of its own.
- When a rule changes a list in many labs, build those labs again. One added pencil pushed four cards over a page.
- Prefer a check that compares two sources, such as a printed length with `dimensions.yaml`. It finds faults that a reader overlooks.

## 💰 Know where the tokens go

These numbers come from 80 labs in December 2026, with one agent per lab and one reviewer for five labs.

| Measured per lab worker        | Before (75 labs) | With start pack (5 labs) |
| ------------------------------ | ---------------- | ------------------------ |
| Tokens in the first call       | 73,000           | 75,000                   |
| Calls (median)                 | 25               | 25                       |
| Pictures looked at (median)    | 28               | 24                       |
| Text read (median)             | 240 kB           | 140 kB                   |
| Tokens read again (median)     | 5.3 million      | 4.4 million              |
| Repairs by the reviewer (mean) | 2.4              | 2.4                      |

Every call reads the whole conversation again. The first 75,000 tokens are rules and tool lists that no lab needs in full, and they make up about 40% of all reading. So the number of calls matters most, then the pictures, then the text.

- Send independent commands together. Plan the whole lab, then write all drawings in one script and all texts in one go.
- Look at packed sheets. One packed sheet costs less than its drawings one by one. Zoom in only on a contact or a label in doubt.
- Never skip the last look at each final page. A missed fault costs a second worker.
- Collect everything a worker needs before the launch in one file, the start pack. If two workers search for the same thing, it belongs in the pack or in the brief.
- Give a worker one brief that already holds the rules it needs. Do not send it to read four guides.
- Keep `AGENTS.md` short. Each agent carries it in every call. Put details in a guide and link them.
- Measure a sample before and after a change of the process. Keep the change only when the reviewers find no more faults than before.

## 🌊 Run a wave of labs

1. **Prepare.** List the labs and their faults. Run `tools/repair.py`. Add missing shared symbols and supply words first, because every worker would otherwise stop at the same gap.
2. **Pack.** For each lab collect its texts, model script, drawings, faults, shared texts, chapter readings, build result and next lab. Build the packs just before the launch, so they show the current files.
3. **Try five labs.** Compare tokens and reviewer repairs with the wave before. Repair the brief, then start the rest.
4. **Work.** One fresh agent owns one lab folder. It edits no shared file and reports what it needs in a fixed structure.
5. **Review.** A fresh agent takes five finished labs. It looks at the pictures before it reads the texts, repairs what it confirms and names patterns seen in two or more labs.
6. **Integrate.** One lead applies the reported shared texts by script, adds symbols, builds the chapters, runs the tests and records what stays open. Workers hand over changed outline and play texts as data, not as prose.
7. **Learn.** Put each confirmed pattern into the owning guide, the brief and, where it can be measured, a check. Recheck the labs that were finished before.

Keep the brief, the start packs, the queue and the helper scripts of a wave in `.private/`. They serve that wave only. Build the brief from the guides, so it can be written again at any time. When a rule in a guide changes, change the brief in the same step.

## 🚦 Hand a large change to CI

In December 2026 every check passed on a Mac, yet 59 of 2,292 typesettings failed on Ubuntu, most of them English illustrated pages. These rules come from that repair.

- Typeset all languages and editions on Ubuntu before the push with `make ubuntu`. It takes minutes, because it reuses finished renders and names the labs that have none. A failed CI run takes hours.
- When many labs run over by a hair, repair the shared fitting in `tools/typeset.py` with a test. Do not shorten labs one by one.
- Change `tools/studio.py` and the shared scene modules only for a good reason. They belong to the fingerprint of every render, so one edit makes CI draw all labs again.
- Read the log before you raise a limit. Separate slow work, a slow package mirror and a fault in the source, because each needs a different repair.
- Measure one slow step alone before and after you speed it up. State the real saving, also when it is small.
- Keep the results of finished work when a job fails, so the next run continues from them.

## 🎯 Keep the quality

- The youngest reader decides. Cover the text. If the pictures do not carry the step, the page is not finished.
- Work at the source of a fault. One wrong hand is a sign of a missing rule, so check every hand of that kind.
- State one honest weakness rather than a smooth report. A simulated walk through the steps is no trial with a child.
- Never trade a safety rule, a cause or a part for space or tokens.
- Add up the time from the steps. The printed minutes must cover the build, the longest runs and the waits.
- A challenge must not give away the result of the main test.

## 🧩 Describe a lab once

A step picture, the small overview and an animation show the same parts in the same places. In 206 of the first 217 finished labs they were drawn separately. A scene description states each fact once, and a program draws every view from it.

> [!NOTE]
> This is a trial. The SVG files in `drawings/` stay the source until the family adopts the description.

```yaml
lab: ruler-seesaw
parts:
  ruler: { shape: box, size: [31, $width, $thickness], color: wood, rests: pencil }
  single: { shape: box, size: [$block, $block, $block], color: blue, rests: ruler }
steps:
  - id: blocks
    add: { single: [3, 0] }
    measure: [[line, single]]
  - id: search
    move: { single: [6, 0] }
    act: { verb: shift, part: single }
panels: [blocks, search]
```

- **Parts** have a name, a simple shape and a size in centimetres. `$block` reads `dimensions.yaml`, so a length has one home.
- **Steps** change the state. A part that a step does not mention stays where it was, so nothing can vanish between two pictures.
- **Hands** are a verb on a part. The program picks the pose, the contact, the side of the arm and the arrow from the [table of holds](brand/README.md#place-each-hand-where-a-real-hand-would-be).
- **Lengths** are computed from the parts, so a printed number cannot disagree with the picture.
- **Animation** is the way from one state to the next. The same named parts move, and each still picture stays complete for print.
- Use it for rigid parts such as boxes, bars and sheets. Draw thread, water, bent paper and faces by hand.
- Words stay in `langs/`. A description holds no sentence, so every language shares it.

Try it with `.venv/bin/python tools/storyboard.py tools/storyboards/ruler-seesaw.yaml`. The pictures go to `.temp/storyboard/` and change no lab.
