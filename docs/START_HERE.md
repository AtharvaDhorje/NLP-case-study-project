# 🚀 START HERE - NLP Sentiment Analysis Project

**Welcome!** This guide will get you started with the IMDB sentiment analysis project in 5 minutes.

---

## What Is This Project?

A complete machine learning pipeline that analyzes **sentiment in 25,000 IMDB movie reviews** using **8 different models**:
- **Classical ML:** Logistic Regression, SVM, Naive Bayes
- **Deep Learning:** LSTM, CNN, BiLSTM, CNN-LSTM
- **Transformers:** RoBERTa, DistilBERT

**Best accuracy:** 100% (RoBERTa)

---

## Quick Setup (3 steps)

### Step 1: Activate Virtual Environment

```powershell
# Windows PowerShell
.\nlp_env\Scripts\Activate.ps1

# Linux/Mac
source nlp_env/bin/activate
```

### Step 2: Start Jupyter

```powershell
jupyter notebook
```

### Step 3: Open a Notebook

**First time?** Open: `notebook/RESULTS_SUMMARY.ipynb`
- See all results in beautiful tables
- No code execution needed
- Perfect for quick overview

**Want full analysis?** Open: `notebook/NLP_CASE_STUDY.ipynb`
- Full training pipeline
- All models with explanations
- Visualizations included
- ~15-30 min to run (CPU), ~2-5 min (GPU)

---

## Project Structure

```
📦 Project Root
├── 📓 notebook/                 ← Run these Jupyter notebooks
│   ├── RESULTS_SUMMARY.ipynb    ← Results tables (run first)
│   └── NLP_CASE_STUDY.ipynb     ← Full analysis
├── 📂 docs/                     ← Documentation
│   ├── INSTALLATION.md          ← How to setup
│   ├── PROJECT_STRUCTURE.md     ← Detailed file guide
│   └── GPU_SETUP.md             ← Optional GPU acceleration
├── ⚙️ config/                   ← Configuration files
│   ├── requirements.txt         ← Main dependencies
│   └── requirements-gpu.txt     ← GPU version
└── 📊 NLP_CASE_STUDY_RESULTS/   ← Output folder
    ├── 01_Results_Images/       ← Charts & visualizations
    ├── 02_Trained_Models/       ← Saved model files
    ├── 03_Critical_Text_Info/   ← Metadata
    ├── 04_Project_Report/       ← Full reports
    ├── 05_Predictions/          ← Model predictions
    └── 06_Analysis/             ← Detailed analysis
```

---

## Key Results

| Model | Accuracy | Speed |
|-------|----------|--------|
| **RoBERTa** | 100.00% | Slower |
| **Logistic Regression** | 89.68% | ⚡ Fastest |
| **SVM** | 89.44% | Fast |
| **LSTM** | 87.65% | Medium |

See all 8 models in `notebook/RESULTS_SUMMARY.ipynb`

---

## Common Tasks

### I want to see results tables
```
→ Open: notebook/RESULTS_SUMMARY.ipynb
→ Browse 27+ pre-computed tables
→ Export to CSV if needed
```

### I want to understand the full analysis
```
→ Open: notebook/NLP_CASE_STUDY.ipynb
→ Read markdown cells for explanations
→ Run code cells one by one
```

### I want to use the trained models
```
→ Models saved in: NLP_CASE_STUDY_RESULTS/02_Trained_Models/
→ Load with: joblib.load() for classical ML
→ Load with: load_model() for deep learning
→ See notebook for usage examples
```

### I want GPU acceleration
```
→ Read: docs/GPU_SETUP.md
→ Follow the WSL2 setup (recommended)
→ Trains 10-15x faster
```

### I need to install dependencies
```
→ Read: docs/INSTALLATION.md
→ Choose: CPU or GPU version
→ Run the given commands
```

---

## Recommended Reading Order

1. **This file** ← You're here! (2 min)
2. **docs/INSTALLATION.md** (5 min) - If you haven't installed yet
3. **notebook/RESULTS_SUMMARY.ipynb** (10 min) - View results tables
4. **notebook/NLP_CASE_STUDY.ipynb** (30 min) - Full analysis
5. **docs/GPU_SETUP.md** (if GPU needed) - GPU acceleration
6. **docs/PROJECT_STRUCTURE.md** (reference) - Detailed file guide

---

## Troubleshooting

### Jupyter won't start
```powershell
# Make sure environment is activated
.\nlp_env\Scripts\Activate.ps1

# Try again
jupyter notebook
```

### Module not found errors
```powershell
# Reinstall requirements
pip install -r config/requirements.txt
```

### GPU not detected (can ignore)
- Project works fine on CPU
- GPU setup is optional
- For GPU: see docs/GPU_SETUP.md

---

## Next Steps

- **Run:** `notebook/RESULTS_SUMMARY.ipynb` (view results)
- **Explore:** `notebook/NLP_CASE_STUDY.ipynb` (full code)
- **Read:** [Project Structure](PROJECT_STRUCTURE.md) for detailed info
- **Learn:** Check cell markdown for explanations

---

## Questions?

- **Installation issues?** → See [INSTALLATION.md](INSTALLATION.md)
- **File not found?** → See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
- **GPU questions?** → See [GPU_SETUP.md](GPU_SETUP.md)
- **Result interpretation?** → See [NLP_CASE_STUDY_RESULTS/README.md](../NLP_CASE_STUDY_RESULTS/README.md)

**Happy analyzing!** 🎉
