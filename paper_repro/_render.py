"""Portable Playwright Chromium renderer for vector PDF + 2x PNG publication figures."""

from __future__ import annotations

import os
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Callable

PAPER_REPRO_DIR = Path(__file__).resolve().parent
REPO_ROOT = PAPER_REPRO_DIR.parent
DATA_PATH = REPO_ROOT / "results" / "paper_data.json"
FIG_DIR = PAPER_REPRO_DIR / "figures"


def render_figure(
    *,
    html_text: str,
    stem: str,
    width: int,
    height: int,
    audit_fn: Callable[[object, str], None] | None = None,
) -> tuple[Path, Path]:
    """Render standalone HTML/SVG to single-page vector PDF and 2x PNG via Playwright Chromium."""
    from playwright.sync_api import sync_playwright

    (FIG_DIR / "src").mkdir(parents=True, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if not k.lower().endswith("_proxy")}

    with TemporaryDirectory(dir=FIG_DIR) as tmp:
        folder = Path(tmp)
        source, pdf, png = (folder / f"{stem}{ext}" for ext in (".html", ".pdf", ".png"))
        source.write_text(html_text, encoding="utf-8")

        fonts_dir = os.environ.get("CELLCODEX_FONTS_DIR", "").strip()
        if fonts_dir and Path(fonts_dir).is_dir():
            conf = folder / "fonts.conf"
            conf.write_text(
                f"<fontconfig><dir>{fonts_dir}</dir><cachedir>{folder}</cachedir></fontconfig>",
                encoding="utf-8",
            )
            env["FONTCONFIG_FILE"] = str(conf)

        with sync_playwright() as pw:
            browser = pw.chromium.launch(
                executable_path=pw.chromium.executable_path,
                args=["--no-zygote", "--no-sandbox"],
                env=env,
            )
            page = browser.new_page(
                viewport={"width": width, "height": height},
                device_scale_factor=2,
                offline=True,
            )
            page.goto(source.as_uri())
            page.evaluate("document.fonts.ready")
            if audit_fn is not None:
                for medium in ("screen", "print"):
                    page.emulate_media(media=medium)
                    audit_fn(page, medium)
            page.pdf(
                path=str(pdf),
                print_background=True,
                prefer_css_page_size=True,
                display_header_footer=False,
            )
            page.emulate_media(media="screen")
            page.screenshot(path=str(png))
            browser.close()

        # Optional vector-integrity check when pypdfium2 is installed
        try:
            import pypdfium2 as pdfium  # type: ignore[import-not-found]
            import pypdfium2.raw as raw  # type: ignore[import-not-found]

            doc = pdfium.PdfDocument(str(pdf))
            assert len(doc) == 1, f"Expected 1 PDF page, got {len(doc)}"
            types = [obj.type for obj in doc[0].get_objects()]
            assert types.count(raw.FPDF_PAGEOBJ_IMAGE) == 0, "Unexpected raster image inside vector PDF"
            print(
                f"  [{stem}] PDF verified: 1 page, {doc[0].get_size()} pt, "
                f"{types.count(raw.FPDF_PAGEOBJ_PATH)} paths, {types.count(raw.FPDF_PAGEOBJ_TEXT)} text objects, 0 raster images"
            )
        except ImportError:
            print(f"  [{stem}] Exported PDF + 2x PNG (install pypdfium2 to enable PDF vector audit)")

        out_src = FIG_DIR / "src" / source.name
        out_pdf = FIG_DIR / pdf.name
        out_png = FIG_DIR / png.name
        source.replace(out_src)
        pdf.replace(out_pdf)
        png.replace(out_png)
        return out_pdf, out_png
