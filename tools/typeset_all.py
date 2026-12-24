"""Typeset labs in every language and edition and list the pages that do not fit.

Usage: typeset_all.py [lab ...]   All labs without a name. An illustrated page needs a finished render in build/models/.
Fonts and TeX differ between computers, so `make ubuntu` runs this in the environment of the hosted build.
"""

import contextlib
import os
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import build

Job = tuple[str, str, bool]


def saved_render(source: Path, *, preview: bool = False) -> Path:
    """Use the finished render as it is, because the layout depends on its size only."""
    return build.MODELS / source.name


def typeset(job: Job) -> tuple[Job, str]:
    """Typeset one lab and return its error, or nothing."""
    slug, language, illustrated = job
    labels = build.read(build.CONTENT / f"langs/{language}.yaml")
    project = build.read(build.CONTENT / "project.yaml")
    project["name"] = labels["book_name"]
    build.render_views = saved_render
    with tempfile.TemporaryDirectory() as folder, open(os.devnull, "w") as quiet, contextlib.redirect_stdout(quiet):
        try:
            build.render_lab(build.LABS / slug, Path(folder), language, labels, project, illustrated)
        except (Exception, SystemExit) as error:  # noqa: BLE001 - any failure of one lab belongs in the list.
            return job, f"{type(error).__name__}: {error}"
    return job, ""


def main() -> None:
    """Typeset the selected labs in parallel."""
    known = sorted(path.parent.name for path in build.LABS.glob("*/meta.yaml"))
    names = sys.argv[1:] or known
    if unknown := set(names) - set(known):
        sys.exit(f"Unknown labs: {', '.join(sorted(unknown))}")
    languages = (build.CONTENT / "langs/editions.txt").read_text(encoding="utf-8").split()
    rendered = [name for name in names if (build.MODELS / name / "lab.png").is_file()]
    jobs = [(name, language, False) for name in names for language in languages]
    jobs += [(name, language, True) for name in rendered for language in languages]
    failed = 0
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) - 2)) as pool:
        for (name, language, illustrated), error in pool.map(typeset, jobs):
            if error:
                failed += 1
                print("FAIL", name, language, "illustrated" if illustrated else "vector", error, flush=True)
    print(f"{len(jobs)} typeset, {failed} failed, {len(names) - len(rendered)} labs without a render")
    sys.exit(bool(failed))


if __name__ == "__main__":
    main()
