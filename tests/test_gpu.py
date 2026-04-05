#!/usr/bin/env python3
"""
GPU Detection & Test Script for NVIDIA RTX 5070
Run this to verify your GPU setup is working correctly
"""

import sys
import os

print("\n" + "="*80)
print("GPU DETECTION & TEST SCRIPT - NVIDIA RTX 5070")
print("="*80)

# ============================================================================
# 1. Python & OS Info
# ============================================================================
print("\n[1/6] Python & System Information")
print("-" * 80)
print(f"Python Version: {sys.version}")
print(f"Python Executable: {sys.executable}")
print(f"Platform: {sys.platform}")
print(f"OS: {os.name}")

# ============================================================================
# 2. GPU Driver Check
# ============================================================================
print("\n[2/6] NVIDIA GPU Driver Check")
print("-" * 80)
try:
    import subprocess
    result = subprocess.run(["nvidia-smi"], capture_output=True, text=True)
    if result.returncode == 0:
        print("✓ NVIDIA GPU Driver Detected!")
        # Extract key info
        for line in result.stdout.split('\n'):
            if 'Driver Version' in line or 'CUDA Version' in line or 'RTX' in line or 'GPU' in line:
                print(f"  {line.strip()}")
    else:
        print("✗ NVIDIA GPU Driver NOT detected")
        print("  Solution: Install NVIDIA driver from https://www.nvidia.com/Download/driverDetails.aspx/232659")
except FileNotFoundError:
    print("✗ nvidia-smi not found in PATH")
    print("  Solution: Install NVIDIA driver and add to PATH")
except Exception as e:
    print(f"✗ Error checking GPU driver: {e}")

# ============================================================================
# 3. CUDA Check
# ============================================================================
print("\n[3/6] CUDA Toolkit Check")
print("-" * 80)
try:
    result = subprocess.run(["nvcc", "--version"], capture_output=True, text=True)
    if result.returncode == 0:
        print("✓ CUDA Toolkit Detected!")
        print("-" * 80)
        print(result.stdout)
    else:
        print("✗ CUDA Toolkit NOT in PATH")
        print("  Note: On Windows, this may be expected (use WSL2 or DirectML)")
except FileNotFoundError:
    print("⚠ nvcc not found (CUDA not in PATH)")
    print("  Note: GPU support can still work without CUDA in PATH")
except Exception as e:
    print(f"⚠ Error checking CUDA: {e}")

# ============================================================================
# 4. Python Packages Check
# ============================================================================
print("\n[4/6] Python Packages Check")
print("-" * 80)

packages_to_check = [
    ('tensorflow', 'TensorFlow'),
    ('numpy', 'NumPy'),
    ('sklearn', 'scikit-learn'),
    ('pandas', 'Pandas'),
    ('torch', 'PyTorch'),
]

for package_name, display_name in packages_to_check:
    try:
        module = __import__(package_name)
        version = getattr(module, '__version__', 'unknown')
        print(f"✓ {display_name:20} v{version}")
    except ImportError:
        print(f"✗ {display_name:20} NOT INSTALLED")

# ============================================================================
# 5. TensorFlow GPU Detection
# ============================================================================
print("\n[5/6] TensorFlow GPU Detection")
print("-" * 80)

try:
    import tensorflow as tf
    
    print(f"TensorFlow Version: {tf.__version__}")
    print(f"Build with CUDA: {tf.test.is_cuda_available()}")
    
    # List all devices
    all_devices = tf.config.list_physical_devices()
    print(f"\nTotal devices found: {len(all_devices)}")
    for device in all_devices:
        print(f"  • {device}")
    
    # GPU specific
    gpus = tf.config.list_physical_devices('GPU')
    
    if gpus:
        print(f"\n✅ GPU DEVICES DETECTED: {len(gpus)}")
        for i, gpu in enumerate(gpus):
            print(f"   GPU {i}: {gpu}")
        
        # Try GPU computation
        print("\n[Testing GPU Computation]")
        try:
            with tf.device('/GPU:0'):
                a = tf.constant([[1.0, 2.0], [3.0, 4.0]])
                b = tf.constant([[1.0, 2.0], [0.0, 1.0]])
                c = tf.matmul(a, b)
            print("✅ GPU COMPUTATION SUCCESSFUL!")
            print(f"   Result:\n{c}\n")
            print("✓ Your GPU is ready for training!")
            
        except Exception as e:
            print(f"✗ GPU computation failed: {e}")
            print("  Try enabling memory growth...")
            try:
                for gpu in gpus:
                    tf.config.experimental.set_memory_growth(gpu, True)
                print("✓ Memory growth enabled - try again in notebook")
            except Exception as e2:
                print(f"  Error: {e2}")
    else:
        print("\n✗ NO GPU DEVICES DETECTED")
        print("\nPossible causes:")
        print("  1. NVIDIA drivers not installed")
        print("  2. CUDA/cuDNN not installed")
        print("  3. TensorFlow CPU-only version installed")
        print("  4. Windows native (>= TF 2.11 needs WSL2)")
        print("\nSolutions:")
        print("  • Option A: WSL2 + Linux CUDA (Recommended)")
        print("           See GPU_SETUP_GUIDE.md for details")
        print("  • Option B: TensorFlow-DirectML")
        print("           pip uninstall tensorflow")
        print("           pip install tensorflow-directml")
        print("  • Option C: Continue with CPU")
        
except ImportError:
    print("✗ TensorFlow not installed!")
    print("  Install with: pip install tensorflow")
except Exception as e:
    print(f"✗ Error with TensorFlow: {e}")

# ============================================================================
# 6. Recommendations
# ============================================================================
print("\n[6/6] Recommendations")
print("-" * 80)

try:
    import tensorflow as tf
    gpus = tf.config.list_physical_devices('GPU')
    
    if gpus:
        print("✅ GPU Setup: READY FOR TRAINING")
        print("\nOptimal settings for RTX 5070 (8GB VRAM):")
        print("  • BATCH_SIZE: 64")
        print("  • EPOCHS: 3-5")
        print("  • MAX_TOKENS: 200")
        print("  • Memory Growth: Enabled")
        print("\nYour notebook will automatically use these settings!")
        
    else:
        print("⚠️ GPU Setup: NOT READY")
        print("\nChoose one of these options:")
        print("\n1. For BEST Performance (Recommended):")
        print("   Install WSL2 + CUDA 12.1")
        print("   Expected speedup: 10-15x faster than CPU")
        print("   See: GPU_SETUP_GUIDE.md (Option 1)")
        
        print("\n2. For Easier Windows Setup:")
        print("   - pip uninstall tensorflow")
        print("   - pip install tensorflow-directml")
        print("   Expected speedup: 3-5x faster than CPU")
        print("   See: GPU_SETUP_GUIDE.md (Option 2)")
        
        print("\n3. Continue with CPU (Slowest):")
        print("   No setup needed, but training will be slow")
        
except:
    pass

print("\n" + "="*80)
print("\nFor detailed instructions, see: GPU_SETUP_GUIDE.md")
print("="*80 + "\n")
