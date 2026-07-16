"""Web user interface for PDFWork."""

from __future__ import annotations

from tempfile import TemporaryDirectory
from uuid import uuid4

from flask import Flask, flash, redirect, render_template, request, send_file, url_for
from pypdf import PdfReader

from pdfwork.editor import edit_pdf


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_mapping(SECRET_KEY="pdfwork-dev-secret", MAX_CONTENT_LENGTH=100 * 1024 * 1024)

    @app.get("/")
    def index() -> str:
        return render_template("index.html")

    @app.post("/edit")
    def edit() -> object:
        uploaded_file = request.files.get("pdf")
        if not uploaded_file or not uploaded_file.filename:
            flash("Please choose a PDF file.")
            return redirect(url_for("index"))

        if not uploaded_file.filename.lower().endswith(".pdf"):
            flash("Only PDF files are supported.")
            return redirect(url_for("index"))

        with TemporaryDirectory() as temp_dir:
            input_path = f"{temp_dir}/input.pdf"
            output_path = f"{temp_dir}/{uuid4().hex}-edited.pdf"
            uploaded_file.save(input_path)

            try:
                reader = PdfReader(input_path)
                page_count = len(reader.pages)
                edit_pdf(
                    input_path,
                    output_path,
                    keep=_empty_to_none(request.form.get("keep")),
                    delete=_empty_to_none(request.form.get("delete")),
                    order=_empty_to_none(request.form.get("order")),
                    rotate=float(request.form.get("rotate") or 0),
                    rotate_pages=_empty_to_none(request.form.get("rotate_pages")),
                )
            except Exception as exc:  # noqa: BLE001 - present validation errors in the UI.
                flash(f"Could not edit PDF: {exc}")
                return redirect(url_for("index"))

            download_name = _download_name(uploaded_file.filename, page_count)
            return send_file(output_path, as_attachment=True, download_name=download_name, mimetype="application/pdf")

    return app


def _empty_to_none(value: str | None) -> str | None:
    if value is None:
        return None
    value = value.strip()
    return value or None


def _download_name(original_name: str, page_count: int) -> str:
    stem = original_name.rsplit(".", 1)[0]
    return f"{stem or 'pdfwork'}-edited-{page_count}-pages.pdf"


app = create_app()
