"""Convert archived matplotlib SVG figures (2, 4, 5, S1) to:
  - true vector PDF with editable text (svglib -> reportlab, pdf.fonttype 42 equivalent)
  - 600 dpi PNG

These four figures are NOT re-plotted from source data because patient-level
OOF predictions, fitted objects and SHAP matrices are absent from the workspace
(documented in the manuscript Limitations and Supplementary Table S15).
The archived SVGs are the authentic rendered outputs; this script performs a
lossless format conversion only. No data, geometry or annotation is changed.

Source SVGs: submission_v8/figures/*.svg
"""
import os, subprocess, sys
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(os.path.dirname(ROOT), "submission_v8", "figures")
DST = os.path.join(ROOT, "figures", "combined")
os.makedirs(DST, exist_ok=True)

PAIRS = [
    ("figure2_roc_pr.svg", "Figure_2"),
    ("figure4_calibration_v7.svg", "Figure_4"),
    ("figure5_shap.svg", "Figure_5"),
    ("supp_figure_los_distribution.svg", "Figure_S1"),
]

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def svg_px(path):
    """Parse SVG width/height in pt and convert to 600dpi pixels."""
    import re
    s = open(path, encoding="utf-8", errors="replace").read(1200)
    m = re.search(r'width="([\d.]+)pt"\s+height="([\d.]+)pt"', s)
    if not m:
        m = re.search(r"width='([\d.]+)pt'\s+height='([\d.]+)pt'", s)
    w, h = float(m.group(1)), float(m.group(2))
    return int(round(w * 600 / 72)), int(round(h * 600 / 72))


for src_name, out_name in PAIRS:
    src = os.path.join(SRC, src_name)
    # vector PDF with text objects where the SVG retains <text>
    drawing = svg2rlg(src)
    pdf = os.path.join(DST, out_name + ".pdf")
    renderPDF.drawToFile(drawing, pdf)

    # 600 dpi PNG via Chrome headless at computed pixel size
    w, h = svg_px(src)
    html = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_render.html")
    with open(html, "w", encoding="utf-8") as f:
        f.write(f'<html><body style="margin:0;background:white">'
                f'<img src="file:///{src.replace(chr(92),"/")}" '
                f'style="width:{w}px;height:{h}px;display:block"></body></html>')
    png = os.path.join(DST, out_name + ".png")
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
           f"--screenshot={png}", f"--window-size={w},{h}",
           "--force-device-scale-factor=1",
           "file:///" + html.replace("\\", "/")]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    im = Image.open(png)
    im.save(png, dpi=(600, 600))
    print(out_name, os.path.getsize(pdf), "pdf /", im.size, "png")
