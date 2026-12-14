"""Check illustrated book bookmarks against the vector edition.

Purpose: Check illustrated book bookmarks against the vector edition.
Scope: Compare the two local PDFs for LANG_CODE before uploading the book.
Usage: Run uv run --no-sync python .github/scripts/check_book.py from the checkout root with the workflow environment.
Outputs: Leave verified PDFs in the build directory.
Failure: Stop if the illustrated book is missing or inconsistent.
Used by: The Build book workflow.
"""

import os

from website import illustrated_book, pdf_source

language = os.environ["LANG_CODE"]
if illustrated_book(language, pdf_source(language)) is None:
    raise SystemExit(f"Missing or mismatched illustrated book for {language}")
