"""Lay out covers, learning prompts and linked contents for print and screen.

Purpose: Give a complete book and each exported chapter their own navigation.
Scope: Draw A4 pages in the selected language. Page numbers in the outline are one-based.
Usage: Add the covers and introductions while assembling the PDF, then call finish.
Outputs: Add printable contents, bookmarks, internal links and physical page numbers to the PDF.
Failure: Reject any text that cannot fit at its intended size or any link outside the publication.
Used by: tools/build.py for both the illustrated and vector editions.
"""

import html
import re
from functools import cache
from itertools import product
from pathlib import Path

import pymupdf as pdf
from typeset import COLORS, SIZES, VERIFICATION_CHECKS, age_range, footer, rgb, styled_svg, verification_stamp

ART = Path(__file__).resolve().parents[1] / "content/guide"
INK = "#" + COLORS["ink"]
TEAL = "#" + COLORS["teal"]
LINE_HEIGHT = 1.16
PLAYS_PER_PAGE = 5
# Points available for the games below the heading of a play sheet.
PLAY_AREA = 635
OPENING_PAGES = 3
#: Column widths tried for the everyday cases, in points.
CASE_WIDTHS = range(138, 200, 12)
#: Title and gaps around the panels of one reading, and the smallest useful answer box, in points.
READING_GAPS, ANSWER_MINIMUM = 53, 100
#: Widths of the 1000 × 360 pictures beside or above the explanation, in points.
PICTURES = {"compact": 241, "roomy": 292, "large": 506}
#: Top of the first reading on a page, lower below the invitation of the chapter.
READING_TOP = {False: 66.0, True: 99.0}
#: Lowest edge of the panels above the footer.
PAGE_END = 798
A4 = (595.276, 841.89)


def _joined(copy: str) -> str:
    """Keep a one-letter word with the next one, as Czech typesetting requires, and a number with its unit."""
    joined = re.sub(r"(?<!\w)([^\W\d_]) (?=\w)", "\\1\u00a0", copy)
    return re.sub(r"(?<=\d) (?=(?:[cmk]?m|ml|l|g|kg|s|h|°C|V|hPa|min|minut\w*|sekund\w*|seconds?)\b)", "\u00a0", joined)


def text(page, bounds, copy, size, colour=INK, *, bold=True, centre=False):
    """Set searchable localized text without silently clipping or shrinking it."""
    css = (
        f"body{{font-family:sans-serif;font-size:{size}pt;line-height:{LINE_HEIGHT};margin:0;"
        f"color:{colour};font-weight:{'bold' if bold else 'normal'};text-align:{'center' if centre else 'left'}}}"
    )
    spare, _ = page.insert_htmlbox(bounds, html.escape(_joined(copy)), css=css, scale_low=1)
    if spare < 0:
        raise ValueError(f"Text does not fit at {size} pt on page {page.number + 1}: {copy}")
    return spare


def svg(page, bounds, source: Path | bytes, *, trim: bool = False):
    """Keep the original vector artwork when placing a drawing or an icon.

    Trim the empty margin of a drawing where a small picture needs its full width.
    """
    data = source if isinstance(source, bytes) else source.read_bytes()
    with pdf.open("svg", styled_svg(data)) as drawing, pdf.open("pdf", drawing.convert_to_pdf()) as vector:
        clip = pdf.Rect(vector[0].rect)
        if trim:
            ink = pdf.EMPTY_RECT()
            for _, box in vector[0].get_bboxlog():
                ink |= pdf.Rect(box) & clip
            clip = ink + (-2, -2, 2, 2) & clip if not ink.is_empty else clip
        page.show_pdf_page(pdf.Rect(bounds), vector, 0, clip=clip)


def jump(page, bounds, number):
    """Point to the top of a physical page in this edition."""
    if not 1 <= number <= len(page.parent):
        raise ValueError(f"Missing destination {number} on page {page.number + 1}.")
    page.insert_link({"kind": pdf.LINK_GOTO, "from": pdf.Rect(bounds), "page": number - 1, "to": pdf.Point(0, 0)})


def lab_header(page, left, title, first, *, version, in_chapter):
    """Link the chapter name to its map and the activity name to its first page."""
    for side, bounds, label in (
        ("left", (44, 13, 291, 35), left),
        ("right", (303, 13, 551, 35), title),
    ):
        size = SIZES["navigation"]
        css = f"body{{margin:0;color:{TEAL};font:bold {size}pt sans-serif;text-align:{side}}}"
        caption = html.escape(label)
        if side == "right":
            style = f"font-size:{SIZES['footer']}pt;font-weight:normal;color:#{COLORS['credit']}"
            caption += f'&#160;&#160;<span style="{style}">{html.escape(version)}</span>'
        spare, _ = page.insert_htmlbox(bounds, caption, css=css, scale_low=1)
        if spare < 0:
            raise ValueError(f"Navigation label does not fit: {label}")
        if side == "right":
            jump(page, bounds, first)
        elif in_chapter:
            jump(page, bounds, 2)
    page.draw_line((44, 30), (551, 30), color=rgb("frame"), width=1)


def age_count(ages, group):
    """Count each guide once in each age band that overlaps its main activity."""
    return sum(span.start <= group["max"] and span.stop > group["min"] for span in ages)


def map_art(source: Path) -> bytes:
    """Hide decorative SVG shapes only on map cards, preserving the original lab drawing."""
    # Keep paths, definitions and namespace prefixes byte-for-byte intact for the SVG renderer.
    return re.sub(rb'<(?:rect|path)\s[^>]*?\bdata-map="hide"[^>]*/>', b"", source.read_bytes())


def book_map(page, cards, labels, project):
    """Link each chapter to its cover and show the same age counts as that cover."""
    text(page, (42, 19, 551, 58), labels["book_map"], SIZES["contents_title"])
    for i, group in enumerate(project["age_groups"]):
        left = 238 + 105 * i
        svg(page, (left, 22, left + 29, 51), ART / "ages" / f"{group['icon']}.svg")
        age = f"{group['min']}–{group['max']} {labels['years']}"
        text(page, (left + 30, 30, left + 104, 51), age, SIZES["caption"], TEAL)
    page.draw_line((44, 60), (550, 60), color=rgb("gold"), width=3)
    text(page, (43, 73, 552, 110), labels["book_map_hint"], SIZES["prompt"], bold=False)
    pitch = min(90, 680 / ((len(cards) + 1) // 2))
    label_font = pdf.Font("hebo")
    for index, (number, title, destination, drawing, ages) in enumerate(cards):
        x = 43 + index % 2 * 259
        y = 116 + index // 2 * pitch
        bounds = (x, y, x + 250, y + pitch - 6)
        page.draw_rect(bounds, fill=rgb("paper"), color=rgb("frame"), width=0.7, radius=0.12)
        svg(page, (x + 5, y + 5, x + 94, y + pitch - 11), map_art(drawing))
        heading = f"{number:02}  {title}"
        size = SIZES["label"]
        lines = 1 if label_font.text_length(heading, fontsize=size) <= 144 else 2
        title_y = y + (pitch - 32 - lines * size * LINE_HEIGHT) / 2
        text(page, (x + 100, title_y, x + 245, y + pitch - 32), heading, size)
        for i, group in enumerate(project["age_groups"]):
            left = x + 100 + 49 * i
            top = y + pitch - 32
            colour = tuple(value / 255 for value in bytes.fromhex(group["color"]))
            page.draw_rect((left, top, left + 45, top + 20), fill=colour, color=None, radius=0.2)
            svg(page, (left + 2, top + 1, left + 20, top + 19), ART / "ages" / f"{group['icon']}.svg")
            count = age_count(ages, group)
            text(page, (left + 20, top + 3, left + 44, top + 20), str(count), SIZES["caption"], centre=True)
        jump(page, bounds, destination)
    footer(page, project)


def cover(page, project, labels, ages, chapter=None):
    """Frame the opening artwork with a title and counts of available activities."""
    svg(page, page.rect, ART / "cover.svg")
    badge = labels["workshop"]
    page.draw_rect((42, 38, 286, 73), fill=rgb("gold"), color=None, radius=0.25)
    text(page, (46, 46, 282, 72), badge.upper(), SIZES["prompt"], centre=True)
    if chapter:
        number, copy = chapter
        text(
            page, (43, 95, 554, 124), f"{project['name']}   /   {labels['chapter']} {number:02}", SIZES["heading"], TEAL
        )
        title = copy["title"]
        size = SIZES["chapter_title" if len(title) < 18 else "chapter_long"]
        text(page, (41, 126, 555, 220), title, size)
        text(page, (44, 219, 553, 281), copy["question"], SIZES["cover_heading"], TEAL)
    else:
        text(page, (40, 100, 555, 178), project["name"], SIZES["book_title"])
        text(page, (43, 176, 555, 240), labels["slogan"], SIZES["slogan"], TEAL)
    svg(page, (43, 568, 75, 600), ART / "sections/age-groups.svg")
    text(page, (83, 574, 551, 607), labels["distribution"], SIZES["cover_heading"])
    for i, group in enumerate(project["age_groups"]):
        low, high = group["min"], group["max"]
        color = tuple(component / 255 for component in bytes.fromhex(group["color"]))
        x = 43 + 173 * i
        page.draw_rect((x, 611, x + 163, 695), fill=color, color=None, radius=0.16)
        svg(page, (x + 23, 619, x + 68, 664), ART / "ages" / f"{group['icon']}.svg")
        text(page, (x + 4, 669, x + 87, 690), f"{low}–{high} {labels['years']}", SIZES["caption"], TEAL, centre=True)
        count = age_count(ages, group)
        size = SIZES["count" if count < 100 else "count_large"]
        text(page, (x + 82, 653 - size * LINE_HEIGHT / 2, x + 156, 689), str(count), size, centre=True)
    text(page, (44, 705, 551, 730), labels["age_note"], SIZES["caption"], bold=False, centre=True)
    if chapter:
        size = SIZES["cover_key"]
        text(page, (45, 731, 183, 747), labels["verification_heading"], size, TEAL)
        for i, key in enumerate(VERIFICATION_CHECKS):
            x = 183 + 91 * i
            svg(page, (x, 726, x + 22, 748), verification_stamp(key, active=True))
            text(page, (x + 26, 731, x + 91, 747), labels["verification_names"][key], size, bold=False)
    text(page, (45, 759 if chapter else 751, 549, 787), project["credit"], SIZES["cover_credit"], TEAL, centre=True)
    page.draw_line((45, 794), (550, 794), color=rgb("gold"), width=2)
    footer(page, project)


def _opening_page(doc, index: int, copy: dict, project: dict):
    """Give a page for the adult reader its heading and one leading thought."""
    page = doc[index]
    text(page, (44, 34, 551, 72), copy["title"], SIZES["contents_title"])
    page.draw_line((44, 74), (550, 74), color=rgb("gold"), width=3)
    text(page, (44, 84, 551, 142), copy["lead"], SIZES["heading"], TEAL)
    footer(page, project)
    return page


def _icon_row(page, bounds, icon: str, title: str, copy: str, fill: str) -> None:
    """Set a shared symbol beside a short heading and its explanation."""
    left, top, right, bottom = bounds
    page.draw_rect(bounds, fill=rgb(fill), color=None, radius=0.12)
    middle = (top + bottom) / 2
    svg(page, (left + 10, middle - 24, left + 58, middle + 24), ART / f"{icon}.svg")
    text(page, (left + 70, top + 10, right - 10, top + 32), title, SIZES["heading"])
    text(page, (left + 70, top + 33, right - 10, bottom - 4), copy, SIZES["explanation"], bold=False)


def _pairs(page, top: float, pairs: list, height: float, fill: str) -> None:
    """Set short named statements in two columns."""
    for index, (title, copy) in enumerate(pairs):
        x, y = 44 + index % 2 * 258, top + index // 2 * (height + 8)
        page.draw_rect((x, y, x + 249, y + height), fill=rgb(fill), color=None, radius=0.1)
        text(page, (x + 12, y + 9, x + 239, y + 30), title, SIZES["label"], TEAL)
        text(page, (x + 12, y + 30, x + 239, y + height - 4), copy, SIZES["explanation"], bold=False)


def opening(doc, first: int, copy: dict, project: dict) -> None:
    """Tell the family why the book exists, what it stands on and how to begin, before the first chapter."""
    why, principles, start = copy["why"], copy["principles"], copy["start"]
    page = _opening_page(doc, first, why, project)
    for index, part in enumerate(why["parts"]):
        top = 146 + index * 102
        _icon_row(
            page, (44, top, 551, top + 95), part["icon"], part["title"], part["text"], ("sun", "mint", "sky")[index]
        )
    text(page, (44, 458, 551, 486), why["gains_title"], SIZES["story"])
    _pairs(page, 494, why["gains"], 90, "everyday")
    page = _opening_page(doc, first + 1, principles, project)
    for index, item in enumerate(principles["items"]):
        top = 128 + index * 110
        _icon_row(
            page, (44, top, 551, top + 100), item["icon"], item["title"], item["text"], ("mint", "sun")[index % 2]
        )
    page = _opening_page(doc, first + 2, start, project)
    text(page, (44, 138, 551, 165), start["steps_title"], SIZES["story"])
    for index, (icon, title, note) in enumerate(start["steps"]):
        top = 172 + index * 60
        svg(page, (48, top, 92, top + 44), ART / f"{icon}.svg")
        text(page, (104, top + 3, 551, top + 24), title, SIZES["heading"])
        text(page, (104, top + 24, 551, top + 48), note, SIZES["explanation"], bold=False)
    text(page, (44, 482, 551, 508), start["adult_title"], SIZES["story"])
    _pairs(page, 520, start["adult"], 122, "tip")


def collage(page, pictures, *, book=False):
    """Layer two rows of snapshots while keeping the clickable regions separate."""
    count = len(pictures)
    if not 1 <= count <= 8:
        raise ValueError("A cover needs one to eight distinct activities.")
    split = count // 2 if count > 3 else count
    rows = (pictures[:split], pictures[split:])
    height = 152 if book else 136
    top = 239 if book else 282
    for row, entries in enumerate(rows):
        if not entries:
            continue
        step = min(210, 510 / len(entries))
        width = step + 8
        for column, (source, name, destination) in enumerate(entries):
            x = (page.rect.width - step * len(entries)) / 2 + step * column - 4
            y = top + row * (height - 4) + (column % 2) * 5
            angle = (2, -2, 2, -2)[column] * (-1 if row else 1)
            with pdf.open() as card:
                face = card.new_page(width=width, height=height)
                face.draw_rect(face.rect, fill=(1, 1, 1), color=rgb("frame"), width=2)
                caption = 46 if len(entries) == 4 else 41
                frame = pdf.Rect(11, 10, width - 16, height - caption)
                if source.suffix == ".svg":
                    svg(face, frame, source)
                else:
                    face.insert_image(frame, filename=str(source))
                text(face, (12, frame.y1 + 3, width - 18, height - 4), name, SIZES["cover_caption"], centre=True)
                # Allow rotation without distorting the original proportions.
                box = face.rect * pdf.Matrix(angle)
                box += (x - box.x0, y - box.y0, x - box.x0, y - box.y0)
                page.show_pdf_page(box, card, 0, rotate=angle)
            centre = x + width / 2
            page.draw_rect((centre - 22, y - 2, centre + 22, y + 9), color=None, fill=rgb("gold"), fill_opacity=0.82)
            jump(page, (x + 7, y + 8, x + width - 4, y + height - 3), destination)


def _map_face(page, bounds, height: float, wide: bool, name: str, drawing: Path) -> None:
    """Draw a map card with the lab artwork and name beside the space for its indicators."""
    x, y = bounds[0], bounds[1]
    page.draw_rect(bounds, fill=rgb("paper"), color=rgb("frame"), width=0.7, radius=0.12)
    if wide:
        svg(page, (x + 7, y + 6, x + 143, y + height - 38), map_art(drawing))
        text(page, (x + 5, y + height - 35, x + 145, y + height - 2), name, SIZES["caption"], centre=True)
    else:
        # The picture leads the card. The name takes a narrow column beside it.
        svg(page, (x + 4, y + 3, x + 90, y + height - 3), map_art(drawing), trim=True)
        size = _name_size(name, 61, height - 4, SIZES["cover_caption" if height >= 55 else "navigation"])
        used = _height(name, 62, size, bold=True)
        text(page, (x + 94, y + (height - used) / 2, x + 156, y + height + 2), name, size, centre=True)


def _name_size(name: str, width: float, height: float, size: float) -> float:
    """Keep the shared type size and reduce it only for a name that does not fit its column."""
    font = pdf.Font("hebo")
    while size > 6.5:
        longest = max(font.text_length(word, fontsize=size) for word in _joined(name).split(" "))
        if longest <= width and _height(name, width + 1, size, bold=True) <= height:
            break
        size -= 0.5
    return size


def chapter_map(page, title, tiles, labels, project, play_start):
    """Offer a local route through the chapter without changing its reading order."""
    levels = list(labels["difficulty_names"])
    label_font = pdf.Font("hebo")

    def order(tile):
        meta = tile[0]
        duration = tuple(int(value) for value in str(meta["minutes"]).replace("-", "–").split("–"))
        return levels.index(meta["difficulty"]), duration

    if not tiles:
        raise ValueError("A chapter map needs at least one activity.")
    text(page, (43, 26, 551, 52), title, SIZES["label"], TEAL)
    page.draw_line((44, 52), (550, 52), color=rgb("gold"), width=3)
    text(page, (42, 60, 551, 100), labels["map_title"], SIZES["contents_title"])
    button = (379, 63, 551, 94)
    page.draw_rect(button, color=None, fill=rgb("sun"), radius=0.25)
    text(page, (379, 70, 551, 94), labels["play_title"] + " →", SIZES["prompt"], TEAL, centre=True)
    jump(page, button, play_start)
    text(page, (43, 101, 552, 128), labels["map_hint"], SIZES["prompt"], bold=False)
    rows = (len(tiles) + 1) // 2
    pitch = min(222, 670 / rows)
    top = 128 + (670 - rows * pitch) / 2
    gap = min(10, pitch / 11)
    height = pitch - gap
    wide = height >= 96
    for i, (meta, name, destination, drawing, scale) in enumerate(sorted(tiles, key=order)):
        x = 43 + (i % 2) * 259
        y = top + (i // 2) * pitch
        bounds = (x, y, x + 250, y + height)
        _map_face(page, bounds, height, wide, name, drawing)
        # Keep each card's three familiar indicators aligned, even across a short final row.
        step = min(35, (height - gap) / 3)
        column = x + (149 if wide else 158)
        centre = y + height / 2
        side = min(17, step - 2)
        age = age_range(meta["age"])
        faces = [
            "ages/" + group["icon"]
            for group in project["age_groups"]
            if group["min"] < age.stop and group["max"] >= age.start
        ]
        for j, (colour, icons, label) in enumerate(
            (
                ("sky", faces, f"{meta['age']} {labels['map_years']}"),
                ("time", ["sections/clock"], f"{meta['minutes']} min"),
                ("mist", [], ""),
            )
        ):
            cy = centre + (j - 1) * step
            right = x + 246
            page.draw_rect(
                (column, cy - step / 2 + 0.6, right, cy + step / 2 - 0.6), fill=rgb(colour), color=None, radius=0.18
            )
            if icons:
                # Centre each icon group and label together. Use the same icon size
                # for the clock and every age band, including all three faces.
                icon_size = min(side, 13)
                size = SIZES["cover_caption" if wide else "navigation"]
                width = label_font.text_length(label, fontsize=size)
                spacing = 4
                left = (column + right - len(icons) * icon_size - spacing - width) / 2
                for icon in icons:
                    svg(page, (left, cy - icon_size / 2, left + icon_size, cy + icon_size / 2), ART / f"{icon}.svg")
                    left += icon_size
                text(page, (left + spacing, cy - size * 0.58, right, cy + size * 0.8), label, size)
            else:
                half = min(side / 2, 7)
                mid = (column + right) / 2
                with pdf.open(scale) as bars:
                    page.show_pdf_page(pdf.Rect(mid - 5 * half, cy - half, mid + 5 * half, cy + half), bars, 0)
        jump(page, bounds, destination)
    footer(page, project)
    page.parent.reload_page(page)


def _question(lesson: dict) -> str | None:
    """Return the prompt of a reading, if it has one worth a space for an answer."""
    return lesson.get("check") or lesson.get("sketch")


def _reading_pages(lessons: dict, rows: dict, last_end: float) -> list[list[str]]:
    """Pair neighbouring readings while their texts fit.

    Give a transfer question its own page.
    """
    batches: list[list[str]] = []
    final = list(lessons)[-1]
    for topic, lesson in lessons.items():
        end = last_end if topic == final else PAGE_END
        previous = batches[-1] if batches else []
        alone = len(previous) != 1 or "check" in lesson or "check" in lessons[previous[0]]
        if not alone:
            pair = [previous[0], topic]
            alone = _spare_height([rows[key] for key in pair], len(batches) == 1, end) < 0
        if alone:
            batches.append([topic])
        else:
            previous.append(topic)
    return batches


def _printed_questions(lessons: dict, topics: list[str], spare: float) -> list[str]:
    """Keep the questions that get a box large enough for an answer and drop the others."""
    asked = [topic for topic in topics if _question(lessons[topic])]
    while asked and spare < len(asked) * ANSWER_MINIMUM:
        asked.pop(0)
    return asked


def _spare_height(rows: list[tuple], first: bool, end: float) -> float:
    """Return the height that the text of a page leaves for its answer boxes."""
    used = sum(sum(heights[:2]) + READING_GAPS for heights in rows) + 14 * (len(rows) - 1)
    return end - READING_TOP[first] - used


@cache
def _height(copy: str, width: float, size: float, *, bold: bool = False) -> float:
    """Measure wrapped text on a scratch page, so that a panel can end just below it."""
    with pdf.open() as scratch:
        page = scratch.new_page(width=A4[0], height=A4[1])
        return A4[1] - text(page, (0, 0, width, A4[1]), copy, size, bold=bold)


def _case_heading(key: str, name: str, chapter: dict) -> str:
    """Mark a case that opens a lab of this chapter."""
    return f"→ {name}" if key in chapter["labs"] else name


def _case_widths(lesson: dict, chapter: dict, label: float) -> tuple[float, tuple[int, ...]]:
    """Give a longer case a wider column, so that the shared panel height leaves little empty space."""
    heights = [
        {
            width: _height(_case_heading(key, name, chapter), width - 20, label, bold=True)
            + _height(copy, width - 20, SIZES["prompt"])
            + 24
            for width in CASE_WIDTHS
        }
        for key, (name, copy) in lesson["cases"].items()
    ]
    choices = [widths for widths in product(CASE_WIDTHS, repeat=len(heights)) if sum(widths) == 486]
    # Among equally low rows prefer the most even columns.
    return min(
        (max(column[width] for column, width in zip(heights, widths, strict=True)), max(widths) - min(widths), widths)
        for widths in choices
    )[::2]


def _reading_rows(lesson: dict, chapter: dict, picture: int) -> tuple[float, float, tuple[int, ...]]:
    """Return the heights of the explanation and of the cases with the widths of the case columns."""
    large = picture == PICTURES["large"]
    cases, widths = _case_widths(lesson, chapter, SIZES["label" if large else "prompt"])
    height = picture * 0.36
    if large:
        return height + 14 + _height(lesson["principle"], 506, SIZES["explanation"]) + 44, cases, widths
    return max(height, _height(lesson["principle"], 493 - picture, SIZES["prompt"])), cases, widths


def _everyday_cases(page, row: float, rows: tuple, cases: dict, chapter: dict, large: bool) -> list[tuple]:
    """Draw the everyday cases of a reading and return the ones that open a lab in this chapter."""
    links = []
    x, bottom = 44.0, row + rows[1]
    for (key, (name, body)), width in zip(cases.items(), rows[2], strict=True):
        bounds = (x, row, x + width, bottom)
        page.draw_rect(bounds, color=None, fill=rgb("everyday"), radius=9 / min(width, rows[1]))
        linked = key in chapter["labs"]
        size = SIZES["label" if large else "prompt"]
        heading = _case_heading(key, name, chapter)
        right = x + width - 10
        spare = text(page, (x + 10, row + 8, right, row + 58), heading, size, TEAL if linked else INK)
        text(page, (x + 10, row + 62 - spare, right, bottom - 5), body, SIZES["prompt"], bold=False)
        if linked:
            links.append((page.number, bounds, key))
        x += width + 10
    return links


def _answer_box(page, top: float, bottom: float, question: str, large: bool) -> None:
    """Frame an unruled space for a drawing or an answer, with the question at its top."""
    page.draw_rect((44, top, 550, bottom), color=rgb("sketch"), width=1, radius=min(0.5, 9 / (bottom - top)))
    size = SIZES["label" if large else "caption"]
    svg(page, (53, top + 7, 53 + size + 3, top + 10 + size), ART / "supplies/pencil.svg")
    text(page, (74, top + 7, 541, bottom), question, size, TEAL)


def _reading(
    page,
    top: float,
    answer: float,
    rows: tuple,
    lesson: dict,
    source: Path,
    chapter: dict,
    labels,
    picture: int,
    air: float,
) -> list:
    """Stack a question, its cause and three cases, then an answer box where the reading asks for one."""
    large = picture == PICTURES["large"]
    text(page, (44, top, 550, top + 32), lesson["title"], SIZES["story"])
    row = top + 36
    explanation, cases, _ = rows
    height = picture * 0.36
    svg(page, (44, row, 44 + picture, row + height), source)
    if large:
        text(page, (44, row + 196, 550, row + explanation - 40), lesson["principle"], SIZES["explanation"], bold=False)
        heading = row + explanation - 30
        text(page, (44, heading, 550, heading + 26), labels["everyday_heading"], SIZES["heading"], TEAL)
    else:
        bounds = (57 + picture, row - 1, 550, row + explanation + 1)
        text(page, bounds, lesson["principle"], SIZES["prompt"], bold=False)
    row += explanation + 9 + air
    links = _everyday_cases(page, row, rows, lesson["cases"], chapter, large)
    question = _question(lesson)
    if question and answer:
        top = row + cases + 8
        _answer_box(page, top, top + answer, question, large or "check" in lesson)
    return links


def play_page(doc, card, labels, project):
    """Start a chapter sheet with the rules needed when someone prints a single page."""
    page = doc.new_page(width=A4[0], height=A4[1])
    text(page, (44, 26, 550, 55), labels["play_title"], SIZES["story"])
    text(page, (44, 58, 550, 81), f"{card['number']:02}   /   {card['title']}", SIZES["label"], TEAL)
    text(page, (44, 84, 551, 122), labels["play_hint"], SIZES["caption"], bold=False)
    for x, key, colour in ((44, "play_family", "sun"), (303, "play_discovery", "mint")):
        page.draw_rect((x, 126, x + 248, 154), color=None, fill=rgb(colour), radius=0.2)
        text(page, (x, 131, x + 248, 153), labels[key], SIZES["prompt"], TEAL, centre=True)
    footer(page, project)
    return page


def play_places(count: int) -> list[tuple[int, int, int]]:
    """Share the labs evenly, so that no sheet ends with a single game.

    Return the sheet, the row and the number of rows on that sheet for every lab.
    """
    sheets = -(-count // PLAYS_PER_PAGE)
    sizes = [count // sheets + (sheet < count % sheets) for sheet in range(sheets)]
    return [(sheet, row, size) for sheet, size in enumerate(sizes) for row in range(size)]


def play_row(page, place, title, age, pair, labels):
    """Leave a blank prediction area below the game and return the guide link bounds."""
    _, row, rows = place
    # Fewer games share the same height. A short draft keeps its rows together at the top.
    top = 164 + row * min(PLAY_AREA / rows, PLAY_AREA / (PLAYS_PER_PAGE - 1))
    bounds = (44, top, 551, top + 23)
    text(page, (44, top, 474, top + 23), title, SIZES["label"], TEAL)
    text(page, (474, top, 551, top + 23), f"{age} {labels['years']}", SIZES["caption"], TEAL, centre=True)
    page.draw_line((44, top + 22), (551, top + 22), color=rgb("frame"), width=1)
    spare = text(page, (44, top + 28, 292, top + 100), pair["family"], SIZES["caption"], bold=False)
    text(page, (44, top + 103 - spare, 292, top + 122 - spare), labels["play_guess"], SIZES["navigation"], TEAL)
    text(page, (303, top + 28, 551, top + 127), pair["discovery"], SIZES["caption"], bold=False)
    return bounds


def introduction(doc, chapter, copy, labels, project, drawings: Path):
    """Pair illustrated readings and make each linked everyday example a single target."""
    lessons = copy["lessons"]
    if not isinstance(lessons, dict) or not 2 <= len(lessons) <= 20:
        raise ValueError(f"{copy['title']} needs 2–20 illustrated lessons.")
    links = []
    topics = list(lessons)
    compact = {topic: _reading_rows(lesson, chapter, PICTURES["compact"]) for topic, lesson in lessons.items()}
    # The last page keeps a line free for the link to a lab in another chapter.
    last_end = 744 if "related_lab" in chapter else PAGE_END
    batches = _reading_pages(lessons, compact, last_end)
    for index, pair in enumerate(batches):
        page = doc.new_page(width=A4[0], height=A4[1])
        title = f"{labels['chapter']} {chapter['number']:02}   /   {copy['title']}"
        text(page, (44, 29, 553, 54), title, SIZES["label"], TEAL)
        page.draw_line((44, 54), (550, 54), color=rgb("gold"), width=3)
        opening = index == 0
        if opening:
            text(page, (44, 61, 550, 95), copy["invitation"], SIZES["prompt"], bold=False)
        end = last_end if topics[-1] in pair else PAGE_END
        large = len(pair) == 1
        picture = PICTURES["large" if large else "compact"]
        rows = [_reading_rows(lessons[topic], chapter, picture) for topic in pair]
        spare = _spare_height(rows, opening, end)
        if large and spare < ANSWER_MINIMUM and _question(lessons[pair[0]]):
            # A long text leaves room for its answer only beside a smaller picture.
            large, picture = False, PICTURES["compact"]
            rows = [_reading_rows(lessons[topic], chapter, picture) for topic in pair]
            spare = _spare_height(rows, opening, end)
        if spare < 0:
            raise ValueError(f"Text does not fit on page {page.number + 1}: {', '.join(pair)}")
        asked = _printed_questions(lessons, pair, spare)
        if not asked and not large:
            # Without a question, larger pictures use the space.
            roomy = [_reading_rows(lessons[topic], chapter, PICTURES["roomy"]) for topic in pair]
            if _spare_height(roomy, opening, end) >= 0:
                picture, rows = PICTURES["roomy"], roomy
                spare = _spare_height(rows, opening, end)
        answer = spare / len(asked) if asked else 0
        # Without a question, spread the parts of the page instead.
        air = 0 if asked else min(24, spare / 5)
        gap = 14 + (0 if asked else min(96, spare - 2 * air))
        top = READING_TOP[opening]
        for topic, heights in zip(pair, rows, strict=True):
            source = drawings / f"{topic}.svg"
            if source.resolve().parent != drawings.resolve() or not source.is_file():
                raise ValueError(f"Missing chapter illustration for {topic} in {drawings}.")
            box = answer if topic in asked else 0
            links.extend(_reading(page, top, box, heights, lessons[topic], source, chapter, labels, picture, air))
            top += READING_GAPS + sum(heights[:2]) + box + air + gap
        footer(page, project)
    return links


def finish(doc, entries, project, labels):
    """Append the contents only after all chapters have their final page offsets."""
    start = len(doc) + 1
    # Paginate before positioning so short lists can share the unused space
    # between the margins, heading, compact rows and phase icons.
    top_edge, bottom_edge = 162, 739
    chapter_height, default_height = 35, 27
    lab_height = default_height
    # Count printed rows per chapter, ignoring subsection bookmarks.
    counts: list[int] = []
    for level, _, _ in entries:
        if level == 1:
            counts.append(0)
        elif level == 2:
            counts[-1] += 1
    chapter_sizes = iter(counts)
    sheets: list[list[tuple]] = [[]]
    used = 0
    for level, title, destination in entries:
        if level > 2:
            continue
        if level == 1:
            # Fit up to 22 labs on one sheet without shrinking the type.
            available = (bottom_edge - top_edge - chapter_height) // max(1, next(chapter_sizes))
            lab_height = available if 24 <= available < default_height else default_height
        height = chapter_height if level == 1 else lab_height
        reserve = lab_height if level == 1 else 0
        if used + height + reserve > bottom_edge - top_edge:
            sheets.append([])
            used = 0
        sheets[-1].append((level, title, destination, height))
        used += height

    for rows in sheets:
        space = (bottom_edge - top_edge - sum(row[3] for row in rows)) / 4
        page = doc.new_page(width=A4[0], height=A4[1])
        text(page, (43, 38 + space, 553, 62 + space), project["name"], SIZES["caption"], TEAL)
        text(page, (41, 68 + space, 550, 110 + space), labels["contents"], SIZES["contents_title"])
        text(
            page, (44, 117 + space, 552, 151 + space), labels["contents_hint"], SIZES["contents_hint"], TEAL, bold=False
        )
        for index, phase in enumerate(("predict", "build", "test", "understand", "improve")):
            x = 190 + 43 * index
            svg(page, (x, 748 - space, x + 43, 791 - space), ART / "phases" / f"{phase}.svg")
        footer(page, project)
        y = top_edge + 2 * space
        for level, title, destination, height in rows:
            bounds = (43, y, 552, y + height - 3)
            size = SIZES["contents_chapter" if level == 1 else "contents_lab"]
            page.draw_rect(bounds, fill=rgb("chapterrow" if level == 1 else "labrow"), color=None, radius=0.2)
            top = y + (bounds[3] - y - LINE_HEIGHT * size) / 2
            text(page, (56 if level == 1 else 77, top, 489, y + height), title, size)
            text(page, (491, top, 549, y + height), str(destination), size, TEAL, centre=True)
            jump(page, bounds, destination)
            y += height
    doc.set_toc([*entries, [1, labels["contents"], start]])
    _page_navigation(doc, labels, start)


def _page_navigation(doc, labels, start: int) -> None:
    """Number every page and link it to the contents or cover and to its neighbours."""
    for page in doc:
        number = page.number + 1
        back = number >= start
        button = (136, 803, 196, 824)
        text(page, button, labels["cover" if back else "contents"], SIZES["navigation"], TEAL)
        jump(page, button, 1 if back else start)
        text(page, (315, 803, 393, 825), f"{number} / {len(doc)}", SIZES["navigation"], centre=True)
        for direction in (-1, 1):
            if 1 <= number + direction <= len(doc):
                x = 354 + 53 * direction
                page.draw_polyline(
                    [(x - 4 * direction, 805), (x + 2 * direction, 811), (x - 4 * direction, 817)],
                    color=rgb("teal"),
                    width=2,
                )
                jump(page, (x - 12, 800, x + 12, 824), number + direction)
