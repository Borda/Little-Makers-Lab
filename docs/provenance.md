# 🧭 Sources, creative work and credits

The family selected topics, set the age bands, designed the shared teaching sequence and directed the visual style. AI tools assisted with drafting, translation, code and illustration work. A generated image is a view of a model. Only a documented trial can show how that model performs in use.

## 📝 Keep an evidence trail

- In the lab README, record the source and what it contributed. Distinguish a scientific principle, a safety reference and a design used as inspiration. If a design was developed independently, describe its constraints and the decisions made.
- Use your own explanation, measurements, examples, illustrations and cutting patterns. Keep sketches, alternatives, editorial choices, dimensions and source artwork available for review. Explain significant human revisions to generated drafts.
- For third-party text, translations, photos, icons, fonts or adapted templates, record the creator, source URL, applicable terms, permission to adapt and redistribute, modifications and required credit. Keep evidence of private permissions outside version control.
- Review the result alongside relevant references. Check the wording, selection and order of examples, distinctive shapes, compositions, labels and graphics. Record the comparison and resolve close matches before publication. A redraw or translation alone does not establish independent creation.
- Keep family-only references and private trial records out of the repository, public previews and downloads. Share findings without identifying children.

## 🔬 Anchor every scientific claim

Every scientific or factual claim a child reads needs a checked source. That covers the 💡 `reason`, a fact in `help`, a challenge that states a fact, and each reading `principle` and case. The sources keep an author or agent from writing a plausible cause from memory.

- **Where.** In a lab, list the claims in the README section `## 🔬 Checked science`, one bullet per claim with a footnote marker. In a chapter, list them in `content/chapters/<slug>/references.md`, under one heading per lesson slug and one bullet per principle and case key. Printed pages stay unchanged.
- **Footnote.** Each footnote names the source, its publisher, the URL, a quote of at most 25 words copied from the page and the ISO date fetched, in this order: `[^1]: Title, publisher. <https://example.org/page>. "Quote." Fetched 2026-12-15.`
- **PDF links.** Prefer a stable publisher page or DOI that provides the cited edition or its full text. Give the chapter, section or printed page so readers can find the passage. Open the document itself to verify the quotation. Keep the direct PDF link when no precise landing page exists.
- **Pages without text.** Link the document that holds the quotation, not its abstract page. When the document is a scan that a text search cannot read, add `scan, page N` to the footnote.
- **Ignored DOIs.** A DOI whose publisher page is flaky may skip the link check only after one verification: open the document and match its title, authors and the quotation. List that one DOI in `lychee.toml` as an exact pattern, with a comment naming the title, authors, ISBN or ISSN and the date verified. Never ignore all of `doi.org` or a DOI prefix.
- **Fetch, read, match.** Open the page in the same session, find the sentence that supports the claim and copy it exactly. Never cite from memory, from a search snippet or from a URL you did not open. A source for one claim does not cover a different claim.
- **Check access before submitting.** Use a direct public link to the publisher. Run the [source checks](../README.md#source-checks) on new citations and inspect the pull request result. For replacement sources, repeat the check on Linux with certificate verification enabled. Record local and hosted results separately. Only the GitHub Actions run confirms access from its runner. If a scheduled check fails, compare both passes and reopen the source before replacing it. Distinguish a missing document from a timeout or denied request. Verify the claim, quotation and page again after changing the source.
- **Use only links that the checker can open.** A page that opens in a browser can still refuse a script. Before citing it, run `curl -sIL -A curl/8.7.1 <url>` and expect status 200 without a redirect. Do not cite the hosts that refused the GitHub Actions runner. `REFUSING_HOSTS` in the [content tests](../tools/_tests/test_content.py) lists them. Use the old Exploratorium site at `annex.exploratorium.edu` in place of `www.exploratorium.edu`. Add a host to the list when the hosted check gets a refusal from it twice.
- **If it fails.** When the page cannot be opened or does not support the claim, write `unable to verify` in the bullet, add no URL and change the card to what a source does support, or list the claim for the family. A simplified model line (a flat wedge for a cold front, ideal numbers) says in the bullet where it stops being true.
- **Independent check.** A second agent reopens a sample of the footnotes and compares each quote with the page. A quote that is not on the page is an invented citation: replace the entry.

### Allowed sources

Use these kinds of source for science claims, in Czech or English:

- Textbooks and course material from universities and open projects (OpenStax, LibreTexts, `.edu` pages).
- National and international agencies and institutes (NASA, ESA, NOAA, National Weather Service, Met Office, ČHMÚ, USGS, NIST, WHO, NHS).
- Museums and science centres (Exploratorium, Science Museum, Natural History Museum, Technické muzeum).
- Standards and safety bodies (ISO, CPSC, national fire and rescue services).
- A named encyclopaedia such as Britannica, only when no better source exists.

Do not use blogs, video sites, forums, shops, generated summaries or an anonymous page. Wikipedia can lead to a source but is not one. Record a trade or craft source (for example a hose size) as a design choice, not as science.

## 📚 Publishing and reuse

[Project credits](../README.md#-credits-and-licenses) cover the project’s own material to the extent the contributors can license it. A reference link does not grant permission to reuse a source. Identify exceptions alongside the affected material. Where rights remain unclear, seek permission, replace the element or hold it for review.

For background, see the [Czech Copyright Act, especially sections 2 and 5](https://e-sbirka.gov.cz/sb/2000/121) and the [scope of CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en). Ask a qualified adviser to assess disputed or high-risk uses.
