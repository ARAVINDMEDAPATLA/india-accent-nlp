"""Convert NLP_Project_copy.ipynb to a portable, Git-ready notebook."""
import json
from pathlib import Path

SRC = Path(r"c:\Users\aravi\Downloads\NLP_Project_copy.ipynb")
ROOT = Path(__file__).resolve().parent
DST = ROOT / "NLP_Project.ipynb"

PHASE0_CELL = """# =====================================================
# PHASE 0: Portable paths (Colab + local) — run first
# =====================================================
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))

from config import (
    BASE_PATH, DATA_DIR, ACCENT_DB, ZIP_PATH, EXTRACT_PATH,
    MFCC_CSV, HUBERT_CSV, DUR_CSV, F0_CSV,
    ACCENT_DB_COLAB_ALT, CONTENT_ACCENT_DB, IN_COLAB,
    resolve_data_dir,
)

base_path = str(BASE_PATH)
mfcc_csv = str(MFCC_CSV)
hubert_csv = str(HUBERT_CSV)
dur_csv = str(DUR_CSV)
f0_csv = str(F0_CSV)
accent_db = str(ACCENT_DB)
data_dir = str(resolve_data_dir())

print("Environment:", "Google Colab" if IN_COLAB else "Local")
print("Base path:", base_path)
print("Data dir:", data_dir)
print("\\nChecking required files...")
for label, f in [
    ("indic_mfcc_features.csv", mfcc_csv),
    ("indic_hubert_features.csv", hubert_csv),
    ("durations.csv", dur_csv),
    ("f0_subset.csv", f0_csv),
]:
    print(f"{label:25} -->", "Found" if Path(f).exists() else "Missing")
"""

PATH_REPLACEMENTS = [
    ('"/content/drive/MyDrive/NLP_PROJECT/IndicAccentDb/IndicAccentDB.zip"', "str(ZIP_PATH)"),
    ('"/content/drive/MyDrive/NLP_PROJECT/IndicAccentDb/data"', "str(DATA_DIR)"),
    ('"/content/drive/MyDrive/NLP_PROJECT/indic_mfcc_features.csv"', "str(MFCC_CSV)"),
    ('"/content/drive/MyDrive/NLP_PROJECT/indic_hubert_features.csv"', "str(HUBERT_CSV)"),
    ('"/content/drive/MyDrive/NLP_PROJECT/mfcc_features.csv"', "str(BASE_PATH / 'mfcc_features.csv')"),
    ('"/content/drive/MyDrive/NLP_PROJECT/durations.csv"', "str(DUR_CSV)"),
    ('"/content/drive/MyDrive/NLP_PROJECT/f0_subset.csv"', "str(F0_CSV)"),
    ('"/content/drive/MyDrive/NLP_PROJECT"', "str(BASE_PATH)"),
    ('"/content/drive/MyDrive/indic_hubert_features.csv"', "str(HUBERT_CSV)"),
    ('"/content/drive/MyDrive/indic_mfcc_features.csv"', "str(MFCC_CSV)"),
    ('"/content/drive/MyDrive/durations.csv"', "str(DUR_CSV)"),
    ('"/content/drive/MyDrive/f0_subset.csv"', "str(F0_CSV)"),
    ('save_path = "/content/drive/MyDrive/indic_mfcc_features.csv"', "save_path = str(MFCC_CSV)"),
    ('"/content/drive/MyDrive/models"', "str(BASE_PATH / 'models')"),
    ('"/content/drive/MyDrive/IndicAccentDb/data/andhra_pradesh/Andhra_speaker (1).wav"',
     "str(resolve_data_dir() / 'andhra_pradesh' / 'Andhra_speaker (1).wav')"),
    ('"/content/drive/MyDrive/IndicAccentDb/data"', "str(resolve_data_dir())"),
    ('"/content/drive/MyDrive/IndicAccentDb"', "str(ACCENT_DB_COLAB_ALT)"),
    ('drive = "/content/drive/MyDrive/NLP_PROJECT"', "drive = str(BASE_PATH)"),
    ('drive = "/content/drive/MyDrive"', "drive = str(BASE_PATH)"),
    ('f"{drive}/indic_mfcc_features.csv"', "str(MFCC_CSV)"),
    ('f"{drive}/indic_hubert_features.csv"', "str(HUBERT_CSV)"),
    ('f"{drive}/durations.csv"', "str(DUR_CSV)"),
    ('f"{drive}/f0_subset.csv"', "str(F0_CSV)"),
]

IMPORT_PREFIX = (
    "from config import BASE_PATH, DATA_DIR, ACCENT_DB, ZIP_PATH, MFCC_CSV, "
    "HUBERT_CSV, DUR_CSV, F0_CSV, ACCENT_DB_COLAB_ALT, IN_COLAB, resolve_data_dir\n\n"
)

CP_REPLACEMENT = """# Copy dataset to /content for faster Colab I/O
from config import ACCENT_DB_COLAB_ALT, CONTENT_ACCENT_DB, IN_COLAB
import shutil
if IN_COLAB and ACCENT_DB_COLAB_ALT.exists() and not CONTENT_ACCENT_DB.exists():
    shutil.copytree(ACCENT_DB_COLAB_ALT, CONTENT_ACCENT_DB)
    print("Copied dataset to", CONTENT_ACCENT_DB)
"""


def needs_config_import(src: str) -> bool:
    tokens = ("str(BASE_PATH)", "str(DATA_DIR)", "str(MFCC_CSV)", "str(HUBERT_CSV)",
              "str(ZIP_PATH)", "str(ACCENT_DB_COLAB_ALT)", "resolve_data_dir()")
    return any(t in src for t in tokens)


def transform_source(src: str, is_phase0: bool) -> str:
    if is_phase0:
        return PHASE0_CELL

    if "!cp -r /content/drive/MyDrive/IndicAccentDb /content/" in src:
        return CP_REPLACEMENT

    out = src
    for old, new in PATH_REPLACEMENTS:
        out = out.replace(old, new)

    out = out.replace(
        "!huggingface-cli download DarshanaS/IndicAccentDb --repo-type dataset --local-dir IndicAccentDb",
        "from config import download_dataset, ACCENT_DB\n"
        "download_dataset(ACCENT_DB)\n"
        "print('Dataset ready at', ACCENT_DB)",
    )
    out = out.replace(
        "!huggingface-cli download DarshanaS/IndicAccentDb --repo-type dataset --local-dir /content/drive/MyDrive/IndicAccentDb",
        "from config import download_dataset, ACCENT_DB_COLAB_ALT\n"
        "download_dataset(ACCENT_DB_COLAB_ALT)\n"
        "print('Dataset ready at', ACCENT_DB_COLAB_ALT)",
    )
    out = out.replace("!huggingface-cli download", "!hf download")

    if "from google.colab import drive" in out:
        lines = [
            ln for ln in out.splitlines(keepends=True)
            if "from google.colab import drive" not in ln and "drive.mount" not in ln
        ]
        out = "".join(lines)

    # Path normalization helper (Colab + local)
    out = out.replace(
        '.str.replace("/content/drive/MyDrive", "/content", regex=False)',
        ".pipe(rewrite_paths)",
    )
    if ".pipe(rewrite_paths)" in out and "rewrite_paths" not in out.split("from config import")[0]:
        out = out.replace(
            "from config import",
            "from config import rewrite_paths,",
            1,
        )

    if '!rm /content/drive/MyDrive/durations.csv' in out:
        out = (
            "from pathlib import Path\n"
            "from config import DUR_CSV\n"
            "Path(DUR_CSV).unlink(missing_ok=True)\n"
            'print("Old cached durations file deleted.")\n'
        )

    if needs_config_import(out) and "from config import" not in out:
        out = IMPORT_PREFIX + out

    return out


def main():
    nb = json.loads(SRC.read_text(encoding="utf-8"))
    phase0_idx = None
    for i, cell in enumerate(nb["cells"]):
        src = "".join(cell.get("source", []))
        if "PHASE 0" in src or "Setup Google Drive Paths" in src:
            phase0_idx = i
            break

    for i, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") != "code":
            continue
        src = "".join(cell.get("source", []))
        cell["source"] = [transform_source(src, i == phase0_idx)]
        cell["outputs"] = []
        cell["execution_count"] = None

    DST.write_text(json.dumps(nb, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"Created {DST} ({DST.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
