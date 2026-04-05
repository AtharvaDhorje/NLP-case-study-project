#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Setup configuration for NLP Sentiment Analysis Project
Binary Sentiment Classification on IMDB Dataset
Multi-Model Comparison: Classical ML, Deep Learning, and Transformers
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="nlp-sentiment-analysis",
    version="1.0.0",
    author="NLP Research Team",
    author_email="research@example.com",
    description="Comprehensive multi-model sentiment analysis on IMDB dataset",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/nlp-sentiment-analysis",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/nlp-sentiment-analysis/issues",
        "Documentation": "https://github.com/yourusername/nlp-sentiment-analysis/wiki",
        "Source Code": "https://github.com/yourusername/nlp-sentiment-analysis",
    },
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Developers",
        "Natural Language :: English",
    ],
    python_requires=">=3.11",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "pytest-cov>=4.1.0",
            "black>=24.1.0",
            "flake8>=7.0.0",
            "mypy>=1.8.0",
            "jupyter>=1.1.1",
            "jupyterlab>=4.5.6",
        ],
        "gpu": [
            "tensorflow-gpu>=2.15.0",
            "torch>=2.0.0+cu118",
        ],
        "minimal": [],  # Uses only core dependencies from requirements.txt
    },
    entry_points={
        "console_scripts": [
            # Add CLI commands here if needed
            # "nlp-predict=sentiment_analysis.cli:predict",
        ],
    },
    keywords=[
        "nlp",
        "sentiment-analysis",
        "bert",
        "lstm",
        "transformer",
        "deep-learning",
        "machine-learning",
        "imdb",
        "text-classification",
    ],
    include_package_data=True,
    zip_safe=False,
)
