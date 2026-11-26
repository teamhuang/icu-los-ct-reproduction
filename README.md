# ICU length-of-stay CT reproduction package

Analysis code and de-identified aggregate results for
**"Admission CT features for prediction of prolonged intensive care unit stay in neurocritical care across two cohorts"**
(submitted to *Frontiers in Neurology*).

## What is here

| Path | Contents |
| --- | --- |
| `analysis/worker-0.ipynb` | 98-cell analysis notebook: data audit, model comparison, nested cross-validation, paired bootstrap, sensitivity/subgroup analyses, SHAP, STBI replication, literature checks |
| `results/*.csv` | De-identified aggregate tables: baseline characteristics, candidate predictors, model performance, ΔAUROC/ΔΔAUROC, sensitivity analyses, STBI replication, figure 3 source data |
| `figures/` | Scripts that regenerate Figure 1 and Figure 3 from archived aggregate data, plus archived-SVG conversion and packaging helpers |

## Privacy

All notebook outputs were **removed before upload**. The original outputs contained
patient names and hospital identifiers from the restricted clinical database. Only
code cells are retained. The aggregate CSVs contain summary statistics only; no
patient-level records are included. The original clinical data remain restricted
and are not distributed here. The STBI cohort is publicly available at Science Data
Bank, doi: 10.57760/sciencedb.38999 (CC BY-NC-ND). Secondary use of all data was
covered by waiver 2026289 of the Medical Ethics Committee of the Affiliated Hospital
of Putian University.

## Coverage limits — read before citing this repository

The notebook imports analysis modules from the original execution environment
(`prep.py`, `cv_engine.py`, `plots.py`, and STBI `extval.py` / `extval2.py` /
`extval3.py`, plus `internal_mechanism.py`). **Those modules were not retained in the
analysis archive and are not included here.** Therefore this repository does not
allow a full refit of the models from raw patient data. What it does allow:

1. inspection of every analytical step and parameter grid actually used;
2. reconstruction of all reported tables from the archived aggregate CSVs;
3. regeneration of Figure 1 (from manuscript counts) and Figure 3 (from
   `results/figure3_forest_data.csv`), with editable vector output.

Figure 2, Figure 4, Figure 5 and Supplementary Figure S1 were converted from
archived SVG renderings; their native patient-level out-of-fold predictions, fitted
estimators, fold assignments and SHAP matrices were not retained, so those figures
cannot be regenerated from this repository alone. `figures/convert_archived_figures.py`
requires the archived SVG files, which are not distributed here.

## Run the figure scripts

```sh
python -m pip install -r requirements.txt
python figures/plot_figure1.py
python figures/plot_figure3_compact.py   # delivered 8 x 8 cm layout
```

The figure scripts write PDF (editable text, `pdf.fonttype=42`) and 600 dpi PNG.
They use no simulated, smoothed or altered values. The delivered Figure 3 uses
`plot_figure3_compact.py`: exactly 8 x 8 cm, 10 pt Arial, no footnote, with the
horizontal error bars showing the unadjusted 95% CIs and the adjacent number
showing the point estimate. Exact CI bounds and P values are in
`results/figure3_forest_data.csv` and Table 4 of the manuscript.
`plot_figure3.py` is the earlier full-canvas version, retained for provenance.

## Software

Python 3.11; scikit-learn 1.9; XGBoost 3.2; SHAP 0.51, as recorded in the analysis
scripts. Exact patch versions of all supporting libraries were not archived.
