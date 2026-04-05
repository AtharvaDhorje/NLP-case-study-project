@echo off
REM GPU Setup Helper for NLP Sentiment Analysis - Windows
REM This script helps detect and set up GPU support

echo.
echo ============================================================================
echo         GPU DETECTION & SETUP HELPER - NVIDIA RTX 5070
echo ============================================================================
echo.

REM Check if nvidia-smi is available
echo [1/3] Checking NVIDIA GPU drivers...
nvidia-smi >nul 2>&1

if errorlevel 1 (
    echo.
    echo ===========================================
    echo ERROR: NVIDIA drivers not detected!
    echo ===========================================
    echo.
    echo Your RTX 5070 driver is not installed or not in PATH.
    echo.
    echo SOLUTION:
    echo 1. Download latest driver: https://www.nvidia.com/Download/driverDetails.aspx/232659
    echo 2. Install the driver
    echo 3. Restart your computer
    echo 4. Run this script again
    echo.
    pause
    exit /b 1
) else (
    echo ✓ NVIDIA GPU driver detected!
    echo.
    nvidia-smi
    echo.
)

REM Check CUDA
echo [2/3] Checking CUDA installation...
nvcc --version >nul 2>&1

if errorlevel 1 (
    echo.
    echo ⚠ WARNING: CUDA not in PATH
    echo.
    echo For best GPU performance on Windows, use one of these options:
    echo.
    echo OPTION A: Install WSL2 + Linux CUDA (RECOMMENDED)
    echo   - Best performance (10-15x faster than CPU)
    echo   - More stable
    echo   - See GPU_SETUP_GUIDE.md for detailed steps
    echo.
    echo OPTION B: Use TensorFlow-DirectML (Windows native)
    echo   - Easier setup
    echo   - 3-5x faster than CPU
    echo   - Command: pip install tensorflow-directml
    echo.
    echo OPTION C: Continue with CPU
    echo   - No GPU setup needed
    echo   - Much slower for deep learning
    echo.
) else (
    echo ✓ CUDA detected!
    nvcc --version
    echo.
)

REM Check TensorFlow GPU support
echo [3/3] Checking TensorFlow GPU support...
python -c "import tensorflow as tf; gpus = tf.config.list_physical_devices('GPU'); print(f'GPUs available: {len(gpus)}'); [print(f'  - {gpu}') for gpu in gpus]" 2>nul

if errorlevel 1 (
    echo.
    echo ⚠ TensorFlow test failed or not installed
    echo.
    echo SETUP OPTIONS:
    echo.
    echo 1. For WSL2 + Linux (RECOMMENDED):
    echo    - See GPU_SETUP_GUIDE.md section "Option 1"
    echo.
    echo 2. For Windows DirectML (Easier):
    echo    pip uninstall tensorflow -y
    echo    pip install tensorflow-directml
    echo.
    echo 3. For CPU only (slower):
    echo    pip install tensorflow
    echo.
) else (
    echo.
    echo ✓ TensorFlow GPU support detected!
    echo.
    echo You're ready to run the notebook with GPU acceleration!
    echo.
)

echo.
echo ============================================================================
echo NEXT STEPS:
echo ============================================================================
echo.
echo 1. Read GPU_SETUP_GUIDE.md for detailed setup instructions
echo.
echo 2. To verify setup is working:
echo    python test_gpu.py
echo.
echo 3. Run your Jupyter notebook:
echo    jupyter notebook NLP_CASE_STUDY.ipynb
echo.
echo 4. In the notebook, GPU support will be automatically detected
echo    and enabled in the first code cell
echo.
echo ============================================================================
echo.

pause
