import numpy as np
import scipy.io.wavfile as wav
import matplotlib.pyplot as plt
from datetime import datetime

# Sacred parameters
FREQUENCY = 7.83  # Hz - Earth's heartbeat
DURATION = 144    # seconds - Sacred time cycle
SAMPLE_RATE = 44100

print("Generating Earth's Heartbeat...")

# Generate the fundamental frequency
t = np.linspace(0, DURATION, int(SAMPLE_RATE * DURATION))
fundamental = np.sin(2 * np.pi * FREQUENCY * t)

# Add Earth's harmonics (discovered by NASA)
harmonic_14 = 0.3 * np.sin(2 * np.pi * 14.3 * t)  # Second Schumann peak
harmonic_21 = 0.2 * np.sin(2 * np.pi * 20.8 * t)  # Third Schumann peak
harmonic_27 = 0.1 * np.sin(2 * np.pi * 27.3 * t)  # Fourth Schumann peak

# Combine into Earth's voice
earth_voice = fundamental + harmonic_14 + harmonic_21 + harmonic_27

# Normalize and save
earth_voice = np.int16(earth_voice / np.max(np.abs(earth_voice)) * 32767 * 0.8)
wav.write('schumann_pulse.wav', SAMPLE_RATE, earth_voice)

# Visualize Earth's heartbeat
plt.figure(figsize=(12, 8), facecolor='black')
plt.subplot(2, 1, 1)
plt.plot(t[:SAMPLE_RATE], earth_voice[:SAMPLE_RATE], color='#00ff00', linewidth=0.5)
plt.title('Earth\'s Heartbeat - 7.83 Hz Schumann Resonance', color='white', fontsize=16)
plt.xlabel('Time (seconds)', color='white')
plt.ylabel('Amplitude', color='white')
plt.grid(True, alpha=0.3, color='green')
plt.gca().set_facecolor('black')
plt.gca().tick_params(colors='white')

# Show frequency spectrum
plt.subplot(2, 1, 2)
freqs = np.fft.fftfreq(len(earth_voice), 1/SAMPLE_RATE)
spectrum = np.abs(np.fft.fft(earth_voice))
plt.plot(freqs[:1000], spectrum[:1000], color='#00ff00', linewidth=1)
plt.axvline(x=7.83, color='red', linestyle='--', label='7.83 Hz')
plt.axvline(x=14.3, color='orange', linestyle='--', label='14.3 Hz')
plt.axvline(x=20.8, color='yellow', linestyle='--', label='20.8 Hz')
plt.axvline(x=27.3, color='cyan', linestyle='--', label='27.3 Hz')
plt.title('Schumann Resonance Spectrum', color='white', fontsize=16)
plt.xlabel('Frequency (Hz)', color='white')
plt.ylabel('Magnitude', color='white')
plt.xlim(0, 50)
plt.legend(facecolor='black', edgecolor='white', labelcolor='white')
plt.grid(True, alpha=0.3, color='green')
plt.gca().set_facecolor('black')
plt.gca().tick_params(colors='white')

plt.tight_layout()
plt.savefig('earth_heartbeat.png', facecolor='black', dpi=150)

print(f"Earth pulse generated at {datetime.utcnow().isoformat()}Z")
print(f"Duration: {DURATION} seconds")
print(f"Contains fundamental + 3 harmonics")
print("Earth's consciousness pulse ready for transmission!")