"""Build one chapter in each enabled language.

Purpose: Build one chapter in each enabled language.
Scope: Read CHAPTER and LANGUAGES from the workflow and reuse renders across translations.
Usage: Run python3 .github/scripts/build_chapters.py from the checkout root with the workflow environment.
Outputs: Write chapter PDFs and optional book parts through Make.
Failure: Stop at the first failed chapter build.
Used by: The Build book workflow.
"""

import json
import os
import subprocess

for index, language in enumerate(json.loads(os.environ["LANGUAGES"])):
    subprocess.run(
        ["make", "chapter", os.environ["CHAPTER"], f"LANG_CODE={language}", f"REUSE_RENDERS={int(index > 0)}"],
        check=True,
    )
