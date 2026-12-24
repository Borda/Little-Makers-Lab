# 🤝 Contribute to Little Makers Lab

One sentence about a real attempt can improve the next printout. Adults can write in Czech or English. No local setup is needed to leave feedback. Please follow the [code of conduct](CODE_OF_CONDUCT.md).

## 💬 Share a result or an idea

1. [Search existing reports](https://github.com/Borda/Little-Makers-Lab/issues) for the activity name. Add your observation there if the same question has come up.
2. Otherwise [report a trial](https://github.com/Borda/Little-Makers-Lab/issues/new?template=trial.md), [point out a confusing step](https://github.com/Borda/Little-Makers-Lab/issues/new?template=unclear.md) or [suggest an experiment](https://github.com/Borda/Little-Makers-Lab/issues/new?template=idea.md). GitHub requires an account to post.
3. Include the activity link or title, language and printed version if available. Tell us where you paused or what changed between attempts. For a print problem, include the page number, edition and print scale.

> **Only adults should post.** GitHub displays your account and message publicly. Keep reports about the experiment. Photos and short silent videos of the build are welcome, and hands may show. Omit children's faces, names, voices, school, location, contact details and other identifying information. Keep personal notes and completed worksheets private.

For example, “On the one-sheet bridge, we folded the short sides first. An arrow on each long edge would have helped.” If a step seems unsafe, stop and describe the concern without repeating it.

Ask open questions in [Discussions](https://github.com/Borda/Little-Makers-Lab/discussions) or use **Show and tell** to exchange results. For help with printing or setup, see [support](SUPPORT.md). You can also browse the [English](https://borda.github.io/Little-Makers-Lab/en/community/) or [Czech](https://borda.github.io/Little-Makers-Lab/cs/community/) community page.

## 🛠️ Improve the website, book or tools

- [Report a bug](https://github.com/Borda/Little-Makers-Lab/issues/new?template=bug.md) with the page or command, what you expected and what happened. Keep software vulnerabilities private and follow the [security policy](SECURITY.md).
- [Request a feature](https://github.com/Borda/Little-Makers-Lab/issues/new?template=feature.md) with an example of a task that would become easier. For example, would a filter for activities without a printer help you choose a guide?

## ✍️ Improve the source

- **Translation.** Start with the Czech text in `langs/cs.yaml` and update `langs/en.yaml`. Keep the same keys, quantities, units, adult help and safety guidance. Point to the original wording if you only have a suggested edit.
- **New activity.** Check [the outline](../OUTLINE.md) and nearby chapters for overlap. More labs are welcome. A close relative is welcome when it takes an opposite or creative approach, or needs very different materials or tools, so a child without one set of supplies can still try the idea. Describe the question, what changes and what stays fixed. Follow [Write a lab](../docs/authoring.md) before drafting the full guide and [the writing guide](../docs/writing.md) for how to talk to the child and explain why.
- **Code or documentation.** Describe the problem, keep the change focused and include a regression check for changed behaviour. Follow the [setup instructions](../README.md#setup) and [project conventions](../AGENTS.md).
- **Pull request.** Link the report, explain the change and list what you checked. Run `make test` and `make lint`. For changed guides, include the [proof results](../docs/authoring.md#-proof-and-hand-off) for both Czech editions. Keep generated files and personal trial records out of the change.

## 🙌 Credit and follow-up

Maintainers should acknowledge reports, link the relevant fix back to the discussion or issue and explain how to try the revision. Ask before crediting an adult by their public handle in a lab's notes. Keep the family credit **Borovec et al.** and acknowledge source authors under the [project licenses](../README.md#-credits-and-licenses). Share only work you can license on those terms.

A useful report can lead to clearer instructions. Record evidence for each verification stamp separately according to the [authoring guide](../docs/authoring.md). A suggestion or an unverified comment alone earns no stamp.
