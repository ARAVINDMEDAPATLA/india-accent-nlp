"""
Portable paths for NLP_Project (Google Colab or local machine).
Import this module or run Phase 0 in the notebook first.
"""
from __future__ import annotations

import os
import shutil
from pathlib import Path

IN_COLAB = Path("/content").exists()

# Project root: folder that contains this config.py
BASE_PATH = Path(__file__).resolve().parent

if IN_COLAB:
    try:
        from google.colab import drive  # type: ignore

        drive.mount("/content/drive", force_remount=False)
    except Exception as exc:
        print(f"[warn] Could not mount Drive: {exc}")
    BASE_PATH = Path("/content/drive/MyDrive/NLP_PROJECT")

BASE_PATH.mkdir(parents=True, exist_ok=True)

# Dataset layout
ACCENT_DB = BASE_PATH / "IndicAccentDb"
DATA_DIR = ACCENT_DB / "data"
ZIP_PATH = ACCENT_DB / "IndicAccentDB.zip"
EXTRACT_PATH = DATA_DIR

# Colab sometimes stores dataset directly under MyDrive (without NLP_PROJECT)
ACCENT_DB_COLAB_ALT = Path("/content/drive/MyDrive/IndicAccentDb")
CONTENT_ACCENT_DB = Path("/content/IndicAccentDb") if IN_COLAB else ACCENT_DB

# Feature / metadata CSVs
MFCC_CSV = BASE_PATH / "indic_mfcc_features.csv"
HUBERT_CSV = BASE_PATH / "indic_hubert_features.csv"
DUR_CSV = BASE_PATH / "durations.csv"
F0_CSV = BASE_PATH / "f0_subset.csv"
MFCC_SIMPLE_CSV = BASE_PATH / "mfcc_features.csv"


def resolve_data_dir() -> Path:
    """Return folder that contains accent subfolders (andhra_pradesh, etc.)."""
    candidates = [
        DATA_DIR,
        ACCENT_DB / "data",
        ACCENT_DB_COLAB_ALT / "data",
        CONTENT_ACCENT_DB / "data",
        BASE_PATH / "IndicAccentDb" / "data",
        Path.cwd() / "IndicAccentDb" / "data",
    ]
    for path in candidates:
        if path.is_dir() and any(path.iterdir()):
            return path
    return DATA_DIR


def download_dataset(local_dir: Path | None = None) -> Path:
    """Download IndicAccentDb from Hugging Face into local_dir."""
    target = local_dir or ACCENT_DB
    target.mkdir(parents=True, exist_ok=True)
    try:
        from huggingface_hub import snapshot_download

        snapshot_download(
            repo_id="DarshanaS/IndicAccentDb",
            repo_type="dataset",
            local_dir=str(target),
        )
    except Exception as exc:
        raise RuntimeError(
            "Failed to download IndicAccentDb. Check internet and: pip install huggingface_hub"
        ) from exc
    return target


def extract_zip_if_needed() -> None:
    """Extract IndicAccentDB.zip if data folder is missing."""
    if DATA_DIR.is_dir() and any(DATA_DIR.iterdir()):
        return
    if not ZIP_PATH.is_file():
        return
    import zipfile

    print("Extracting IndicAccentDB.zip (2-3 minutes)...")
    with zipfile.ZipFile(ZIP_PATH, "r") as zf:
        zf.extractall(ACCENT_DB)
    print("Extraction complete.")


def rewrite_paths(series):
    """Normalize audio paths saved on Colab when running locally (or after /content copy)."""
    import pandas as pd

    s = series.astype(str).str.strip()
    if IN_COLAB:
        return s.str.replace("/content/drive/MyDrive", "/content", regex=False)
    root = str(BASE_PATH)
    data = str(resolve_data_dir())
    return (
        s.str.replace("/content/drive/MyDrive/NLP_PROJECT", root, regex=False)
        .str.replace("/content/drive/MyDrive", root, regex=False)
        .str.replace("/content/IndicAccentDb", str(ACCENT_DB), regex=False)
        .str.replace("/content/", root + "/", regex=False)
    )


def find_csv(path: Path) -> Path:
    """Return path if it exists, else check legacy Colab MyDrive root."""
    if path.is_file():
        return path
    if IN_COLAB:
        legacy = Path("/content/drive/MyDrive") / path.name
        if legacy.is_file():
            return legacy
    return path


def copy_colab_dataset_to_content() -> None:
    """Copy dataset to /content for faster I/O on Colab."""
    if not IN_COLAB:
        return
    src = ACCENT_DB_COLAB_ALT if ACCENT_DB_COLAB_ALT.is_dir() else ACCENT_DB
    if not src.is_dir():
        return
    if CONTENT_ACCENT_DB.is_dir():
        return
    print(f"Copying {src} -> {CONTENT_ACCENT_DB} ...")
    shutil.copytree(src, CONTENT_ACCENT_DB)
