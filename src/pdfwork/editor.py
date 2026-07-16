"""Core PDF editing operations."""

from __future__ import annotations

from copy import copy
from pathlib import Path
from pypdf import PdfReader, PdfWriter, Transformation
from pypdf._page import PageObject


def parse_page_selection(selection: str | None, page_count: int) -> list[int]:
    """Parse a 1-based page selection into zero-based page indexes.

    Supports comma-separated page numbers and ranges, for example
    ``"1,3-5,8"``. Empty selections mean every page.
    """
    if page_count < 0:
        raise ValueError("page_count must not be negative")
    if not selection:
        return list(range(page_count))

    indexes: list[int] = []
    for raw_part in selection.split(","):
        part = raw_part.strip()
        if not part:
            continue
        if "-" in part:
            start_text, end_text = part.split("-", 1)
            start = _parse_one_based_page(start_text, page_count)
            end = _parse_one_based_page(end_text, page_count)
            step = 1 if start <= end else -1
            indexes.extend(range(start, end + step, step))
        else:
            indexes.append(_parse_one_based_page(part, page_count))

    if not indexes:
        raise ValueError("page selection did not contain any pages")
    return indexes


def edit_pdf(
    input_path: str | Path,
    output_path: str | Path,
    *,
    keep: str | None = None,
    delete: str | None = None,
    order: str | None = None,
    rotate: float = 0,
    rotate_pages: str | None = None,
) -> None:
    """Edit a PDF by keeping/deleting/reordering/rotating pages.

    Page options use 1-based numbering. Operations are applied in this order:
    choose pages to keep, delete pages, reorder pages, then rotate selected pages.
    """
    if keep and order:
        raise ValueError("use either keep or order, not both")

    reader = PdfReader(str(input_path))
    source_pages = list(reader.pages)
    selected_indexes = parse_page_selection(order or keep, len(source_pages))

    if delete:
        delete_indexes = set(parse_page_selection(delete, len(source_pages)))
        selected_indexes = [index for index in selected_indexes if index not in delete_indexes]

    if not selected_indexes:
        raise ValueError("no pages remain after applying the requested edits")

    rotate_output_indexes = set(parse_page_selection(rotate_pages, len(selected_indexes))) if rotate else set()
    writer = PdfWriter()
    for output_index, source_index in enumerate(selected_indexes):
        page = source_pages[source_index]
        if rotate and (not rotate_pages or output_index in rotate_output_indexes):
            page = rotate_page(page, rotate)
        writer.add_page(page)

    with Path(output_path).open("wb") as output_file:
        writer.write(output_file)


def rotate_page(page: PageObject, degrees: float) -> PageObject:
    """Return a copy of *page* rotated by any degree value.

    Multiples of 90 degrees use the PDF page rotation attribute so PDF viewers
    can display the page with the expected dimensions. Other angles rotate the
    page contents around the page center while preserving the page size.
    """
    rotated = copy(page)
    normalized_degrees = degrees % 360
    if normalized_degrees % 90 == 0:
        return rotated.rotate(int(normalized_degrees))

    center_x = float(rotated.mediabox.width) / 2
    center_y = float(rotated.mediabox.height) / 2
    transform = (
        Transformation()
        .translate(tx=-center_x, ty=-center_y)
        .rotate(normalized_degrees)
        .translate(tx=center_x, ty=center_y)
    )
    rotated.add_transformation(transform)
    return rotated


def _parse_one_based_page(text: str, page_count: int) -> int:
    try:
        page_number = int(text)
    except ValueError as exc:
        raise ValueError(f"invalid page number: {text!r}") from exc

    if page_number < 1 or page_number > page_count:
        raise ValueError(f"page {page_number} is outside 1-{page_count}")
    return page_number - 1
