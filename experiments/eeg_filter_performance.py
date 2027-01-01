
import numpy as np
from scipy.signal import butter, sosfiltfilt

# Configuration
sampling_rate = 250
duration = 5

time = np.arange(0, duration, 1 / sampling_rate)

# Generate clean signal
alpha = 20 * np.sin(2 * np.pi * 10 * time)
beta = 5 * np.sin(2 * np.pi * 20 * time)

clean_signal = alpha + beta

# Add noise
np.random.seed(42)
noise = np.random.normal(0, 5, len(time))
noisy_signal = clean_signal + noise

# Design band-pass filter
sos = butter(
    4,
    [5, 30],
    btype="bandpass",
    fs=sampling_rate,
    output="sos"
)

filtered_signal = sosfiltfilt(sos, noisy_signal)

# Calculate Mean Squared Error
mse_before = np.mean((clean_signal - noisy_signal) ** 2)
mse_after = np.mean((clean_signal - filtered_signal) ** 2)

# Calculate Signal-to-Noise Ratio
signal_power = np.mean(clean_signal ** 2)

snr_before = 10 * np.log10(
    signal_power / mse_before
)

snr_after = 10 * np.log10(
    signal_power / mse_after
)

print("MSE before filtering:", mse_before)
print("MSE after filtering:", mse_after)

print("SNR before filtering:", snr_before, "dB")
print("SNR after filtering:", snr_after, "dB")
