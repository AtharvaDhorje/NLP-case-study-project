# Installation Guide - NLP Sentiment Analysis Project

## Quick Start

### 1. Prerequisites
- **Python 3.11+** installed on your system
- **pip** package manager (usually comes with Python)
- **git** (optional, for cloning the repository)
- **Virtual environment tool** (venv, conda, or poetry)

### 2. Clone Repository (Optional)
```bash
git clone https://github.com/yourusername/nlp-sentiment-analysis.git
cd nlp-sentiment-analysis
```

---

## Installation Options

### Option A: Standard Installation (Recommended)

**Step 1: Create Virtual Environment**
```bash
# Windows
python -m venv nlp_env
.\nlp_env\Scripts\activate

# Linux/Mac
python3 -m venv nlp_env
source nlp_env/bin/activate
```

**Step 2: Upgrade pip**
```bash
pip install --upgrade pip
```

**Step 3: Install Dependencies**
```bash
pip install -r requirements.txt
```

**Step 4: Verify Installation**
```bash
python -c "import tensorflow; import torch; import transformers; print('✓ All dependencies installed!')"
```

**Step 5: Run the Notebook**
```bash
jupyter notebook NLP_CASE_STUDY.ipynb
```

---

### Option B: GPU Installation (NVIDIA Only)

**Prerequisites:**
- NVIDIA GPU with compute capability 3.5+
- CUDA 13.2+ installed
- cuDNN 8.8+ installed
- Latest NVIDIA drivers

**Step 1: Create Virtual Environment**
```bash
python -m venv nlp_env_gpu
.\nlp_env_gpu\Scripts\activate
```

**Step 2: Upgrade pip**
```bash
pip install --upgrade pip
```

**Step 3: Install GPU Dependencies**
```bash
pip install -r requirements-gpu.txt
```

**Step 4: Verify GPU Setup**
```bash
python -c "import tensorflow as tf; print('GPUs:', tf.config.list_physical_devices('GPU'))"
```

**Troubleshooting GPU Issues:**
```bash
# Check NVIDIA GPU status
nvidia-smi

# Check TensorFlow GPU detection
python -c "import tensorflow as tf; print(tf.sysconfig.get_build_info()['cuda_version'])"

# Alternative: Use CPU fallback
# Set environment variable: set CUDA_VISIBLE_DEVICES=-1
```

---

### Option C: Minimal Installation (Production)

**For lightweight inference-only deployment:**

```bash
python -m venv nlp_env_minimal
.\nlp_env_minimal\Scripts\activate
pip install --upgrade pip
pip install -r requirements-minimal.txt
```

**Use Case:** API servers, edge deployment, CPU-only machines
**Pros:** ~500 MB vs 3-5 GB, faster startup
**Cons:** No visualization, no development tools

---

### Option D: Development Installation

**For developers and researchers:**

```bash
python -m venv nlp_env_dev
.\nlp_env_dev\Scripts\activate
pip install --upgrade pip
pip install -r requirements-dev.txt
```

**Includes:**
- Testing frameworks (pytest)
- Code quality tools (black, flake8, mypy)
- Jupyter environment
- Documentation generators
- Profiling tools

**Activate pre-commit hooks:**
```bash
pre-commit install
```

---

### Option E: Using setup.py

```bash
# Standard installation
pip install -e .

# With development extras
pip install -e ".[dev]"

# With GPU support
pip install -e ".[gpu]"

# With minimal dependencies
pip install -e ".[minimal]"
```

---

## Installation Using Conda (Alternative)

### Step 1: Create Conda Environment
```bash
conda create -n nlp_sentiment python=3.11
conda activate nlp_sentiment
```

### Step 2: Install Dependencies
```bash
# Install key packages via conda
conda install numpy pandas scipy scikit-learn matplotlib seaborn

# Install remaining via pip
pip install -r requirements.txt
```

### Step 3: For GPU (Conda)
```bash
# Install CUDA and cuDNN via conda
conda install -c conda-forge cudatoolkit=13.2 cudnn=8.8

# Install TensorFlow GPU
conda install tensorflow::tensorflow-gpu
```

---

## Environment Variables Setup (For GPU)

### Windows
```batch
# Set CUDA paths
setx CUDA_HOME "C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v13.2"
setx PATH "%PATH%;%CUDA_HOME%\bin"

# Verify
echo %CUDA_HOME%
nvcc --version
```

### Linux/Mac
```bash
# Add to ~/.bashrc or ~/.zshrc
export CUDA_HOME=/usr/local/cuda
export PATH=$PATH:$CUDA_HOME/bin
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$CUDA_HOME/lib64

# Apply changes
source ~/.bashrc
```

---

## Troubleshooting

### Issue 1: "ModuleNotFoundError: No module named 'tensorflow'"
**Solution:**
```bash
pip install --force-reinstall tensorflow==2.15.0
```

### Issue 2: pip takes too long
**Solution:** Use faster solver
```bash
pip install --use-deprecated=legacy-resolver -r requirements.txt
# or
pip install --no-build-isolation -r requirements.txt
```

### Issue 3: CUDA not detected
**Solution:** Check installation
```bash
# Check NVIDIA driver
nvidia-smi

# Check CUDA
nvcc --version

# Reinstall CUDA support
pip uninstall tensorflow tensorflow-gpu
pip install tensorflow-gpu==2.15.0
```

### Issue 4: Library conflicts
**Solution:** Use fresh environment
```bash
deactivate
rmvirtualenv nlp_env  # or just delete the folder
python -m venv nlp_env
.\nlp_env\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Issue 5: Out of memory errors
**Solution:** Reduce batch size or use GPU
```python
# In NLP_CASE_STUDY.ipynb, modify:
BATCH_SIZE = 32  # Reduce from 64 to 32
EPOCHS = 1       # Reduce from 2 to 1 (for testing)
```

---

## System Requirements

### Minimum
- CPU: Intel i5 / AMD Ryzen 5
- RAM: 8 GB
- Storage: 10 GB
- GPU: Not required (uses CPU, will be slow)

### Recommended
- CPU: Intel i7 / AMD Ryzen 7
- RAM: 16+ GB
- Storage: 20 GB SSD
- GPU: NVIDIA GTX 1060+ with 6GB VRAM

### Optimal
- CPU: Intel i9 / AMD Ryzen 9
- RAM: 32 GB
- Storage: NVMe SSD with 30+ GB
- GPU: NVIDIA RTX 3060+ with 12GB VRAM (or better)

---

## Verification

### Test Classical Models
```python
from sklearn.linear_model import LogisticRegression
import pickle
with open('02_Trained_Models/Classical/Logistic_Regression.pkl', 'rb') as f:
    model = pickle.load(f)
print("✓ Classical model loaded successfully")
```

### Test Deep Learning
```python
from tensorflow.keras.models import load_model
model = load_model('02_Trained_Models/DeepLearning/LSTM_Model.h5')
print("✓ Deep learning model loaded successfully")
```

### Test Transformers
```python
from transformers import pipeline
classifier = pipeline('sentiment-analysis', 
                     model='distilbert-base-uncased-finetuned-sst-2-english')
result = classifier("This is fantastic!")
print("✓ Transformer model loaded successfully")
```

---

## Next Steps

1. **Run the notebook:**
   ```bash
   jupyter notebook NLP_CASE_STUDY.ipynb
   ```

2. **Read the documentation:**
   - `README.md` - Project overview
   - `04_Project_Report/FORMAL_PROJECT_REPORT.md` - Detailed analysis

3. **Explore results:**
   - Check `01_Results_Images/` for visualizations
   - Check `03_Critical_Text_Info/` for metadata

4. **Make predictions:**
   - Load trained models from `02_Trained_Models/`
   - Use sample code in documentation

---

## Maintenance

### Update Dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Check for Vulnerabilities
```bash
pip install safety
safety check
```

### List Installed Packages
```bash
pip list
pip freeze > current-requirements.txt
```

---

## Getting Help

### Documentation
- Project Report: `04_Project_Report/FORMAL_PROJECT_REPORT.md`
- Error Analysis: `03_Critical_Text_Info/ERROR_ANALYSIS_AND_FIX.md`
- This file: `INSTALLATION.md`

### Common Commands
```bash
# Activate environment
.\nlp_env\Scripts\activate   # Windows
source nlp_env/bin/activate # Linux/Mac

# Deactivate environment
deactivate

# List installed packages
pip list

# Check specific package version
pip show tensorflow

# Update all packages
pip install --upgrade pip setuptools wheel
pip install --upgrade -r requirements.txt

# Remove virtual environment
deactivate
rmvirtualenv nlp_env  # or delete folder manually
```

---

**Last Updated:** April 5, 2026
**Python Version:** 3.11+
**Status:** ✅ Verified and tested
