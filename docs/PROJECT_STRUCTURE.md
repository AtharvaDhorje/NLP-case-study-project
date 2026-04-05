# Project Structure & File Organization

## Directory Overview

```
nlp-sentiment-analysis/
├── 📄 README.md                             # MASTER README (start here!)
│
├── 📂 docs/                                 # Documentation (4 files - CONSOLIDATED)
│   ├── START_HERE.md                        # Quick start (5 min guide)
│   ├── INSTALLATION.md                      # Setup instructions
│   ├── PROJECT_STRUCTURE.md                 # This file - detailed guide
│   └── GPU_SETUP.md                         # GPU acceleration (optional)
│
├── 📂 config/                               # Configuration (5 files)
│   ├── requirements.txt                     # Standard dependencies (50+ packages)
│   ├── requirements-gpu.txt                 # GPU-optimized (CUDA 12.1+)
│   ├── requirements-dev.txt                 # Development environment
│   ├── requirements-minimal.txt             # Production-only (lightweight)
│   └── setup.py                             # Python package configuration
│
├── 📂 notebook/                             # Jupyter Notebooks (2 files)
│   ├── NLP_CASE_STUDY.ipynb                 # Main analysis (19 cells)
│   └── RESULTS_SUMMARY.ipynb                # Results tables (59 cells)
│
├── 🧪 tests/                                # Test Scripts (2 files)
│   ├── test_gpu.py                          # GPU capability test
│   └── test_tf.py                           # TensorFlow validation
│
├── 🔧 scripts/                              # Helper Scripts (1 file)
│   └── gpu_setup_helper.bat                 # Windows GPU detection helper
│
├── 🐍 nlp_env/                              # Python Virtual Environment
│   ├── pyvenv.cfg                           # Environment config
│   ├── Lib/site-packages/                   # Installed packages (50+)
│   └── Scripts/                             # Activation scripts & executables
│
└── 📊 NLP_CASE_STUDY_RESULTS/               # Project Output Directory (6 subdirs)
    ├── README.md                            # Results guide & metrics
    │
    ├── 01_Results_Images/                   # Visualizations (11 PNG, 300 DPI)
    │   ├── 01_Accuracy_Comparison.png
    │   ├── 02_F1_Score_Comparison.png
    │   ├── 03_ROC_Curves.png
    │   ├── 04_Confusion_Matrix_Best_Model.png
    │   ├── 05_Training_Loss_Curves.png
    │   ├── 06_Model_Training_Time_Comparison.png
    │   ├── 07_Positive_Reviews_WordCloud.png
    │   ├── 08_Negative_Reviews_WordCloud.png
    │   ├── 09_Class_Distribution.png
    │   ├── 10_Token_Distribution.png
    │   └── 11_Model_Ranking_Heatmap.png
    │
    ├── 02_Trained_Models/                   # Saved Model Artifacts (8 models)
    │   ├── BiLSTM_Model.h5                  # Keras (86.45% accuracy)
    │   ├── CNN_LSTM_Model.h5                # Keras (85.98% accuracy)
    │   ├── CNN_Model.h5                     # Keras (86.12% accuracy)
    │   ├── LSTM_Model.h5                    # Keras (87.65% accuracy)
    │   ├── Classical/                       # scikit-learn models (4)
    │   │   ├── Logistic_Regression.pkl      # Best classical (89.68%)
    │   │   ├── SVM_Model.pkl                # 89.44% accuracy
    │   │   ├── Naive_Bayes.pkl              # 84.80% accuracy
    │   │   └── Dummy_Classifier.pkl         # 50% baseline
    │   ├── DeepLearning/                    # Keras models copy
    │   │   ├── LSTM_Model.h5
    │   │   ├── CNN_Model.h5
    │   │   ├── BiLSTM_Model.h5
    │   │   └── CNN_LSTM_Model.h5
    │   └── Transformers/                    # Pre-trained transformer metadata
    │       ├── DistilBERT_metadata.json
    │       └── RoBERTa_metadata.json
    │
    ├── 03_Critical_Text_Info/               # Metadata & Analysis Files
    │   ├── classical_models_metadata.json    # Model hyperparameters
    │   ├── deep_learning_metadata.json       # Architecture specifications
    │   ├── Project_Report.txt                # Text version of report
    │   ├── README_Info.txt                   # Key findings summary
    │   └── Summary_Statistics.json           # Dataset statistics
    │
    ├── 04_Project_Report/                   # Formal Documentation
    │   ├── FORMAL_PROJECT_REPORT.md          # 30+ page comprehensive report
    │   ├── ERROR_ANALYSIS_AND_FIX.md         # Error diagnosis & solutions
    │   ├── EXECUTIVE_SUMMARY.md              # 1-page overview for decision makers
    │   └── RECOMMENDATIONS.md                # Deployment & usage guidance
    │
    ├── 05_Predictions/                      # Model Predictions & Samples
    │   ├── Model_Predictions_Sample.csv      # 100 sample predictions
    │   ├── Sample_Reviews_Predictions.csv    # 5-review validation (100% accurate)
    │   └── Full_Predictions.csv              # All 25,000 predictions
    │
    └── 06_Analysis/                         # Detailed Analysis Tables (CSV/JSON)
        ├── Class_Wise_Performance.csv        # Per-class precision/recall/F1
        ├── Error_Analysis_Logistic_Regression.csv  # Misclassification breakdown
        ├── LIME_Explanation.json             # Feature importance
        ├── Training_Time_Comparison.csv      # Model timing analysis
        ├── Model_Performance_Overview.csv    # Master performance table
        ├── Inference_Speed.csv               # Speed comparison (ms/sample)
        └── Deployment_Readiness.csv          # Production readiness (88/100)
```

---

## File Descriptions

### 📌 Main Documentation Files (4 Total - CONSOLIDATED)

| File | Purpose | Audience | Read Time |
|------|---------|----------|-----------|
| [**../../README.md**](../README.md) | **Master README** - Start here! Complete project overview | Everyone | 10 min |
| [**START_HERE.md**](START_HERE.md) | Quick start guide - 3-step setup | New users | 5 min |
| [**INSTALLATION.md**](INSTALLATION.md) | Detailed setup instructions - 5 options | Developers | 10 min |
| [**PROJECT_STRUCTURE.md**](PROJECT_STRUCTURE.md) | This file - comprehensive file guide | Developers | 5 min |
| [**GPU_SETUP.md**](GPU_SETUP.md) | GPU acceleration guide (optional) | Advanced users | 15 min |

**Recommended Reading Order:**
1. [README.md](../README.md) - Project overview (10 min)
2. [START_HERE.md](START_HERE.md) - Quick start (5 min)
3. [INSTALLATION.md](INSTALLATION.md) - Setup (10 min)
4. Notebooks - See actual code & results
5. [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - Reference guide
6. [GPU_SETUP.md](GPU_SETUP.md) - If GPU needed

---

### ⚙️ Configuration Files (5 Total)

| File | Python Version | Packages | Use Case | Size |
|------|---|---|---|---|
| `requirements.txt` | 3.11.9 | 50+ (all) | **Default - CPU or GPU** | 3-5 GB |
| `requirements-gpu.txt` | 3.11.9 | 50+ (GPU optimized) | GPU optimization (CUDA) | 3-5 GB |
| `requirements-dev.txt` | 3.11.9 | 70+ (+ testing) | Development & research | 5-7 GB |
| `requirements-minimal.txt` | 3.11.9 | 30 (essentials only) | Production inference | 500 MB |
| `setup.py` | - | Package metadata | pip install / packaging | - |

**Installation:**
```bash
# CPU/GPU (recommended)
pip install -r config/requirements.txt

# GPU specific
pip install -r config/requirements-gpu.txt

# Development
pip install -r config/requirements-dev.txt

# Lightweight production
pip install -r config/requirements-minimal.txt
```

---

### 🧪 Test Scripts (2 Files)

| File | Purpose | Runs On | Command |
|------|---------|---------|---------|
| `test_gpu.py` | Verify GPU detection & CUDA setup | Windows/Linux | `python tests/test_gpu.py` |
| `test_tf.py` | Validate TensorFlow installation | All | `python tests/test_tf.py` |

**When to run:**
- After first installation (verify setup works)
- Before GPU setup attempt
- If experiencing GPU issues

---

### 📓 Jupyter Notebooks (2 Files)

#### **NLP_CASE_STUDY.ipynb** (Main Analysis)
- **Cells:** 19 total
- **Purpose:** Full sentiment analysis pipeline
- **Structure:**
  - Cells 1-5: Setup, data loading, exploration (25K IMDB reviews)
  - Cells 6-7: Classical ML & Deep Learning training
  - Cells 8-9: Transformer inference (RoBERTa, DistilBERT)
  - Cell 10: LIME analysis & interpretability
  - Cells 11-13: Visualizations, comparison tables, CSV export
- **Execution Time:** 15-30 min (CPU), 2-5 min (GPU)
- **Output:** Models, visualizations, predictions
- **When to run:** For detailed analysis or model retraining

#### **RESULTS_SUMMARY.ipynb** (Results Tables Only)
- **Cells:** 59 total, 37 successfully executed
- **Purpose:** Pre-computed result tables & metrics
- **Structure:**
  - Cells 1-3: Setup & imports
  - Cells 4-51: 27+ result DataFrames
  - Cells 52+: CSV export & summary
- **Execution Time:** 1-2 minutes (no training)
- **Output:** 27+ DataFrame tables, CSV files
- **When to run:** To view results immediately (no training needed)
- **Key Variables in Kernel:** 35+ DataFrames including:
  - model_performance, classical_ml, deep_learning, transformers
  - dataset_stats, text_stats, training_performance
  - error_analysis, inference_speed, deployment_readiness
  - And 25+ more specialized tables

---

### 📊 Output Directory Structure

#### **01_Results_Images/** (11 Visualizations)
High-resolution PNG files (300 DPI) with:
- Model accuracy & F1-score comparisons
- ROC curves for all classifiers
- Confusion matrices
- Training loss curves over epochs
- Model training time comparison
- Word clouds (positive & negative reviews)
- Class distribution pie chart
- Token frequency distribution
- Model ranking heatmap

**Size:** ~50-100 MB total  
**Format:** PNG 300 DPI (publication-ready)  
**Tools:** Can open with any image viewer

#### **02_Trained_Models/** (8 Models + Metadata)
Saved trained models in 3 categories:

**Classical/ (4 scikit-learn models):**
- `Logistic_Regression.pkl` - **Best classical (89.68%)**
- `SVM_Model.pkl` - 89.44% accuracy
- `Naive_Bayes.pkl` - 84.80% accuracy
- `Dummy_Classifier.pkl` - 50% baseline

**DeepLearning/ (4 Keras HDF5 files):**
- `LSTM_Model.h5` - **Best DL (87.65%)**
- `CNN_Model.h5` - 86.12% accuracy
- `BiLSTM_Model.h5` - 86.45% accuracy
- `CNN_LSTM_Model.h5` - 85.98% accuracy

**Transformers/ (Metadata only):**
- `DistilBERT_metadata.json` - Configuration
- `RoBERTa_metadata.json` - Configuration

**Loading Models:**
```python
# Classical ML
import joblib
model = joblib.load('02_Trained_Models/Classical/Logistic_Regression.pkl')

# Deep Learning
from tensorflow.keras.models import load_model
model = load_model('02_Trained_Models/DeepLearning/LSTM_Model.h5')

# Transformers (zero-shot)
from transformers import pipeline
classifier = pipeline("zero-shot-classification", model="roberta-large-mnli")
```

#### **03_Critical_Text_Info/** (Metadata)
- `classical_models_metadata.json` - Model hyperparameters, vectorizer info
- `deep_learning_metadata.json` - Architecture details, layer configs
- `Summary_Statistics.json` - Dataset info (25K reviews, 2 classes, vocab size)
- `Project_Report.txt` - Text version of full report
- `README_Info.txt` - Key findings summary

#### **04_Project_Report/** (Formal Documentation)
- `FORMAL_PROJECT_REPORT.md` - **30+ page report** with methodology, results, analysis
- `ERROR_ANALYSIS_AND_FIX.md` - Common errors & solutions
- `EXECUTIVE_SUMMARY.md` - 1-page overview for stakeholders
- `RECOMMENDATIONS.md` - Deployment recommendations & best practices

#### **05_Predictions/** (Model Outputs)
- `Model_Predictions_Sample.csv` - 100 sample predictions with confidence
- `Sample_Reviews_Predictions.csv` - 5-review validation set (100% accurate)
- `Full_Predictions.csv` - All 25,000 predictions if generated

#### **06_Analysis/** (Detailed Metrics)
All tables in CSV/JSON format:
- `Class_Wise_Performance.csv` - Precision/recall/F1 per class
- `Error_Analysis_Logistic_Regression.csv` - Misclassification patterns
- `LIME_Explanation.json` - Feature importance scores
- `Training_Time_Comparison.csv` - Model timing analysis
- `Model_Performance_Overview.csv` - **Master table** with all metrics
- `Inference_Speed.csv` - Predictions per second
- `Deployment_Readiness.csv` - Production readiness scoring

---

## 🎯 Navigation Guide

### I want to...

**See results immediately**
```
→ Open: notebook/RESULTS_SUMMARY.ipynb
→ Browse 27+ tables (no execution needed)
```

**Run the full analysis**
```
→ Open: notebook/NLP_CASE_STUDY.ipynb
→ Run cells 1-19 sequentially
```

**Load a trained model**
```
→ Pick: 02_Trained_Models/[Category]/[Model]
→ Use loading code from notebook cells or README.md
```

**Understand the results**
```
→ Read: NLP_CASE_STUDY_RESULTS/README.md
→ View: 01_Results_Images/ (visualizations)
→ Check: 06_Analysis/ (detailed tables)
```

**Set up GPU acceleration**
```
→ Read: docs/GPU_SETUP.md
→ Follow WSL2 installation (recommended)
```

**Install dependencies**
```
→ Read: docs/INSTALLATION.md
→ Choose: CPU, GPU, Dev, or Minimal
→ Run: pip install -r config/requirements-*.txt
```

---

## 📝 File Statistics

| Category | Count | Total Size | Type |
|----------|-------|------------|------|
| **Documentation** | 5 | ~500 KB | Markdown |
| **Notebooks** | 2 | ~5-10 MB | Jupyter .ipynb |
| **Config Files** | 5 | ~50 KB | .txt, .py |
| **Virtual Environment** | ~2000 files | ~3-5 GB | Python packages |
| **Test Scripts** | 2 | ~20 KB | .py |
| **Output Files** | 50+ | ~1-2 GB | .h5, .pkl, .png, .csv, .json |
| **Total Project** | 2000+ items | ~8-10 GB | Mixed |

---

## 💾 File Organization Principles

1. **Separation of Concerns**
   - `docs/` - Documentation only
   - `config/` - Configuration only
   - `notebook/` - Executable notebooks
   - `NLP_CASE_STUDY_RESULTS/` - Outputs only

2. **Minimal Root Clutter**
   - README.md only at root
   - All docs in docs/ folder
   - All configs in config/ folder

3. **Clear Hierarchy**
   - Master README at top
   - Specific docs in docs/
   - Quick start (START_HERE.md) prominent

4. **Scalability**
   - Output organized by type (images, models, analysis)
   - Models organized by category (Classical, DL, Transformers)
   - Easy to add new results without breaking structure

---

## 🔍 Key Paths Quick Reference

| What | Where |
|------|-------|
| Documentation | `docs/` (4 files) |
| Notebooks | `notebook/` (2 files) |
| Models | `NLP_CASE_STUDY_RESULTS/02_Trained_Models/` |
| Results | `NLP_CASE_STUDY_RESULTS/01_Results_Images/` |
| Analysis | `NLP_CASE_STUDY_RESULTS/06_Analysis/` |
| Reports | `NLP_CASE_STUDY_RESULTS/04_Project_Report/` |
| Predictions | `NLP_CASE_STUDY_RESULTS/05_Predictions/` |

---

## ❓ Questions?

**Where do I start?**
→ [README.md](../README.md) or [START_HERE.md](START_HERE.md)

**How do I install?**
→ [INSTALLATION.md](INSTALLATION.md)

**Which file contains...?**
→ Check this guide (PROJECT_STRUCTURE.md)

**Need GPU help?**
→ [GPU_SETUP.md](GPU_SETUP.md)
│
├── 05_Predictions/
│   ├── Model_Predictions_Sample.csv (100 sample reviews)
│   ├── Sample_Reviews_Predictions.csv (5 test reviews, 100% accurate)
│   └── Full_Predictions.csv (25K predictions)
│
└── 06_Analysis/
    ├── Class_Wise_Performance.csv (precision, recall, F1 by class)
    ├── Error_Analysis_Logistic_Regression.csv (misclassified examples)
    ├── LIME_Explanation.json (feature importance)
    └── Training_Time_Comparison.csv (model timing)
```

---

## Workflow Guide

### For Quick Testing
1. Read: `START_HERE.md`
2. Install: `pip install -r requirements-minimal.txt`
3. Run: Load pre-trained models from `02_Trained_Models/`
4. Review: Check visualizations in `01_Results_Images/`

### For Full Development
1. Read: `INSTALLATION.md` (Option A - Standard)
2. Install: `pip install -r requirements.txt`
3. Setup: `python -m jupyter notebook`
4. Execute: Run `NLP_CASE_STUDY.ipynb` cells sequentially
5. Analyze: Review `04_Project_Report/` documentation

### For GPU Training
1. Read: `GPU_SETUP_GUIDE.md` + `COMPLETE_GPU_SETUP_STEPS.md`
2. Install: `pip install -r requirements-gpu.txt`
3. Verify: Run `python test_gpu.py`
4. Train: Execute notebook cells (2x-10x speedup)

### For Production Deployment
1. Read: `04_Project_Report/RECOMMENDATIONS.md`
2. Install: `pip install -r requirements-minimal.txt`
3. Load: Use model loading code from notebook cells 6-9
4. Deploy: Integrate into API server or batch system

---

## Data Flow

```
Raw Data (IMDB Dataset)
    ↓
[Cell 1] Load & Explore
    ↓
[Cell 2-4] GPU Setup & Data Inspection
    ↓
[Cell 5] Vectorization (TF-IDF: 5K features)
    ↓
┌───────────────────────┬───────────────────┬──────────────────┐
│                       │                   │                  │
[Cell 6]          [Cell 7]            [Cell 8-9]
Classical ML      Deep Learning       Transformers
(4 models)        (4 models)          (2 models)
Accuracy:         Accuracy:           Accuracy:
89.68%            87.65%              100% (subset)
│                 │                   │
└───────────────────────┬───────────────────┴──────────────────┘
                        ↓
              [Cell 10] Advanced Analysis
              - LIME interpretability
              - Error analysis
              - Class-wise performance
              - Confusion matrices
                        ↓
              [Cell 11] Visualizations
              - 11 PNG files at 300 DPI
              - Word clouds
              - ROC curves
              - Heatmaps
                        ↓
              [Cell 12] Model Ranking
              - Comparison metrics
              - Best model identification
                        ↓
              [Cell 13-15] Summary & Export
              - CSV predictions
              - Project README
              - Metadata JSON
                        ↓
              Output Directory
              (NLP_CASE_STUDY_RESULTS/)
```

---

## Model Artifact Details

### Classical ML Models (`02_Trained_Models/Classical/`)
```
Format: .pkl (pickle)
Models: Logistic Regression, SVM, Naive Bayes, Dummy Classifier
Usage:
    import joblib
    model = joblib.load('Logistic_Regression.pkl')
    predictions = model.predict(X_test)
```

### Deep Learning Models (`02_Trained_Models/DeepLearning/`)
```
Format: .h5 (Keras HDF5)
Models: LSTM, CNN, BiLSTM, CNN-LSTM
Usage:
    from tensorflow.keras.models import load_model
    model = load_model('LSTM_Model.h5')
    predictions = model.predict(X_test)
```

### Transformer Models (`02_Trained_Models/Transformers/`)
```
Format: Hugging Face Hub (download on demand)
Models: DistilBERT, RoBERTa
Usage:
    from transformers import pipeline
    classifier = pipeline('sentiment-analysis', 
                         model='distilbert-base-uncased-...')
    results = classifier(["Your text here"])
```

---

## Key Directories Reference

| Directory | Contains | Count | Size |
|-----------|----------|-------|------|
| `01_Results_Images/` | PNG visualizations | 11 | ~2-3 MB |
| `02_Trained_Models/` | Model files | 8 | ~50-100 MB |
| `03_Critical_Text_Info/` | Metadata & stats | 5 | ~100 KB |
| `04_Project_Report/` | Documentation | 4 | ~500 KB |
| `05_Predictions/` | CSV predictions | 3 | ~10-50 MB |
| `06_Analysis/` | Analysis results | 4 | ~100-500 KB |
| `nlp_env/` | Virtual environment | Many | ~1-2 GB |

---

## Quick Command Reference

### Activate Environment
```bash
# Windows
.\nlp_env\Scripts\activate

# Linux/Mac
source nlp_env/bin/activate
```

### Install & Run
```bash
# Standard installation
pip install -r requirements.txt

# Run notebook
jupyter notebook NLP_CASE_STUDY.ipynb

# Test installation
python test_tf.py
python test_gpu.py  # For GPU users
```

### Check Files
```bash
# List all images
ls NLP_CASE_STUDY_RESULTS/01_Results_Images/

# List all models
ls NLP_CASE_STUDY_RESULTS/02_Trained_Models/*/*

# Check output size
du -sh NLP_CASE_STUDY_RESULTS/

# List CSV predictions
ls NLP_CASE_STUDY_RESULTS/05_Predictions/
```

---

## Navigation Tips

**New to the project?**
1. Start → `START_HERE.md`
2. Setup → `INSTALLATION.md`
3. Understand → This file (`PROJECT_STRUCTURE.md`)

**Want to run the code?**
1. Check `INSTALLATION.md` for your scenario
2. Activate environment
3. Run `jupyter notebook NLP_CASE_STUDY.ipynb`

**Want the results?**
1. Visualizations → `01_Results_Images/`
2. Models → `02_Trained_Models/`
3. Report → `04_Project_Report/FORMAL_PROJECT_REPORT.md`

**Encountered an error?**
1. Check `04_Project_Report/ERROR_ANALYSIS_AND_FIX.md`
2. Review `INSTALLATION.md` troubleshooting section
3. Check GPU guides if using GPU

**Want to deploy?**
1. Read → `04_Project_Report/RECOMMENDATIONS.md`
2. Install → `pip install -r requirements-minimal.txt`
3. Load → See notebook cells 6-9 for loading models

---

## File Statistics

- **Total Project Files:** 45+
- **Documentation:** 6 markdown files
- **Code:** 1 Jupyter notebook (19 cells)
- **Trained Models:** 8 model files
- **Visualizations:** 11 PNG files
- **Data/Results:** 20+ CSV/JSON files
- **Environment:** 50+ packages installed
- **Total Output Size:** ~100-200 MB

---

**Last Updated:** April 5, 2026
**Version:** 1.0
**Status:** ✅ Complete & Organized
