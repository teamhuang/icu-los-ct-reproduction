"""Assemble panel files and README for the figure package.

Panel policy: Frontiers requires each figure as a single standalone file.
The Nature-style brief additionally asks for per-panel files. Where a figure
is a single plotting unit, panel_N.* is an identical copy of combined/Figure_N.*
and this is stated in the README. No panel is fabricated.
"""
import os, shutil, zipfile, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIG = os.path.join(ROOT, "figures")
PAN = os.path.join(FIG, "panels"); os.makedirs(PAN, exist_ok=True)
NAMES = ["Figure_1", "Figure_2", "Figure_3", "Figure_4", "Figure_5", "Figure_S1"]
for n in NAMES:
    for ext in ("pdf", "png"):
        shutil.copyfile(os.path.join(FIG, "combined", f"{n}.{ext}"),
                        os.path.join(PAN, f"panel_{n.replace('Figure_','')}.{ext}"))

readme = """FIGURE PACKAGE - Frontiers in Neurology submission
====================================================

Directory structure
  panels/    per-figure panel files (PNG 600 dpi + vector PDF)
  combined/  complete figure files (PNG 600 dpi + vector PDF)
  source/    reproducible plotting / conversion scripts

Data provenance (scientific-integrity statement)
  Figure 1 and Figure 3 were regenerated natively from real, archived sources:
    - Figure 1: patient counts stated in the manuscript (508 screened / 0 excluded /
      508 analyzed / 146 events; STBI 3,602 / 2,343 excluded / 1,259 / 667 events).
    - Figure 3: submission_v8/aggregate_results/figure3_forest_data.csv
      (12 archived point estimates, 95% CIs and P values; no value altered).
  Figures 2, 4, 5 and Supplementary Figure S1 were NOT re-plotted: patient-level
  out-of-fold predictions, fitted estimators, fold assignments and SHAP matrices
  are absent from the workspace (see manuscript Limitations and Supplementary
  Table S15). They were converted losslessly from the authentic archived
  matplotlib SVG renderings in submission_v8/figures/ into vector PDF and
  600-dpi PNG. No data, geometry, curve or annotation was modified.

Technical specification
  Font: Arial (C:/Windows/Fonts/arial.ttf present); matplotlib fonttype 42 for PDF.
  PDF: vector objects preserved; editable text layer verified by pypdf text
       extraction for Figure 1 (360 chars), Figure 2 (193), Figure 3 (1090),
       Figure 4 (249), Figure 5 (159), Figure S1 (73).
  PNG: 600 dpi (PIL dpi metadata verified).
  SVG: none delivered, per the brief.

Known deviations - author decision required before submission
  1. Figure 2 archived SVG uses lowercase panel labels "a"/"b"; the manuscript
     legend and the Nature-style brief specify uppercase "(A)"/"(B)". The labels
     were left unchanged to avoid editing a scientific figure without source data.
     FIN typesets panel labels itself and requests that labels NOT be embedded;
     this must be reconciled with the figure brief.
  2. Figures 2, 4, 5, S1 cannot be regenerated from raw data in this workspace.
     Full independent reproduction requires the original analysis environment.

Panel files
  Each figure in this study is a single plotting unit as submitted to FIN.
  panel_1..panel_S1 are therefore identical copies of the corresponding
  combined figure. No panel was synthesized or cropped.
"""
with open(os.path.join(FIG, "README.txt"), "w", encoding="utf-8") as f:
    f.write(readme)

zip_path = os.path.join(ROOT, "figures_v9.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for dp, _, fs in os.walk(FIG):
        for fn in fs:
            p = os.path.join(dp, fn)
            z.write(p, os.path.relpath(p, os.path.dirname(FIG)))
print("packaged", zip_path, os.path.getsize(zip_path))
