"""Command line interface for PDFWork."""

from __future__ import annotations

import argparse
import sys

from pdfwork.editor import edit_pdf


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pdfwork",
        description="Edit PDF pages: delete pages, reorder pages, and rotate pages by any degree value.",
    )
    parser.add_argument("input", help="input PDF file")
    parser.add_argument("output", help="output PDF file")
    parser.add_argument("--keep", help="pages to keep, e.g. 1,3-5 (default: all pages)")
    parser.add_argument("--delete", help="pages to remove from the original PDF, e.g. 2,4-6")
    parser.add_argument("--order", help="new page order, e.g. 3,1,2 or 5-1")
    parser.add_argument("--rotate", type=float, default=0, help="degrees to rotate selected pages")
    parser.add_argument(
        "--rotate-pages",
        help="pages to rotate after keep/delete/order have been applied (default: all output pages)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        edit_pdf(
            args.input,
            args.output,
            keep=args.keep,
            delete=args.delete,
            order=args.order,
            rotate=args.rotate,
            rotate_pages=args.rotate_pages,
        )
    except Exception as exc:  # noqa: BLE001 - display CLI-friendly validation errors.
        parser.exit(1, f"pdfwork: error: {exc}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
