"""Central configuration: paths, constants, logging and plotting style.

Every script imports from here, so paths and analysis parameters are defined
in exactly one place.
"""
from __future__ import annotations

import logging
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # headless backend: figures are only written to disk
import matplotlib.pyplot as plt  # noqa: E402

# --------------------------------------------------------------------------- paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_DIR = PROJECT_ROOT / "Dataset"
ORIGINAL_DIR = DATASET_DIR / "Original" / "DATA"      # read-only raw data
PROCESSED_DIR = DATASET_DIR / "Processed"
METADATA_DIR = DATASET_DIR / "Metadata"
RESULTS_DIR = PROJECT_ROOT / "Results"
FIG_DIR = RESULTS_DIR / "Figures"
TABLE_DIR = RESULTS_DIR / "Tables"
REPORT_DIR = RESULTS_DIR / "Reports"
LOG_DIR = PROJECT_ROOT / "logs"

FTIR_DIR = ORIGINAL_DIR / "ftir"
MECH_DIR = ORIGINAL_DIR / "mechanical"
BDS_DIR = ORIGINAL_DIR / "bds"
EBD_FILE = ORIGINAL_DIR / "ebd" / "EBD weibull.xlsx"

MECH_MAP = METADATA_DIR / "mechanical_sample_map.csv"
FTIR_MAP = METADATA_DIR / "ftir_sample_map.csv"
CHECKSUMS = METADATA_DIR / "original_checksums.sha256"

# ------------------------------------------------------------ analysis parameters
FTIR_NORMALISATION_BAND = (1240.0, 1280.0)
FTIR_BASELINE_BAND = (1850.0, 2000.0)
FTIR_ANALYSIS_RANGE = (650.0, 4000.0)
FTIR_REGIONS = {
    "O-H/N-H stretch 3100-3500": (3100.0, 3500.0),
    "C-H stretch 2800-3000": (2800.0, 3000.0),
    "S-H stretch 2500-2600": (2500.0, 2600.0),
    "C=O stretch 1650-1820": (1650.0, 1820.0),
    "N-H bend / C=C 1500-1650": (1500.0, 1650.0),
    "Si-CH3 deformation 1240-1280": (1240.0, 1280.0),
    "Si-O-Si stretch 980-1130": (980.0, 1130.0),
    "Si-C / CH3 rock 750-850": (750.0, 850.0),
}
FTIR_PEAK_PROMINENCE = 0.03
MODULUS_STRAIN_WINDOW = (2.0, 10.0)
FAILURE_DROP_FRACTION = 0.20
GRIP_TRANSIENT_STRAIN = 2.0
ALPHA = 0.05
ROBUST_Z_THRESHOLD = 3.5

CHEM_COLOURS = {"MA": "#2a78d6", "MI": "#eb6834", "APDMS": "#6b6b66"}
KDA_LINESTYLE = {5: "-", 25: "--"}
CONDITION_COLOURS = {
    "pristine": "#8a8a84",
    "healed_24h_RT": "#2a78d6",
    "healed_1h_75C": "#1baf7a",
    "unconfirmed_shwb": "#6250d6",
    "unconfirmed_heat120C15min": "#6250d6",
}
MATERIAL_ORDER = ["MA5", "MI5", "MA25", "MI25"]


def material_style(material: str) -> dict:
    chem, kda = material[:2], int(material[2:])
    return {"color": CHEM_COLOURS[chem], "linestyle": KDA_LINESTYLE[kda]}


INK = "#1f2328"
MUTED = "#5e5d59"
GRID = "#e6e5e0"
SOURCE_NOTE = "Data: Ramah et al., RSC Appl. Polym. 2024  |  Analysis: Self_Healing_Electronics"


def apply_plot_style() -> None:
    plt.rcParams.update({
        "figure.dpi": 110, "figure.facecolor": "white", "savefig.dpi": 300,
        "savefig.bbox": "tight", "savefig.pad_inches": 0.15,
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
        "font.size": 10.5, "text.color": INK, "axes.titlesize": 12.5,
        "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlepad": 10,
        "axes.labelsize": 10.5, "axes.labelcolor": INK, "axes.edgecolor": MUTED,
        "axes.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "axes.axisbelow": True, "grid.color": GRID,
        "grid.linewidth": 0.6, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5,
        "xtick.color": MUTED, "ytick.color": MUTED, "xtick.direction": "out",
        "ytick.direction": "out", "legend.fontsize": 9, "legend.frameon": False,
        "legend.handlelength": 2.2, "lines.linewidth": 1.7, "lines.markersize": 5,
        "errorbar.capsize": 3,
    })


def subtitle(ax, text: str) -> None:
    left = ax.get_title(loc="left") or ax.get_title()
    ax.set_title("")
    ax.set_title(left, loc="left", pad=24)
    ax.text(0, 1.012, text, transform=ax.transAxes, fontsize=9.5, color=MUTED, va="bottom", ha="left")


def label_lines(ax, items, x_pad: float = 0.012, min_gap: float = 0.045) -> None:
    import math
    ax.figure.canvas.draw()
    trans = ax.transData + ax.transAxes.inverted()
    items = [(x, y, t, c) for x, y, t, c in items if math.isfinite(x) and math.isfinite(y)]
    if not items:
        return
    pts = sorted(((min(max(trans.transform((x, y))[1], 0.0), 1.0), t, c) for x, y, t, c in items), key=lambda v: v[0])
    placed = []
    for yf, text, color in pts:
        if placed and yf - placed[-1][0] < min_gap:
            yf = placed[-1][0] + min_gap
        placed.append((yf, text, color))
    over = placed[-1][0] - 0.98 if placed and placed[-1][0] > 0.98 else 0
    for yf, text, color in placed:
        ax.text(1 + x_pad, yf - over, text, transform=ax.transAxes, color=color, fontsize=9.5,
                fontweight="bold", va="center", ha="left", clip_on=False)


def save(fig, name: str, note: bool = True) -> None:
    if note:
        fig.text(0.0, -0.01, SOURCE_NOTE, fontsize=7.5, color="#8a8a84", ha="left", va="top",
                 transform=fig.transFigure)
    out = name if isinstance(name, Path) else FIG_DIR / name
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out)
    plt.close(fig)


def ensure_dirs() -> None:
    for d in (PROCESSED_DIR, FIG_DIR, TABLE_DIR, REPORT_DIR, LOG_DIR,
              PROCESSED_DIR / "ftir", PROCESSED_DIR / "mechanical",
              PROCESSED_DIR / "bds", PROCESSED_DIR / "ebd"):
        d.mkdir(parents=True, exist_ok=True)


def get_logger(name: str) -> logging.Logger:
    ensure_dirs()
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s | %(name)-22s | %(levelname)-7s | %(message)s")
    fh = logging.FileHandler(LOG_DIR / "pipeline.log", encoding="utf-8")
    fh.setFormatter(fmt)
    sh = logging.StreamHandler()
    sh.setFormatter(fmt)
    logger.addHandler(fh)
    logger.addHandler(sh)
    return logger
