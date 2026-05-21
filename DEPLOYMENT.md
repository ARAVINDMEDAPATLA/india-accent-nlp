# Deployment guide (Git + Google Drive)

Your **code** goes on GitHub. Your **dataset stays on Google Drive** (do not upload audio to Git).

---

## Step 1 — Organize Google Drive (one-time)

Put everything under one folder so the notebook finds files automatically:

```text
Google Drive/
└── MyDrive/
    └── NLP_PROJECT/                    ← project folder name must match
        ├── IndicAccentDb/
        │   ├── IndicAccentDB.zip       (optional, if not extracted)
        │   └── data/
        │       ├── andhra_pradesh/
        │       ├── gujrat/
        │       └── ... (accent folders with .wav files)
        │
        ├── indic_mfcc_features.csv     (optional — if already computed)
        ├── indic_hubert_features.csv   (optional)
        ├── durations.csv               (optional)
        └── f0_subset.csv               (optional)
```

**If your dataset is only at** `MyDrive/IndicAccentDb/` (without `NLP_PROJECT`), that also works — `config.py` checks both locations.

You do **not** need to move the dataset into Git.

---

## Step 2 — Upload code to GitHub (from your PC)

Open PowerShell:

```powershell
cd C:\Users\aravi\Downloads\NLP_Project

git add .
git status
```

**`git status` must show only these (no CSVs, no IndicAccentDb, no .venv):**

- `.gitignore`
- `config.py`
- `NLP_Project.ipynb`
- `requirements.txt`
- `README.md`
- `DEPLOYMENT.md`
- `prepare_portable_project.py` (optional)

```powershell
git commit -m "Indic accent NLP project for Colab deployment with Drive-backed data"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

Create the empty repo on GitHub first (github.com → New repository → do **not** add README if you already have one locally).

---

## Step 3 — Deploy / run from GitHub (Google Colab — recommended)

This is the normal deployment path for a notebook + Drive dataset.

1. Open [Google Colab](https://colab.research.google.com/)
2. **File → Open notebook → GitHub** (or upload `NLP_Project.ipynb`)
3. Or clone in the first cell:

```python
!git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
%cd YOUR_REPO_NAME
```

4. Install dependencies:

```python
!pip install -r requirements.txt
```

5. Run **Phase 0** — it mounts Drive and loads paths from `MyDrive/NLP_PROJECT`
6. Run the rest of the notebook — it uses **your existing Drive data**, no re-download needed

---

## What goes where (summary)

| Item | Google Drive | GitHub |
|------|--------------|--------|
| `IndicAccentDb` audio (~500MB+) | Yes | No |
| Feature CSVs (`indic_mfcc_*.csv`, etc.) | Yes (optional) | No |
| `NLP_Project.ipynb`, `config.py` | Optional backup | Yes |
| `requirements.txt`, `README.md` | No | Yes |
| Trained `.joblib` models | Yes (`MyDrive/models/`) | No (unless tiny) |

---

## If you deploy somewhere other than Colab

Platforms like **Render**, **Railway**, or **Hugging Face Spaces** do not mount your personal Google Drive by default.

Options:

1. **Download dataset at startup** (from Hugging Face — same source as the notebook):

   ```python
   from config import download_dataset, ACCENT_DB, extract_zip_if_needed
   download_dataset(ACCENT_DB)
   extract_zip_if_needed()
   ```

2. **Use Google Drive API** with a service account (advanced — only if you must read your private Drive folder from a server).

3. **Keep deployment on Colab** and share the Colab link + GitHub repo (simplest for coursework).

---

## Checklist before `git push`

- [ ] Dataset is on Drive under `NLP_PROJECT` or `IndicAccentDb`
- [ ] `git status` does not list `.csv`, `.wav`, or `IndicAccentDb/`
- [ ] GitHub repo is created (empty or with license only)
- [ ] Remote URL uses your real username/repo name

---

## After push — share these with reviewers

1. GitHub repo URL (code)
2. Short note: *“Dataset is on my Google Drive; open in Colab and run Phase 0 to mount Drive.”*
3. Optional: public Colab link (Runtime → Share)
