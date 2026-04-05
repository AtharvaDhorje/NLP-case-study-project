# GPU Setup Guide - NVIDIA RTX 5070 (Optional)

## Quick Overview

This project can run on **CPU or GPU**. GPU acceleration is **optional** but recommended for faster training.

---

## ⚡ Setup Options

### Option 1: Run on CPU (Default)
- **No setup required** - everything works out of the box
- Estimated training time: 10-30 minutes
- Great for learning and exploration

### Option 2: Enable GPU Acceleration (Advanced)
- **Estimated speedup:** 10-15x faster than CPU
- **Requires:** Windows Subsystem for Linux (WSL2) + CUDA
- **Setup time:** ~1 hour
- **Best for:** Deep learning research and production

---

## GPU Detection Testing

### Step 1: Test Current GPU Status

```powershell
# Activate your environment first
.\nlp_env\Scripts\Activate.ps1

# Run GPU test
python tests\test_gpu.py
```

This will report:
- ✅ If GPU is detected
- ✅ Which NVIDIA drivers are installed
- ✅ If CUDA/cuDNN are available
- ✅ If TensorFlow can access GPU

---

## If GPU Not Detected: Setup with WSL2 + Linux

### Important Note
TensorFlow >= 2.11 **does NOT** natively support GPU on Windows. WSL2 + Linux is the recommended solution.

### Step 1: Install WSL2

```powershell
# Run PowerShell as Administrator

# Check current WSL version
wsl --list --verbose

# If not installed, install WSL2
wsl --install

# Set default version to 2
wsl --set-default-version 2

# Restart your computer

# Install Ubuntu 22.04
wsl --install -d Ubuntu-22.04
```

### Step 2: Verify GPU in WSL2

```powershell
# From Windows PowerShell
wsl

# Inside WSL2 Ubuntu:
nvidia-smi
```

You should see your RTX 5070 listed.

### Step 3: Install CUDA in WSL2

```bash
# Inside WSL2 Ubuntu terminal

# Update system
sudo apt update && sudo apt upgrade -y

# Install CUDA 12.1 (for RTX 5070)
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/cuda-repo-ubuntu2204-12-1-local_12.1.1-530.30.02-1_amd64.deb
sudo dpkg -i cuda-repo-ubuntu2204-12-1-local_12.1.1-530.30.02-1_amd64.deb
sudo apt-key adv --fetch-keys https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/3bf863cc.pub
sudo apt-get update
sudo apt-get install -y cuda-12-1

# Add to PATH
echo "export PATH=/usr/local/cuda-12.1/bin:\$PATH" >> ~/.bashrc
echo "export LD_LIBRARY_PATH=/usr/local/cuda-12.1/lib64:\$LD_LIBRARY_PATH" >> ~/.bashrc
source ~/.bashrc

# Verify installation
nvcc --version
```

### Step 4: Install cuDNN in WSL2

```bash
# Inside WSL2 Ubuntu
# Download from: https://developer.nvidia.com/cudnn (requires account)

# Extract (example path)
tar -xzvf cudnn-linux-x86_64-9.x.x_cuda12-archive.tar.xz
sudo cp cudnn-linux-x86_64-9.x.x_cuda12-archive/include/cudnn.h /usr/local/cuda-12.1/include/
sudo cp cudnn-linux-x86_64-9.x.x_cuda12-archive/lib/libcudnn* /usr/local/cuda-12.1/lib64/
sudo chmod a+r /usr/local/cuda-12.1/lib64/libcudnn*
```

### Step 5: Setup Python Environment in WSL2

```bash
# Inside WSL2 Ubuntu

# Create project directory
mkdir -p ~/projects/nlp_sentiment
cd ~/projects/nlp_sentiment

# Copy your project files to WSL2
# (From Windows: wsl cp -r /mnt/c/Users/.../NLP\ case\ study\ * ~/projects/nlp_sentiment/)

# Create virtual environment
python3 -m venv nlp_env
source nlp_env/bin/activate

# Install GPU requirements
pip install --upgrade pip
pip install -r config/requirements-gpu.txt

# Verify GPU in TensorFlow
python -c "import tensorflow as tf; print(f'Num GPUs: {len(tf.config.list_physical_devices(\"GPU\"))}')"
```

### Step 6: Run Notebook with GPU

```bash
# In WSL2, activate environment
source ~/projects/nlp_sentiment/nlp_env/bin/activate

# Start Jupyter
jupyter notebook

# Open browser to: http://localhost:8888
# Navigate to: notebook/NLP_CASE_STUDY.ipynb

# First cell will auto-detect GPU and show status
```

**Expected output in first cell:**
```
✅ COMPUTE DEVICE: GPU
Estimated Training Time: ~2-5 minutes (GPU)
✓ GPU DETECTED: NVIDIA RTX 5070
```

---

## Alternative: Windows DirectML (Experimental)

If WSL2 is not suitable, you can try DirectML for partial GPU acceleration:

```powershell
# Activate virtual environment
.\nlp_env\Scripts\Activate.ps1

# Install DirectML version of TensorFlow
pip install tensorflow-directml

# Test
python -c "import tensorflow as tf; print(f'Devices: {tf.config.list_physical_devices()}')"
```

**Note:** DirectML support is experimental and may not be as performant as WSL2+CUDA.

---

## Troubleshooting

### Issue: WSL2 doesn't recognize GPU

**Solution:**
```powershell
# Windows PowerShell (Admin)
wsl --update

# Restart WSL
wsl --shutdown

# Restart computer
```

### Issue: CUDA not found in WSL2

**Solution:**
```bash
# Inside WSL2, verify CUDA installation
which nvcc
ls -la /usr/local/cuda-12.1/

# If not found, re-run installation steps
```

### Issue: TensorFlow still using CPU

**Solution:**
```bash
# Inside WSL2
python -c "import tensorflow as tf; print(tf.sysconfig.get_build_info()['cuda_version'])"

# Should show: 12.1.0 (or similar)
# If empty, GPU support not compiled in
```

### Issue: Out of memory errors during training

**Solution:** Edit notebook cell to reduce batch size:
```python
# In NLP_CASE_STUDY.ipynb, adjust:
BATCH_SIZE = 32  # Try reducing from 64 to 32
```

---

## Performance Expectations

| Setup | Dataset (25K reviews) | Estimated Time |
|-------|-----|-----|
| **CPU** | Complete pipeline | 15-30 minutes |
| **GPU (RTX 5070)** | Complete pipeline | 2-5 minutes |
| **Speedup** | - | **10-15x faster** |

---

## When to Use GPU Setup

**Use GPU if you:**
- ✅ Are doing deep learning research
- ✅ Training on large datasets
- ✅ Running experiments iteratively
- ✅ Want production-ready models

**CPU is fine if you:**
- ✅ Are learning the project
- ✅ Just exploring the code
- ✅ Have limited time to setup
- ✅ Running on a laptop without GPU

---

## Need Help?

See main [README.md](../README.md) for overall project documentation.
