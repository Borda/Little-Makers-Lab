"""Generate discoverable bilingual chapter, lab and catalogue pages from the book catalogue.

Purpose: Let readers find one project, print it, share a link and reach the matching translation.
Scope: Register in-memory Markdown routes for MkDocs and attach translated labels, structured data,
    topic selections, canonical URLs and social artwork. The book remains the source of each guide.
Usage: Run make docs or make docs-serve from the root with the usual PDF downloads available.
Outputs: Add virtual pages to the sitemap, with per-page context for the shared HTML theme.
Failure: Missing translations, invalid selections and unknown slugs stop the site build.
Used by: MkDocs after the PDF catalogue in website.py has prepared the guide artwork.
"""

import os
from pathlib import Path
from urllib.parse import urlencode

from mkdocs.structure.files import File  # type: ignore[import-not-found,import-untyped]
from social_cards import write_card

from build import ROOT, catalogue, lab_version, ordered_chapters, read

REPO = "https://github.com/Borda/Little-Makers-Lab"
AUDIENCES = ("parents", "teachers", "clubs", "homeschooling")
TIME_FILTERS = {"short-experiments": 20, "one-lesson": 45}
COLLECTIONS = ("everyday-materials", "outdoors", "recycled-materials")
SHORTCUTS = (*AUDIENCES, *TIME_FILTERS, *COLLECTIONS)


def on_files(files, *, config):
    """Add translated pages before MkDocs builds navigation and the sitemap."""
    _, chapters = catalogue()
    ordered = ordered_chapters(chapters)
    guides = dict.fromkeys(ref for _, chapter in ordered for ref in chapter["labs"])
    paths = ["labs", *(f"labs/{ref}" for ref in guides), *(f"chapters/{slug}" for slug in chapters)]
    for language, prefix in (("cs", ""), ("en", "en/")):
        topics = read(ROOT / "docs/langs" / f"{language}.yaml")
        for path in [*paths, *topics]:
            if path in SHORTCUTS:
                continue
            files.append(File.generated(config, f"{prefix}{path}/index.md", content=""))
    return files


def on_env(env, *, config, files):
    """Prepare bilingual selections and their social cards once per build."""
    editions = env.globals["editions"]
    config.extra["catalogue"] = editions
    config.extra["publication"] = env.globals["project"]
    site = Path(config.site_dir)
    for lang, edition in editions.items():
        prefix = "" if lang == "cs" else "en/"
        ui = files.get_file_from_path(prefix + "index.md").page.meta
        topics = read(ROOT / "docs/langs" / f"{lang}.yaml")
        cards = edition["cards"]
        labs = {lab["slug"]: lab for card in cards for lab in card["labs"]}
        for lab in labs.values():
            lab["collections"] = []
            lab["chapter_slug"] = lab["chapter_url"].strip("/").split("/")[-1]
            lab["version"] = lab_version(lab["meta"], config.extra["publication"]["initial_lab_version"])
        edition.update(ui=ui, topics=topics, by_slug={card["slug"]: card for card in cards}, labs=labs)
        for slug, topic in topics.items():
            if slug in SHORTCUTS:
                # Preserve published bookmarks without indexing duplicate catalogues.
                target = "labs/"
                if slug in TIME_FILTERS:
                    target += f"?minutes={TIME_FILTERS[slug]}"
                elif slug in COLLECTIONS:
                    target += f"?collection={slug}"
                    for ref in topic["picks"]:
                        labs[ref]["collections"].append(slug)
                topic["url"] = prefix + target
                folder = site / prefix / slug
                folder.mkdir(parents=True, exist_ok=True)
                (folder / "index.html").write_text(
                    f'<!doctype html><html lang="{lang}"><meta charset="utf-8">'
                    f'<meta http-equiv="refresh" content="0;url=../{target}">'
                    '<link rel="canonical" href="../labs/">'
                    f'<title>{ui["find"]}</title><a href="../{target}">{ui["find"]}</a></html>',
                    encoding="utf-8",
                )
                continue
            selection = []
            if slug == "community":
                selection = [lab for lab in labs.values() if "children" not in lab["meta"]["verification"]]
            topic.update(url=f"{prefix}{slug}/", labs=selection)
        for slug, title in [
            ("home", ui["headline"]),
            ("labs", ui["finder"]),
            *((key, t["title"]) for key, t in topics.items() if key not in SHORTCUTS),
        ]:
            choices = topics.get(slug, {}).get("labs") or [labs["rubber-band-car"]]
            write_card(
                site / f"images/share-{lang}-page-{slug}.jpg",
                site / choices[0]["image"],
                title,
                ui["ages"],
                edition["labels"]["book_name"],
            )
    if editions["cs"]["topics"].keys() != editions["en"]["topics"].keys():
        raise ValueError("Missing audience translation")
    return env


def feedback_links(lab: dict, ui: dict, canonical: str) -> list[tuple[str, str]]:
    """Prepare public issue drafts without submitting feedback or identifying a visitor."""
    links = []
    for label in ui["responses"]:
        fields = {
            "title": f"{lab['title']} — {label}",
            "body": f"{canonical} ({lab['version']})\n\n{ui['privacy']}\n\n{ui['prompt']}",
        }
        links.append((label, REPO + "/issues/new?" + urlencode(fields)))
    return links


def on_page_context(context, *, page, config, nav):
    """Resolve equivalent language URLs and describe only the content visible on this page."""
    lang = "en" if page.url.startswith("en/") else "cs"
    prefix = "en/" if lang == "en" else ""
    route = page.url.removeprefix(prefix)
    edition = config.extra["catalogue"][lang]
    text, ui = edition["labels"], edition["ui"]
    brand = text["book_name"]
    base = config.site_url.rstrip("/") + "/"
    canonical = base + page.url
    title, description = ui["headline"], ui["summary"]
    lab = card = topic = None
    labs = []
    key = route.strip("/").split("/")[-1] or "home"
    crumbs = [(brand, prefix)]
    resource = {"@type": "CollectionPage"}
    share = f"images/share-{lang}-page-{key}.jpg"
    if route.startswith("labs/") and route != "labs/":
        lab = edition["labs"][key]
        title, share = lab["title"], lab["share"]
        copy, meta = lab["text"], lab["meta"]
        question = (copy.get("question") or copy["subtitle"]).split(" – ", 1)[-1]
        description = f"{question} {meta['age']} {text['years']} · {meta['minutes']} min. {ui['step_hint']}"
        crumbs.append((lab["chapter_title"], lab["chapter_url"]))
        resource = {
            "@type": ["HowTo", "LearningResource"],
            "typicalAgeRange": meta["age"].replace("–", "-"),
            "step": [
                {"@type": "HowToStep", "text": step, "url": canonical + f"#step-{i}"}
                for i, step in enumerate(lab["steps"], 1)
            ],
            "supply": [{"@type": "HowToSupply", "name": item["item"]} for item in copy["materials"]],
            "tool": [{"@type": "HowToTool", "name": item["item"]} for item in copy["tools"]],
        }
        if str(meta["minutes"]).isdigit():
            resource["totalTime"] = f"PT{meta['minutes']}M"
        context["feedback"] = feedback_links(lab, ui, canonical)
    elif route.startswith("chapters/"):
        card = edition["by_slug"][key]
        title, description, share, labs = card["title"], card["question"], card["share"], card["labs"]
    elif route == "labs/":
        title, description, labs = ui["finder"], ui["find_hint"], list(edition["labs"].values())
    elif route:
        topic = edition["topics"][key]
        title, description, labs = topic["title"], topic["intro"], topic["labs"]
    else:
        resource = {
            "@type": "Book",
            "name": brand,
            "bookFormat": "https://schema.org/EBook",
            "url": base + f"downloads/{lang}/" + ("illustrated.pdf" if edition["illustrated_size"] else "book.pdf"),
        }
    if route:
        crumbs.append((title, page.url))
    resource = {
        "name": title,
        "url": canonical,
        "description": description,
        "inLanguage": lang,
        "image": base + share,
        "author": {"@type": "Organization", "name": config.extra["publication"]["credit"]},
        "license": config.extra["publication"]["license_url"],
        **resource,
    }
    graph = [resource]
    if route:
        graph.append(
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": i, "name": label, "item": base + url}
                    for i, (label, url) in enumerate(crumbs, 1)
                ],
            }
        )
    context.update(
        lang=lang,
        prefix=prefix,
        route=route,
        key=key,
        edition=edition,
        ui=ui,
        text=text,
        title=title,
        description=description,
        canonical=canonical,
        domain=base,
        share=share,
        graph={"@context": "https://schema.org", "@graph": graph},
        crumbs=crumbs,
        repo=REPO,
        discussion_search="https://github.com/search?"
        + urlencode(
            {"type": "discussions", "q": f'repo:{REPO.removeprefix("https://github.com/")} "{route.rstrip("/")}"'}
        ),
        audiences=AUDIENCES,
        collections=COLLECTIONS,
        time_filters=TIME_FILTERS,
        lab=lab,
        card=card,
        topic=topic,
        labs=labs,
        google=os.environ.get("GOOGLE_SITE_VERIFICATION"),
        bing=os.environ.get("BING_SITE_VERIFICATION"),
    )
    return context
