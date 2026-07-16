# PDFWork

PDFWork is a small command line program for editing PDF page structure. It can:

- delete pages you do not need;
- keep only selected pages;
- reorder pages in any order, including reverse ranges;
- rotate all pages or selected pages by any degree value.

## Installation

```bash
python -m pip install -e .
```

## Usage

```bash
pdfwork input.pdf output.pdf [options]
```

Page numbers are 1-based. Lists support commas and ranges, such as `1,3-5,8`.
Reverse ranges are also supported, such as `5-1`.

### Delete unused pages

```bash
pdfwork input.pdf cleaned.pdf --delete 2,4-6
```

### Keep only selected pages

```bash
pdfwork input.pdf selected.pdf --keep 1,3-5
```

### Reorder pages

```bash
pdfwork input.pdf reordered.pdf --order 3,1,2
```

### Rotate pages

Rotate every output page by 90 degrees:

```bash
pdfwork input.pdf rotated.pdf --rotate 90
```

Rotate only the first and third output pages by 37 degrees:

```bash
pdfwork input.pdf rotated.pdf --rotate 37 --rotate-pages 1,3
```

Operations are applied in this order: keep pages, delete pages, reorder pages,
then rotate pages.

## Web UI

Run the browser-based editor with:

```bash
pdfwork-ui
```

Then open <http://127.0.0.1:5000>. The UI lets you upload a PDF, enter page
ranges for keeping/deleting/reordering pages, set a rotation angle, and download
the edited PDF.

## Windows .exe

To build a Windows executable, run these commands on Windows with Python 3.10+
installed:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/build_windows_exe.ps1
```

The executable is created at `dist\PDFWork.exe`. Double-clicking it starts a
local PDFWork app and opens the browser UI automatically.
