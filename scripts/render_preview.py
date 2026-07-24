"""
Renders a .pdf to one PNG per page via PyMuPDF, so it can actually be looked
at (with the Read tool) before calling it done.

verify_pdf.py catches file corruption. It cannot catch a page that opens
perfectly cleanly but has content shifted, overlapping, or overflowing its
box — that class of bug only shows up by looking at the rendered pages.
Unlike the pptx/docx pipelines, no LibreOffice round-trip is needed here:
the output of build_pdf.py already *is* a PDF, so this just rasterizes it
directly.

Usage:
    python render_preview.py <file.pdf> <output_dir>
"""
import sys
import os


def main():
    pdf_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)

    import fitz
    doc = fitz.open(pdf_path)
    out_paths = []
    for i, page in enumerate(doc):
        pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5))
        out_png = os.path.join(out_dir, f"page{i + 1}.png")
        pix.save(out_png)
        out_paths.append(out_png)
    doc.close()

    print(f"Rendered {len(out_paths)} page(s) to {out_dir}")
    for p in out_paths:
        print(f"  {p}")


if __name__ == "__main__":
    main()
