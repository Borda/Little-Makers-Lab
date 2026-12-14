"""Select languages and chapters for the workflow matrices.

Purpose: Select languages and chapters for the workflow matrices.
Scope: Read workflow inputs and the local catalogue.
Usage: Run python3 .github/scripts/select_builds.py from the checkout root with the workflow environment.
Outputs: Append JSON arrays to GITHUB_OUTPUT.
Failure: Reject conflicting or unknown selections.
Used by: The Build book workflow.
"""

import json
import os
import subprocess

catalogue = json.loads(subprocess.check_output(["make", "list", "FORMAT=json"]))
languages = catalogue["languages"]
chapters = catalogue["chapters"]
language = os.environ["LANGUAGE"]
requested = os.environ["CHAPTER"]
if language and requested:
    raise SystemExit("Select a language or a chapter. Leave both empty for the full build.")
if not languages or (language and language not in languages):
    raise SystemExit(f"Select a vector language from {languages}.")
selected = [slug for slug in chapters if not requested or slug == requested]
if not selected:
    raise SystemExit("No matching chapter. Run make list for chapter names.")
with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
    print("languages=" + json.dumps([language] if language else languages), file=output)
    print("chapters=" + json.dumps(selected), file=output)
