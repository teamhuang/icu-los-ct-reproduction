"""Regenerate Figure 3 from the archived real-data CSV.

Source: submission_v8/aggregate_results/figure3_forest_data.csv
No values are simulated, smoothed, or altered. The plot reproduces the
archived figure layout: gray circles = CT increments, blue diamonds =
attenuation contrasts (Delta-Delta), unadjusted 95% CI and raw P values.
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
    "axes.titlesize": 10,
    "axes.labelsize": 10,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))  # submission_v9
CSV = os.path.join(os.path.dirname(ROOT), "submission_v8", "aggregate_results", "figure3_forest_data.csv")

rows = list(csv.DictReader(open(CSV, encoding="utf-8")))


def label(cohort, algo, contrast):
    cshort = "Original" if cohort == "Original cohort" else "STBI"
    ashort = {"logistic": "Logistic", "rf": "Random forest"}[algo]
    cname = {
        "CT increment over simple baseline": "CT over simple",
        "CT increment over extended baseline": "CT over extended",
        "Increment difference (ΔΔ)": "Attenuation (ΔΔ)",
    }[contrast]
    return f"{cshort} | {ashort} | {cname}"


ys = list(range(len(rows)))[::-1]
fig, ax = plt.subplots(figsize=(10.2, 8.0))

for y, r in zip(ys, rows):
    est, lo, hi, p = float(r["est"]), float(r["lo"]), float(r["hi"]), float(r["p"])
    is_dd = "ΔΔ" in r["contrast"]
    color = "#2A6FBB" if is_dd else "#666666"
    marker = "D" if is_dd else "o"
    ax.errorbar(est, y, xerr=[[est - lo], [hi - est]], fmt=marker, color=color,
                markersize=5, elinewidth=1.0, capsize=3, capthick=1.0)
    txt = f"{est:+.3f} [{lo:+.3f}, {hi:+.3f}]  P={p:.3f}"
    ax.text(0.153, y, txt, va="center", ha="left", fontsize=10)

ax.axvline(0, color="#999999", lw=0.8, zorder=0)
ax.set_yticks(ys)
ax.set_yticklabels([label(r["cohort"], r["algorithm"], r["contrast"]) for r in rows])
ax.set_xlabel("Difference in AUROC")
ax.set_xlim(-0.032, 0.290)
ax.set_xticks([0, 0.050, 0.100, 0.150])
ax.grid(axis="x", color="#EEEEEE", lw=0.5, zorder=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

handles = [
    Line2D([], [], marker="o", color="#666666", ls="", label="CT increment"),
    Line2D([], [], marker="D", color="#2A6FBB", ls="", label="Attenuation contrast (ΔΔ)"),
]
fig.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.34, 0.045),
           frameon=False, ncol=2, handletextpad=0.4, columnspacing=1.5)
fig.text(0.10, 0.012,
         "Unadjusted conditional bootstrap CIs and P values (5,000 resamples). "
         "No attenuation contrast meets Bonferroni P < 0.0125.",
         fontsize=10, ha="left")
fig.subplots_adjust(left=0.37, right=0.80, top=0.97, bottom=0.19)

out_pdf = os.path.join(ROOT, "figures", "combined", "Figure_3.pdf")
out_png = os.path.join(ROOT, "figures", "combined", "Figure_3.png")
os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
fig.savefig(out_pdf, format="pdf", bbox_inches="tight")
fig.savefig(out_png, format="png", dpi=600, bbox_inches="tight")
print("saved", out_pdf, out_png)
