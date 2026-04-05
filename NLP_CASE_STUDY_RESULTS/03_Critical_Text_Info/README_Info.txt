# NLP Sentiment Analysis: Multi-Model Comparison

A comprehensive sentiment analysis project comparing multiple machine learning models on the IMDB dataset, with GPU optimization.

## Project Overview

This project trains and evaluates multiple models for binary sentiment classification on IMDB reviews. Includes GPU acceleration and comprehensive analysis.

### Models Evaluated

**Classical Models:**
- Logistic Regression
- Naive Bayes
- Support Vector Machine

**Deep Learning Models:**
- LSTM
- CNN
- BiLSTM
- CNN-LSTM

## Results Summary

| Model | Accuracy | Training Time (s) |
|-------|----------|-------------------|
| BiLSTM | 0.8486 (84.86%) | 950.07 |
| CNN | 0.8638 (86.38%) | 12.26 |
| CNN-LSTM | 0.8637 (86.37%) | 31.71 |
| LSTM | 0.8634 (86.34%) | 209.08 |
| Logistic Regression | 0.8778 (87.78%) | 0.22 |
| Naive Bayes | 0.8390 (83.90%) | 0.01 |
| SVM | 0.8615 (86.15%) | 0.25 |

**Best Model:** Logistic Regression with 0.8778 accuracy

## Project Structure

```
NLP_CASE_STUDY_RESULTS/
├── trained_models/          # Saved models
├── results_images/          # Visualization outputs (11 PNG files)
├── analysis_results/        # Performance metrics
├── predictions/             # Model predictions
└── text_info/              # Reports & metadata
```

## Key Features

- GPU Acceleration (optimized for 8GB VRAM)
- Model Persistence for future predictions
- Comprehensive Error Analysis
- Professional Visualizations (300 DPI)
- Early Stopping to prevent overfitting

## Performance Metrics

| Metric | Value |
|--------|-------|
| Total Test Samples | 25,000 |
| Best Accuracy | 0.8778 (87.78%) |
| Average Accuracy | 0.8597 |
| Worst Accuracy | 0.8390 |
| Total Training Time | ~1204s |

## Getting Started

### Prerequisites
```bash
pip install tensorflow numpy pandas scikit-learn matplotlib seaborn
```

### Running the Project

1. Open the Jupyter Notebook
2. Execute cells sequentially
3. All results saved automatically

## Visualizations Generated

- Confusion Matrices (All 7 Models)
- ROC Curves Analysis
- Performance Comparison
- Training Curves (Loss and Accuracy)
- Class-wise Performance
- Precision-Recall Trade-off

## Model Details

### Classical Models
- Vectorization: TF-IDF with 5000 features
- Fast inference

### Deep Learning Models
- Word embeddings: 100-dimensional
- Batch size: 64
- GPU accelerated training

## Usage Example

```python
import pickle

# Load a saved model
with open('NLP_CASE_STUDY_RESULTS/trained_models/Classical/Logistic_Regression.pkl', 'rb') as f:
    model = pickle.load(f)
```

## Configuration

Adjust parameters in the notebook:
- BATCH_SIZE: 64 (adjust for GPU memory)
- EPOCHS: 3-10
- MAX_WORDS: 10000 (vocabulary size)

## Results Files

All results automatically saved:
- Trained models (.pkl, .h5 format)
- Performance visualizations
- CSV reports
- JSON metadata
- Text reports

## License

This project uses the publicly available IMDB dataset for educational purposes.

---

Last Updated: 2026-04-05 02:45:36
GPU Used: NVIDIA RTX 5070 (8GB)
Framework: TensorFlow 2.15.0
