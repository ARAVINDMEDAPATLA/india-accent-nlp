# Indic Accent Classification (NLP Project)

Multimodal NLP pipeline for **Indian English accent recognition** using the [IndicAccentDb](https://huggingface.co/datasets/DarshanaS/IndicAccentDb) dataset.

Extracts **MFCC** and **HuBERT** features, trains classifiers (Random Forest / SVM), and compares **word-level vs sentence-level** performance.

---

## Features

- MFCC feature extraction (librosa)
- HuBERT embedding extraction (transformers)
- Accent classification with scikit-learn
- Duration and F0 analysis
- Model comparison (MFCC vs HuBERT vs fusion-style analysis)
- Portable paths: **Google Colab + local PC**

---

## Requirements

| Item | Details |
|------|---------|
| Python | 3.10 or newer |
| RAM | 8 GB+ recommended |
| GPU | Optional (recommended for HuBERT on Colab) |
| Internet | Required for first run (HuBERT weights + dataset if not on Drive) |
| Disk | ~2–5 GB for audio + feature files |

---

## Project structure

```text
NLP_Project/
├── NLP_Project.ipynb      # Main notebook — run cells in order
├── config.py              # Paths for Colab / local / Drive
├── requirements.txt       # Python dependencies
├── README.md
├── DEPLOYMENT.md          # Detailed Git + Drive deployment guide
├── .gitignore
└── IndicAccentDb/         # NOT in Git — keep on Google Drive or download locally
    └── data/
        ├── andhra_pradesh/
        ├── gujrat/
        ├── karnataka/
        └── ...
```

---

## Data privacy (you vs teammates)

| Who | Where data lives | Share Drive? |
|-----|------------------|--------------|
| **You** | Your Google Drive (`NLP_PROJECT/`) | No — keep private |
| **Friends / teammates** | They download their own copy | **Never needed** |

Friends **do not** access your Drive. They clone GitHub and download [IndicAccentDb from Hugging Face](https://huggingface.co/datasets/DarshanaS/IndicAccentDb) on their laptop. No project code changes are required for this.

**You only need to:** push code to Git (not CSVs/audio) and **do not** share your Drive folder.

---

## Google Drive layout (for you only — not in Git)

Keep **your** copy on **Google Drive** when you run on Colab. Teammates skip this section.

```text
My Drive/
└── NLP_PROJECT/
    ├── IndicAccentDb/
    │   └── data/
    │       ├── andhra_pradesh/   (*.wav)
    │       ├── gujrat/
    │       └── ...
    ├── indic_mfcc_features.csv      (optional — if already generated)
    ├── indic_hubert_features.csv    (optional)
    ├── durations.csv                (optional)
    └── f0_subset.csv                (optional)
```

Also supported: `My Drive/IndicAccentDb/` (without `NLP_PROJECT` folder).

---

## Quick start — Google Colab (recommended)

1. Clone this repository in Colab:

```python
!git clone https://github.com/ARAVINDMEDAPATLA/india-accent-nlp.git
%cd YOUR_REPO
!pip install -r requirements.txt -q
```

2. Open `NLP_Project.ipynb` (or run from the cloned folder).

3. Run **Phase 0** (first setup cell) — mounts Google Drive and checks files.

4. Run remaining cells in order — uses **your** existing Drive data (private; not shared via Git).

---

## For teammates — run on their laptop (no Drive access)

```powershell
git clone https://github.com/ARAVINDMEDAPATLA/india-accent-nlp.git
cd YOUR_REPO
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
hf download DarshanaS/IndicAccentDb --repo-type dataset --local-dir IndicAccentDb
jupyter notebook NLP_Project.ipynb
```

1. Run **Phase 0**  
2. Run all cells in order  

Each person has their own dataset folder under `IndicAccentDb/` — nothing is pulled from the repo owner's Drive.

---

## Quick start — Local (Windows)

```powershell
git clone https://github.com/ARAVINDMEDAPATLA/india-accent-nlp.git
cd YOUR_REPO

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

jupyter notebook NLP_Project.ipynb
```

1. Run **Phase 0**.
2. Download the dataset (if not already local):

```python
from config import download_dataset, ACCENT_DB, extract_zip_if_needed
download_dataset(ACCENT_DB)
extract_zip_if_needed()
```

Or:

```bash
hf download DarshanaS/IndicAccentDb --repo-type dataset --local-dir IndicAccentDb
```

3. Run all notebook cells in order.

---

## Deployment (GitHub + Google Drive)

| Store on **GitHub** | Store on **Google Drive** |
|---------------------|---------------------------|
| `NLP_Project.ipynb`, `config.py` | `IndicAccentDb/` (audio) |
| `requirements.txt`, `README.md` | Feature CSVs (optional) |
| `.gitignore` | Trained models in `MyDrive/models/` (optional) |

**Do not commit** audio, CSVs, or `.venv/` to Git.

### Push to GitHub

```powershell
cd NLP_Project
git add .
git status          # confirm: no .csv, .wav, IndicAccentDb/
git commit -m "Indic accent NLP project with Drive-backed deployment"
git branch -M main
git remote add origin https://github.com/ARAVINDMEDAPATLA/india-accent-nlp.git
git push -u origin main
```

### Run after deployment

1. Open notebook in **Colab**
2. Clone repo → `pip install -r requirements.txt`
3. Run **Phase 0** → Drive mounts → data loads from `MyDrive/NLP_PROJECT`

More detail: [DEPLOYMENT.md](DEPLOYMENT.md)

---

## Notebook workflow

| Phase | Description |
|-------|-------------|
| 0 | Setup paths, mount Drive, verify CSVs |
| 1–2 | Dataset extract / explore IndicAccentDb |
| 3–4 | MFCC feature extraction |
| 5+ | HuBERT embeddings, training, evaluation |
| 5A | Word-level vs sentence-level analysis |
| Final | Model comparison plots and reports |

Always run **Phase 0** first in a new session.

---

## Dataset

- **Name:** IndicAccentDb  
- **Source:** [Hugging Face — DarshanaS/IndicAccentDb](https://huggingface.co/datasets/DarshanaS/IndicAccentDb)  
- **Accents:** Andhra Pradesh, Gujarat, Jharkhand, Karnataka, Kerala, Tamil Nadu (folder names may vary slightly)

---

## Dependencies

Install via:

```bash
pip install -r requirements.txt
```

Main libraries: `torch`, `transformers`, `librosa`, `soundfile`, `pandas`, `scikit-learn`, `matplotlib`, `huggingface_hub`.

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `No .wav files found` | Check Drive path: `NLP_PROJECT/IndicAccentDb/data/` |
| CSV not found | Re-run feature extraction cells, or copy CSVs into `NLP_PROJECT/` on Drive |
| HuBERT slow / OOM | Use Colab GPU runtime (Runtime → Change runtime type → GPU) |
| Path errors after clone | Run Phase 0 again; paths are set in `config.py` |
| `git add` shows large files | Ensure `.gitignore` is present; do not force-add CSVs/audio |

---

## License & attribution

- Dataset: follow [IndicAccentDb](https://huggingface.co/datasets/DarshanaS/IndicAccentDb) terms on Hugging Face.
- Code: add your license when publishing the repo (e.g. MIT).

---

## Author

Your Name — IIIT / NLP Project

Repository: [ARAVINDMEDAPATLA/india-accent-nlp](https://github.com/ARAVINDMEDAPATLA/india-accent-nlp)
