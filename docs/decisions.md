# 🧭 Aims and settled decisions

Read this page before you continue the project. It holds the aims, the decisions of the family and the checks that are still open. The other guides say how to do the work. Together with them, a fresh clone holds everything needed to go on.

## 🎯 Six aims

Every choice in the book follows these aims. When two rules seem to disagree, take the one that serves them better.

1. **Play sparks curiosity.** A lab is a game the child wants to repeat. It ends with a new question.
2. **The real world answers “why”.** The child sees the cause at work and meets it again in an ordinary thing nearby. Words come after the observation.
3. **The child is the maker.** The child builds, decides and tests. The adult helps with a marked step.
4. **The picture is the instruction.** A child who cannot read can follow the pictures. Every hand, tool and number in them is true.
5. **The age is a promise.** Every age group on the cover can most likely do the whole activity, with an adult doing at most a tenth to a fifth of the work.
6. **One lab leads to the next.** Each lab has an easier start, harder challenges and one related lab to go on with. It also stands alone.

## 🤝 Settled decisions

Do not reopen these without a new request from the family.

### Labs and supplies

- The book may grow. There is no upper limit on labs in a chapter while each one stays distinct.
- Each chapter has a few simple labs for ages 4–6. Few older labs keep that promise after an honest age check.
- No lab asks for a wooden spoon, because many homes have none. Use a plastic or metal one.
- Basic knots belong to the outdoor chapter as labs of their own. They follow one trail, from coiling a rope to lashing a tripod.
- Ordinary household things come first. Specialist equipment stays optional or borrowed.
- A sturdier rebuild of an existing lab may take at most 15 minutes and two building steps more than the old one. When it needs more, simplify the build.
- In a battery test the child does the main action. The child may hold or join insulated leads when a bulb is in the circuit and the source is one 1.5 V cell in a fused holder. An adult wires the kit and puts the battery in and takes it out.

### Drawings

- The shapes of the shared hands are accepted, including the hand with scissors. Its thumb goes through the loop, and the blades have straight cutting edges. Add a pose when a hold is missing and keep the accepted ones.
- One hand does not fit every job. Choose the hold by the job, the shape of the thing and the side of the force.
- All tools, supplies and signs share the drawing style of the hands.
- Step pictures on a card are large. They take about 43% of the text width.
- In a chapter map the picture leads, the name column is narrow, and a long name gets smaller type.

### Readings and pages

- A question with an answer box is never mandatory. It appears for a good question or where much space is left. The build drops it when the box would be too small and spreads the page.
- No page prints a long, nearly empty box.

### Website and feedback

- The PDF is the main product. The website helps to find one experiment, step through it or download the book. The homepage puts the search first and the book beside it.
- The site asks families to share what they built, what went wrong and which step was unclear. Feedback goes to GitHub. A form for people without an account can be added through `form_url` in `docs/pages/<language>/index.md`.
- Photos and short silent videos show the build and hands only. Never publish faces, names, voices, places or contact details of a family.

### Sources and checks

- The full link check runs on every push to `main`. Replace an unreliable link. Do not move the check or waive a whole site.
- Link only what proves a fact, backs a hazard rule or credits a borrowed design.
- No lab may have a fault that the checks can find. Repair the lab and never keep a list of accepted faults.

## 🔭 Still open

A computer model proves geometry only. No lab records a trial with a child. The family has built three labs. A stamp in `meta.yaml` counts only for the build it was tried on, so a lab whose construction changed later loses it until somebody builds the new version.

Try these labs first, because their result depends on real materials or on a design that changed.

| Lab                                                                                                                                               | What to find out                                                                                     |
| ------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| [Rubber band car](../content/labs/rubber-band-car/)                                                                                               | Do the new wide rear wheels hold on the skewer? Flat wheels were fragile in a car three times larger |
| [Hitch on a stick](../content/labs/hitch-on-stick/)                                                                                               | Do settings B and C differ with a real cord?                                                         |
| [Vented funnel](../content/labs/vented-funnel/)                                                                                                   | Does the test work with a bottle neck of 3 cm?                                                       |
| [Current and compass](../content/labs/current-compass/)                                                                                           | Can the child join the clips alone while the adult wires the bulb and the battery?                   |
| [Rock and current](../content/labs/rock-current/)                                                                                                 | Can the child see the water turn back?                                                               |
| [Glued joints](../content/labs/glued-joints/), [box handle](../content/labs/box-handle/), [walk-through card](../content/labs/walk-through-card/) | Does the changed test show a clear difference?                                                       |

Two proposals wait for a decision.

- [Describe a lab once](production.md#-describe-a-lab-once) and let a program draw the steps, the overview and an animation. A working trial is in `tools/storyboard.py`.
- Offer a feedback form beside GitHub.

## 📦 What belongs in Git

Anyone with a fresh clone must be able to build the book, continue the work and understand the decisions. So a lasting rule, decision, source, check or shared tool goes into Git in the same change that needs it.

Keep these out of Git.

- Inspiration and reference files, which often belong to someone else. They stay in `.references/`.
- Private notes, transcripts of sessions and working documents, such as briefs, queues and helpers of one wave. They stay in `.private/`.
- Scratch files and output. They stay in `.temp/`, `.reports/` and `build/`.

A versioned guide never sends the reader to a private file. When a wave ends, move each rule that will be needed again from its brief to the guide that owns the subject.
