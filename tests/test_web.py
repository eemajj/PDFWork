from io import BytesIO

from pypdf import PdfReader, PdfWriter

from pdfwork.web import create_app


def make_pdf_bytes(pages: int = 2) -> BytesIO:
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=100, height=200)
    data = BytesIO()
    writer.write(data)
    data.seek(0)
    return data


def test_index_loads_upload_form() -> None:
    app = create_app()
    app.testing = True

    response = app.test_client().get("/")

    assert response.status_code == 200
    assert "แก้ไขหน้า PDF" in response.text
    assert "สร้าง PDF ใหม่" in response.text


def test_edit_endpoint_returns_edited_pdf() -> None:
    app = create_app()
    app.testing = True

    response = app.test_client().post(
        "/edit",
        data={
            "pdf": (make_pdf_bytes(3), "sample.pdf"),
            "order": "3,1",
            "rotate": "90",
        },
        content_type="multipart/form-data",
    )

    assert response.status_code == 200
    assert response.mimetype == "application/pdf"
    reader = PdfReader(BytesIO(response.data))
    assert len(reader.pages) == 2
    assert reader.pages[0].get("/Rotate") == 90
