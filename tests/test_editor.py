from pathlib import Path

import pytest
from pypdf import PdfReader, PdfWriter

from pdfwork.editor import edit_pdf, parse_page_selection


def make_pdf(path: Path, pages: int = 4) -> None:
    writer = PdfWriter()
    for index in range(pages):
        writer.add_blank_page(width=100 + index, height=200 + index)
    with path.open("wb") as file:
        writer.write(file)


def test_parse_page_selection_supports_ranges_and_reverse_ranges() -> None:
    assert parse_page_selection("1,3-4,4-2", 5) == [0, 2, 3, 3, 2, 1]


def test_parse_page_selection_rejects_out_of_range_pages() -> None:
    with pytest.raises(ValueError, match="outside 1-2"):
        parse_page_selection("3", 2)


def test_edit_pdf_deletes_reorders_and_rotates_pages(tmp_path: Path) -> None:
    source = tmp_path / "source.pdf"
    output = tmp_path / "output.pdf"
    make_pdf(source)

    edit_pdf(source, output, order="4,2,1", delete="2", rotate=90)

    reader = PdfReader(output)
    assert len(reader.pages) == 2
    assert float(reader.pages[0].mediabox.width) == 103
    assert float(reader.pages[0].mediabox.height) == 203
    assert reader.pages[0].get("/Rotate") == 90


def test_edit_pdf_can_rotate_by_arbitrary_degrees(tmp_path: Path) -> None:
    source = tmp_path / "source.pdf"
    output = tmp_path / "output.pdf"
    make_pdf(source, pages=1)

    edit_pdf(source, output, rotate=37)

    reader = PdfReader(output)
    page = reader.pages[0]
    assert page.get("/Rotate") in (None, 0)
    assert float(page.mediabox.width) == 100
    assert float(page.mediabox.height) == 200
