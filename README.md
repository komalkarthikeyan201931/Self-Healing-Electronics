# Self-Healing Electronics — FTIR, Mechanical and Electrical Analysis

This repository contains a reproducible Python workflow for secondary computational analysis of maleamic-acid-amide (MA) and maleimide (MI) terminated PDMS networks.

## Scope

The project analyses FTIR spectra, tensile tests, broadband dielectric spectroscopy (BDS), electrical breakdown (EBD), statistical summaries, and exploratory machine-learning comparisons. It also includes a proposed workflow for analysing future measured electrical self-healing data.

**Scientific limitation:** the source PDMS dataset contains mechanical healing observations and electrical characterisation of intact films, but no paired electrical measurements on damaged and healed specimens. The project therefore does not claim that electrical self-healing has been experimentally demonstrated.

## Data provenance

The primary PDMS measurements are attributed to P. Ramah, L. Yu, A. E. Daugaard, and A. L. Skov, *RSC Applied Polymers* (2024), DOI: [10.1039/D4LP00169A](https://doi.org/10.1039/D4LP00169A). The source dataset is deposited at [OSF DOI 10.17605/OSF.IO/UNEQ8](https://doi.org/10.17605/OSF.IO/UNEQ8); the project provenance record identifies the source-data licence as CC BY-NC 3.0. See `Dataset/Metadata/dataset_provenance.md` and `DATA_AND_CODE_LICENSING.md` before redistributing source data.

A separate 30-row literature-derived comparative table is stored under `Dataset/Published_Comparative_Data/`. It is distinct from the primary PDMS measurements; values and citations should be checked against the original articles before reuse.

## Setup

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
python -m pytest -q tests
```

Run the Streamlit explorer with:

```bash
streamlit run app.py
```

## Repository upload status

This repository is being populated in stages. At present it contains the README, the pipeline entry-point file (main.py), dependency list (requirements.txt), the 30-row supplementary literature CSV, and provenance/licensing/upload notes. The full src modules, tests, application, result figures/tables and primary original/processed measurement directories from the supplied project ZIP have **not yet all been transferred**. Consequently, main.py is not runnable from this GitHub checkout until those missing project files are uploaded. See GITHUB_UPLOAD_GUIDE.md for the local import steps.

## Main structure

- `Dataset/Original/`: source measurements (read-only inputs)
- `Dataset/Metadata/`: source provenance, checksums, sample mapping
- `Dataset/Processed/`: cleaned data tables
- `Dataset/Electrical_Healing/`: proposed protocol and templates for future experiments; no measured recovery dataset is supplied
- `Dataset/Published_Comparative_Data/`: literature-derived comparison CSV
- `src/`: processing, analysis, statistics, visualisation and modelling modules
- `Results/`: generated tables, figures and reports
- `tests/`: integrity and calculation tests

## Reproducibility

See each module and the metadata/provenance notes for assumptions, data-cleaning decisions and unconfirmed sample labels. Preserve the original data and distinguish it from derived files. No credentials or API keys are required by the documented pipeline.

## Code licence

No separate software licence was supplied with the project archive. Confirm a code licence with all contributors before adding one. The source dataset's licence does not automatically license the project code or third-party content.
