# HDPM

Quantitative research conducted under **Vanderholt Magna Research**.

## Repository Structure
- `data/`: Local datasets (not tracked by Git; synced with Google Drive via `rclone`)
- `notebooks/`: Numbered exploratory notebooks
- `src/`: Modular source code and utilities (including `data_sync.py`)
- `paper/`: Working paper source (LaTeX) and compiled PDF
- `tests/`: Unit tests

## Data Synchronization
``powershell
# Pull processed datasets from Google Drive
python src/data_sync.py pull processed

# Push processed datasets to Google Drive
python src/data_sync.py push processed

