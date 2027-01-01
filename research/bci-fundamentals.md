# Brain-Computer Interface (BCI) Fundamentals

## 1. What is a BCI?

A Brain-Computer Interface (BCI) is a system that establishes a communication pathway between brain activity and an external device.

A BCI measures brain-related signals, processes them, and attempts to identify patterns associated with specific tasks or intentions.

The decoded output can be used to control a computer, communication application, or other assistive technology.

## 2. Basic BCI Working Principle

A typical BCI system follows these stages:

1. Brain activity is generated.
2. Sensors acquire brain-related signals.
3. Signals are preprocessed to reduce noise.
4. Relevant signal features are extracted.
5. A machine learning or deep learning model identifies patterns.
6. The system converts the identified patterns into commands.
7. An external application performs the requested action.

## 3. Types of BCI

### 3.1 Invasive BCI

- Electrodes are implanted inside or directly onto brain tissue.
- Can record neural activity with greater spatial detail.
- Requires surgical procedures.
- Has medical risks and significant development complexity.

### 3.2 Partially Invasive BCI

- Electrodes are placed inside the skull but outside brain tissue.
- Requires surgery.
- Provides a different signal acquisition approach from scalp EEG.

### 3.3 Non-Invasive BCI

- Sensors are placed outside the body.
- Does not require brain surgery.
- EEG is one commonly researched approach.
- Signals are more susceptible to noise and have lower spatial resolution.

## 4. EEG-Based BCI

Electroencephalography (EEG) measures electrical potential differences using electrodes placed on the scalp.

EEG-based BCI systems can investigate patterns associated with tasks such as:

- Motor imagery.
- Visual stimulation.
- Attention-related tasks.
- Certain attempted or imagined speech paradigms.

EEG does not directly reveal unrestricted private thoughts. A system generally learns to classify patterns associated with defined tasks under controlled conditions.

## 5. Main Components of an EEG-Based BCI

- EEG electrodes: acquire electrical signals.
- EEG amplifier: amplifies very small signals.
- Data acquisition system: digitises and transfers signals.
- Signal processing: filters and prepares the signals.
- Feature extraction: identifies useful signal characteristics.
- Machine learning model: classifies signal patterns.
- Application interface: converts recognised classes into useful actions.

## 6. Major Technical Challenges

1. Very low-amplitude signals.
2. Electrical and environmental noise.
3. Eye movement and muscle artefacts.
4. Differences between individual users.
5. Changes in signals over time.
6. Limited training data.
7. Real-time processing requirements.
8. Reliable communication with low error rates.

## 7. NeuroBridge Research Direction

NeuroBridge will initially investigate non-invasive EEG-based BCI research using publicly available datasets.

The initial objective is to understand EEG signal processing and build a machine learning baseline for a constrained classification task.

Future research may investigate:

- Deep learning-based EEG classification.
- Imagined speech recognition.
- Cross-subject generalisation.
- Real-time inference.
- Low-cost assistive communication systems.

## 8. Important Research Limitation

A successful classification of a trained EEG task does not demonstrate that a system can read arbitrary thoughts.

NeuroBridge will distinguish experimentally demonstrated capabilities from future research goals.

## 9. Current Understanding

A BCI is not simply a device that reads thoughts. It is a complete signal acquisition, processing, classification, and communication system.

The reliability of the final application depends on every stage of this system.
