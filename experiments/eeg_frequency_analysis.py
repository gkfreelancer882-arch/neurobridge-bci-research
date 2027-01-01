
import numpy as np
import matplotlib.pyplot as plt

# Signal configuration
sampling_rate = 250
duration = 5

time = np.arange(0, duration, 1 / sampling_rate)

# Generate two frequency components
alpha_signal = 20 * np.sin(2 * np.pi * 10 * time)
beta_signal = 5 * np.sin(2 * np.pi * 20 * time)

# Combined signal
eeg_signal = alpha_signal + beta_signal

# Perform FFT
fft_result = np.fft.rfft(eeg_signal)

# Calculate corresponding frequencies
frequencies = np.fft.rfftfreq(
    len(eeg_signal),
    d=1 / sampling_rate
)

# Calculate amplitude spectrum
amplitude = (2 / len(eeg_signal)) * np.abs(fft_result)

# Plot frequency spectrum
plt.figure(figsize=(12, 5))
plt.plot(frequencies, amplitude)

plt.title("NeuroBridge - EEG Frequency Analysis")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude (µV)")
plt.xlim(0, 40)
plt.grid(True)

plt.tight_layout()
plt.show()

# Print dominant frequency peaks
for i in np.argsort(amplitude[1:])[-5:][::-1] + 1:
    print(
        "Frequency:", frequencies[i],
        "Hz | Amplitude:", amplitude[i]
    )
