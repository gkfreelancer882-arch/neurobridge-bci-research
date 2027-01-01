
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, sosfiltfilt

# Configuration
sampling_rate = 250
duration = 5

time = np.arange(0, duration, 1 / sampling_rate)

# Generate clean signal
alpha = 20 * np.sin(2 * np.pi * 10 * time)
beta = 5 * np.sin(2 * np.pi * 20 * time)

clean_signal = alpha + beta

# Add random noise
np.random.seed(42)
noise = np.random.normal(0, 5, len(time))
noisy_signal = clean_signal + noise

# Design band-pass filter
low_cutoff = 5
high_cutoff = 30

sos = butter(
    4,
    [low_cutoff, high_cutoff],
    btype="bandpass",
    fs=sampling_rate,
    output="sos"
)

# Apply zero-phase filtering
filtered_signal = sosfiltfilt(sos, noisy_signal)

# Plot results
plt.figure(figsize=(12, 8))

plt.subplot(3, 1, 1)
plt.plot(time, clean_signal)
plt.title("Original Clean Signal")
plt.ylabel("Amplitude (µV)")
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(time, noisy_signal)
plt.title("Signal With Noise")
plt.ylabel("Amplitude (µV)")
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(time, filtered_signal)
plt.title("Filtered Signal (5–30 Hz)")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude (µV)")
plt.grid(True)

plt.tight_layout()
plt.show()
