# LI-6800 Manuscript Processing

Post-processing pipeline for leaf-level spectral (reflectance/transmittance) and gas exchange physiology data from the LI-6800 and associated sensors.

## Project structure

```
li6800_ms/
├── data/
│   ├── raw/          # unmodified instrument outputs (not tracked by git)
│   └── processed/    # intermediate and final datasets (not tracked by git)
├── notebooks/        # numbered pipeline notebooks (run in order)
├── utils/            # shared Python functions imported by notebooks
└── outputs/
    ├── figures/      # manuscript figures (not tracked by git)
    └── tables/       # exported tables (not tracked by git)
```

## Pipeline notebooks

| Notebook | Purpose |
|----------|---------|
| `01_parse_raw.ipynb` | Parse and standardise raw LI-6800 and spectrometer files |
| `02_qc.ipynb` | Quality control, flagging, and filtering |
| `03_merge.ipynb` | Merge gas exchange and spectral datasets by sample ID / timestamp |
| `04_spectral_indices.ipynb` | Calculate reflectance indices and traits |
| `05_curve_fitting.ipynb` | Fit A/Ci, light-response, or other physiological curves |
| `06_statistics.ipynb` | Statistical analyses for the manuscript |
| `07_figures.ipynb` | Generate manuscript figures |

## Setup

```bash
conda env create -f environment.yml
conda activate li6800_ms
```

## Utils

Custom functions live in `utils/`. Import them in notebooks with:

```python
import sys; sys.path.insert(0, '..')  # if running from notebooks/
from utils.li6800 import parse_licor_file
from utils.spectral import reflectance_index
```
