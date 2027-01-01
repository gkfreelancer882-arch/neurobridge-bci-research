# NeuroBridge – System Requirements

## 1. Purpose

This document defines the initial functional and non-functional requirements for the NeuroBridge EEG research prototype.

## 2. System Overview

The initial system will process publicly available EEG recordings and investigate the classification of selected brain activity patterns using machine learning.

## 3. Functional Requirements

| ID | Requirement |
|---|---|
| FR-001 | The system shall support loading publicly available EEG datasets. |
| FR-002 | The system shall extract EEG signal information such as channels, sampling frequency and recording duration. |
| FR-003 | The system shall support EEG signal visualisation. |
| FR-004 | The system shall support basic EEG preprocessing and filtering. |
| FR-005 | The system shall support segmentation of EEG recordings into epochs. |
| FR-006 | The system shall extract relevant features from EEG signals. |
| FR-007 | The system shall support machine-learning-based EEG classification. |
| FR-008 | The system shall evaluate classification performance using suitable metrics. |
| FR-009 | The system shall record experimental configurations and results. |
| FR-010 | The system shall support future deep-learning model integration. |

## 4. Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR-001 | The initial software shall run on Windows. |
| NFR-002 | Initial experiments shall support CPU-based execution. |
| NFR-003 | The software shall use modular and maintainable code. |
| NFR-004 | Experiments shall be reproducible. |
| NFR-005 | Dataset sources and usage conditions shall be documented. |
| NFR-006 | Models shall be evaluated without data leakage between training and test subjects when assessing cross-subject performance. |
| NFR-007 | Sensitive personal data shall not be collected without appropriate consent and safeguards. |

## 5. Initial Development Environment

- Operating System: Windows
- Programming Language: Python
- Signal Processing: MNE-Python, NumPy, SciPy
- Data Analysis: Pandas, Matplotlib
- Machine Learning: Scikit-learn
- Deep Learning: PyTorch
- Version Control: Git and GitHub

## 6. Initial Validation Criteria

The first prototype will be considered technically successful when it can:

1. Load a supported public EEG recording.
2. Display EEG metadata.
3. Visualise selected EEG channels.
4. Apply a documented preprocessing pipeline.
5. Prepare data for a baseline classification experiment.
6. Report model performance on a properly separated test dataset.

## 7. Future Extensions

- Real-time EEG processing.
- Cross-subject adaptation.
- Deep-learning-based EEG classification.
- Imagined-speech research.
- Assistive communication application integration.
- Low-cost EEG hardware integration.

## 8. Requirement Status

All requirements in this document are proposed initial research requirements. They will be refined as the technology and research objectives become clearer.
