"""Figure 3 - compact 8x8 cm canvas, 10 pt, no footnote.

Same archived data (figure3_forest_data.csv). No value is simulated, smoothed
or altered. Canvas is exactly 8 x 8 cm (vector PDF + 600 dpi PNG).

Standard forest-plot layout: the horizontal error bars ARE the 95% CI, so the
numeric CI strings are not repeated; the right column shows the point estimate
only. Exact CI bounds and P values remain in Table 4. No footnote is drawn.
"""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial"],
    "font.size": 10,
    "axes.labelsize": 10,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 9,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
# Self-contained: the archived aggregate table is shipped in the repo's results/.
REPO_ROOT = os.path.dirname(HERE)
CSV = os.path.join(REPO_ROOT, "results", "figure3_forest_data.csv")
rows = list(csv.DictReader(open(CSV, encoding="utf-8")))


def label(cohort, algo, contrast):
    c = "O" if cohort == "Original cohort" else "S"
    a = {"logistic": "L", "rf": "R"}[algo]
    n = {
        "CT increment over simple baseline": "simple",
        "CT increment over extended baseline": "extend",
        "Increment difference (ΔΔ)": "ΔΔ",
    }[contrast]
    return f"{c}{a} {n}"


ys = list(range(len(rows)))[::-1]
CM = 1 / 2.54
fig, ax = plt.subplots(figsize=(8 * CM, 8 * CM))

for y, r in zip(ys, rows):
    est, lo, hi = float(r["est"]), float(r["lo"]), float(r["hi"])
    dd = "ΔΔ" in r["contrast"]
    color = "#2A6FBB" if dd else "#666666"
    marker = "D" if dd else "o"
    ax.errorbar(est, y, xerr=[[est - lo], [hi - est]], fmt=marker, color=color,
                markersize=5, elinewidth=1.1, capsize=3, capthick=1.1)
    # right-aligned estimate column: every number ends at the same x, so the
    # longest label can never be pushed past the right edge of the canvas.
    ax.text(0.137, y, f"{est:+.3f}", va="center", ha="right", fontsize=10,
            color=color)

ax.axvline(0, color="#999999", lw=0.8, zorder=0)
ax.set_yticks(ys)
ax.set_yticklabels([label(r["cohort"], r["algorithm"], r["contrast"]) for r in rows])
ax.set_xlabel("ΔAUROC (95% CI)", fontsize=10, labelpad=4)
ax.set_xlim(-0.034, 0.142)
ax.set_xticks([0, 0.050, 0.100])
ax.grid(axis="x", color="#EEEEEE", lw=0.5, zorder=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

handles = [
    Line2D([], [], marker="o", color="#666666", ls="", label="CT increment"),
    Line2D([], [], marker="D", color="#2A6FBB", ls="", label="ΔΔ contrast"),
]
fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.008),
           frameon=False, ncol=2, handletextpad=0.3, columnspacing=1.0, fontsize=9)

# left=0.28 gives the y labels ~2.24 cm, enough for "OL extend" at 10 pt;
# bottom=0.24 reserves distinct bands for the x label and the legend.
fig.subplots_adjust(left=0.28, right=0.99, top=0.985, bottom=0.24)

OUT = os.path.join(REPO_ROOT, "figure_outputs")
out_pdf = os.path.join(OUT, "Figure_3.pdf")
out_png = os.path.join(OUT, "Figure_3.png")
os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
fig.savefig(out_pdf, format="pdf")
fig.savefig(out_png, format="png", dpi=600)
print("saved", out_pdf, out_png)
