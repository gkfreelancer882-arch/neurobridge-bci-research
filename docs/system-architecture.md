# NeuroBridge – System Architecture

## 1. Purpose

This document describes the high-level architecture of the initial NeuroBridge EEG research system.

## 2. Architecture Overview

The initial prototype will use recorded EEG datasets rather than live EEG hardware.

The architecture will consist of the following stages:

1. Dataset Input
2. EEG Data Loading
3. Signal Preprocessing
4. Epoch Generation
5. Feature Extraction
6. Machine Learning / Deep Learning
7. Model Evaluation
8. Result Visualisation

## 3. System Architecture Flow

```text
+----------------------------+
|      Public EEG Dataset    |
+-------------+--------------+
              |
              v
+----------------------------+
|       Data Loading         |
|     MNE-Python / Python    |
+-------------+--------------+
              |
              v
+----------------------------+
|     Signal Preprocessing   |
| Filtering / Noise Handling |
+-------------+--------------+
              |
              v
+----------------------------+
|       Epoch Generation     |
|  Segment EEG Recordings    |
+-------------+--------------+
              |
              v
+----------------------------+
|      Feature Extraction    |
|   Statistical / Spectral   |
|          Features          |
+-------------+--------------+
              |
              v
+----------------------------+
|     Model Development      |
|       Scikit-learn         |
|       PyTorch              |
+-------------+--------------+
              |
              v
+----------------------------+
|     Model Evaluation       |
| Accuracy / F1 / Confusion  |
|         Matrix             |
+-------------+--------------+
              |
              v
+----------------------------+
|     Results and Reports    |
+----------------------------+
```

## 4. Architecture Components

### 4.1 Dataset Input

Publicly available EEG datasets will be used for initial research and experimentation.

### 4.2 Data Loading

EEG recordings will be loaded using suitable Python libraries. Metadata such as channel names, sampling frequency and recording duration will be examined.

### 4.3 Signal Preprocessing

Preprocessing may include:

- Band-pass filtering.
- Notch filtering where appropriate.
- Artifact identification and handling.
- Channel selection.
- Signal normalisation where justified.

### 4.4 Epoch Generation

Continuous EEG recordings will be divided into smaller time segments based on experimental events and labels.

### 4.5 Feature Extraction

Relevant EEG features will be investigated, including:

- Time-domain features.
- Frequency-domain features.
- Band power.
- Common Spatial Patterns (CSP), where appropriate.

### 4.6 Model Development

Initial experiments will use conventional machine learning models. Deep-learning models will be introduced after establishing a baseline.

### 4.7 Model Evaluation

Models will be evaluated using appropriate metrics and validation strategies.

Subject-independent evaluation will be used when the objective is to measure generalisation to unseen individuals.

### 4.8 Results and Reporting

Experimental configurations, results, limitations and observations will be documented for reproducibility.

## 5. Future Architecture Extensions

Future versions may investigate:

- Live EEG acquisition.
- Real-time signal processing.
- Low-latency inference.
- Motor imagery-based computer control.
- Imagined-speech research.
- Integration with assistive communication software.
- Embedded and edge AI deployment.

## 6. Current Architecture Status

**Status:** Proposed conceptual architecture.

The architecture will be refined as research progresses and technical decisions are validated.
