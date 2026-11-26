"""Regenerate Figure 1 (study flow) natively with editable text.

All counts are taken verbatim from the manuscript:
- Original cohort: screened 508, excluded 0, analyzed 508
  (TBI 298, ICH 136, aneurysm 74), 146 events (28.7%),
  repeated five-fold nested CV, five repeats.
- STBI: 3,602 patient-level records, 2,343 excluded for no linked
  multimodal data, 1,259 analyzed, 667 events (53.0%), models refit
  on STBI predictors, repeated five-fold CV, five repeats.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial"],
    "font.size": 9, "pdf.fonttype": 42, "ps.fonttype": 42,
    "figure.facecolor": "white",
})
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

fig, ax = plt.subplots(figsize=(6.0, 7.2))
ax.set_xlim(0, 12); ax.set_ylim(0, 15); ax.axis("off")

def box(x, y, w, h, lines, fs=9):
    p = FancyBboxPatch((x-w/2, y-h/2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=0.12",
                       linewidth=1.0, edgecolor="#333333", facecolor="white")
    ax.add_patch(p)
    ax.text(x, y, "\n".join(lines), ha="center", va="center", fontsize=fs, color="#111111")

def arrow(x, y1, y2):
    ax.add_patch(FancyArrowPatch((x, y1), (x, y2), arrowstyle="-|>",
                                 mutation_scale=11, linewidth=0.9, color="#555555"))

# left branch
box(3, 14.1, 3.5, 0.9, ["Original cohort"])
arrow(3, 13.6, 12.8)
box(3, 12.2, 3.5, 0.9, ["Screened 508"])
arrow(3, 11.7, 10.9)
box(3, 10.3, 3.5, 0.9, ["Excluded 0"])
arrow(3, 9.8, 9.0)
box(3, 8.0, 4.6, 1.2, ["Analyzed 508", "TBI 298; ICH 136; aneurysm 74"], fs=8.5)
arrow(3, 7.4, 6.6)
box(3, 5.7, 4.2, 1.0, ["ICU stay >7 days", "146 events (28.7%)"])
arrow(3, 5.2, 4.4)
box(3, 3.6, 5.0, 1.1, ["Repeated five-fold nested CV", "Five repeats"], fs=8.5)

# right branch
box(9, 14.1, 3.5, 0.9, ["STBI cohort"])
arrow(9, 13.6, 12.8)
box(9, 12.2, 4.8, 0.9, ["Patient-level records 3,602"])
arrow(9, 11.7, 10.9)
box(9, 10.2, 5.0, 1.1, ["No linked multimodal data", "2,343 excluded"], fs=8.5)
arrow(9, 9.65, 8.9)
box(9, 8.0, 4.0, 0.9, ["Analyzed 1,259"])
arrow(9, 7.55, 6.7)
box(9, 5.7, 4.2, 1.0, ["ICU stay >7 days", "667 events (53.0%)"])
arrow(9, 5.2, 4.4)
box(9, 3.6, 5.2, 1.1, ["Models refit on STBI predictors", "Repeated five-fold CV; five repeats"], fs=8.5)

os.makedirs(os.path.join(ROOT, "figures", "combined"), exist_ok=True)
fig.savefig(os.path.join(ROOT, "figures", "combined", "Figure_1.pdf"), format="pdf", bbox_inches="tight")
fig.savefig(os.path.join(ROOT, "figures", "combined", "Figure_1.png"), format="png", dpi=600, bbox_inches="tight")
print("saved Figure_1")
