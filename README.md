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

## Data
See Zenodo 'data' zip file https://doi.org/10.5281/zenodo.21229767 and unzip. Can replace current 'data' folder as it is empty.

## Pipeline notebooks

| Notebook | Purpose |
|----------|---------|
| `01_parse_raw.ipynb` | Parse and standardise raw LI-6800 and spectrometer files |
| `02_qc_co2_curves.ipynb` | Quality contro CO2 curves |
| `03_qc_lrc.ipynb` | QC LRC curves |
| `04_trim.ipynb` | Trim spectral data from v1 to v2 |
| `05_sif_yield.ipynb` | Produce SIF figures|
| `06_tripri.ipynb` | Statistical analyses for the manuscript using reflectance and transmittance |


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
