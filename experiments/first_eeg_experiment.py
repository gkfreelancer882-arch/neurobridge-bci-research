
import numpy as np
import matplotlib.pyplot as plt

# EEG sampling configuration
sampling_rate = 250
duration = 5

# Generate time values
time = np.arange(0, duration, 1 / sampling_rate)

# Simulate an EEG-like signal
alpha_signal = 20 * np.sin(2 * np.pi * 10 * time)
beta_signal = 5 * np.sin(2 * np.pi * 20 * time)

# Combine the signals
eeg_signal = alpha_signal + beta_signal

# Display information
print("Sampling rate:", sampling_rate, "Hz")
print("Duration:", duration, "seconds")
print("Number of samples:", len(eeg_signal))
print("Signal amplitude:", np.max(np.abs(eeg_signal)), "µV (approx.)")

# Plot the simulated EEG signal
plt.figure(figsize=(12, 4))
plt.plot(time, eeg_signal)
plt.title("NeuroBridge - Simulated EEG Signal")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude (µV)")
plt.grid(True)
plt.tight_layout()
plt.show()
