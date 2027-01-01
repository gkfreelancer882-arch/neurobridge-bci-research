
import numpy as np
import matplotlib.pyplot as plt

# Configuration
sampling_rate = 250
duration = 5

time = np.arange(0, duration, 1 / sampling_rate)

# Generate brain-like frequency components
alpha = 20 * np.sin(2 * np.pi * 10 * time)
beta = 5 * np.sin(2 * np.pi * 20 * time)

clean_signal = alpha + beta

# Generate random noise
np.random.seed(42)
noise = np.random.normal(0, 5, len(time))

# Add noise to the signal
noisy_signal = clean_signal + noise

# Plot both signals
plt.figure(figsize=(12, 6))

plt.subplot(2, 1, 1)
plt.plot(time, clean_signal)
plt.title("Clean Simulated EEG")
plt.ylabel("Amplitude (µV)")
plt.grid(True)

plt.subplot(2, 1, 2)
plt.plot(time, noisy_signal)
plt.title("Noisy Simulated EEG")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude (µV)")
plt.grid(True)

plt.tight_layout()
plt.show()
