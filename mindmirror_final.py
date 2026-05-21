"""
MindMirror AI - Final Working Version
Detects heart rate from finger + flashlight and determines emotion
"""

import cv2
import numpy as np
from scipy import signal
from scipy.fft import fft, fftfreq
import time

def bandpass_filter(data, lowcut, highcut, fs, order=5):
    """Apply bandpass filter to isolate heart rate frequencies"""
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = signal.butter(order, [low, high], btype='band')
    y = signal.filtfilt(b, a, data)
    return y

def calculate_heart_rate_fft(signal_data, sample_rate):
    """Calculate heart rate using FFT with harmonic detection"""
    n = len(signal_data)
    yf = fft(signal_data)
    xf = fftfreq(n, 1/sample_rate)
    
    xf = xf[:n//2]
    yf = np.abs(yf[:n//2])
    
    # Heart rate range: 50-150 BPM = 0.83-2.5 Hz
    freq_range = (xf >= 0.83) & (xf <= 2.5)
    
    if not np.any(freq_range):
        return None
    
    # Find top 3 peaks
    freq_in_range = xf[freq_range]
    power_in_range = yf[freq_range]
    
    # Get indices of top 3 peaks
    top_indices = np.argsort(power_in_range)[-3:]
    top_freqs = freq_in_range[top_indices]
    top_powers = power_in_range[top_indices]
    
    # The strongest peak
    main_freq = top_freqs[np.argmax(top_powers)]
    main_bpm = main_freq * 60
    
    # Check if there's a harmonic (double frequency with significant power)
    for freq, power in zip(top_freqs, top_powers):
        if abs(freq - main_freq * 2) < 0.1:  # Found harmonic
            # Main frequency might be half the actual rate
            if main_bpm < 70:
                main_bpm = main_bpm * 2
                break
    
    return main_bpm

def calculate_hrv(signal_filtered, sample_rate):
    """Calculate HRV from peak detection"""
    # Find peaks (heartbeats)
    peaks, _ = signal.find_peaks(signal_filtered, distance=sample_rate//3)
    
    if len(peaks) < 5:
        return None, 0
    
    # Calculate intervals between peaks (in ms)
    intervals = np.diff(peaks) / sample_rate * 1000
    
    # RMSSD (Root Mean Square of Successive Differences)
    if len(intervals) > 1:
        successive_diffs = np.diff(intervals)
        hrv = np.sqrt(np.mean(successive_diffs ** 2))
    else:
        hrv = np.std(intervals)
    
    return hrv, len(peaks)

print("=" * 60)
print("🎭 MINDMIRROR AI - Emotion Detection")
print("=" * 60)
print("\n📋 Setup:")
print("1. Place your fingertip on the camera lens")
print("2. Hold flashlight BEHIND your finger (shining through)")
print("3. Your finger should glow red/orange")
print("4. Stay VERY steady for 30 seconds")
print("\n" + "=" * 60)

input("Press ENTER when ready...")

cap = cv2.VideoCapture(1)

if not cap.isOpened():
    print("❌ Cannot open camera")
    exit()

print("\n⏱️  Starting in:")
for i in range(3, 0, -1):
    print(f"   {i}...")
    time.sleep(1)

print("\n🔴 RECORDING 30 SECONDS - STAY STILL!\n")

sample_rate = 30
duration = 30
signal_data = []

for frame_num in range(sample_rate * duration):
    ret, frame = cap.read()
    if not ret:
        break
    
    mean_red = np.mean(frame[:, :, 2])
    signal_data.append(mean_red)
    
    if frame_num % sample_rate == 0:
        elapsed = frame_num // sample_rate
        print(f"   {elapsed}/{duration}s | Signal: {mean_red:.2f}")

cap.release()

print(f"\n✅ Captured {len(signal_data)} data points")

# Convert to array
signal_array = np.array(signal_data)

# Check signal quality
signal_std = np.std(signal_array)

print(f"\n📊 Signal Quality: Std Dev = {signal_std:.2f}")

if signal_std < 5.0:
    print("\n❌ Signal too weak!")
    print("   Use brighter flashlight and try again")
    exit()

print("   ✅ Signal is good!")

# Process signal
print("\n🧠 Analyzing physiological signals...")

# Normalize and filter
signal_normalized = (signal_array - np.mean(signal_array)) / np.std(signal_array)
signal_filtered = bandpass_filter(signal_normalized, 0.83, 2.5, sample_rate)

# Calculate BPM using FFT
bpm = calculate_heart_rate_fft(signal_filtered, sample_rate)

# Fix: If BPM is too low, it's detecting every other beat
if bpm < 65:  # Changed from 55 to 65
    bpm_original = bpm
    bpm = bpm * 2
    print(f"   ⚠️  Corrected BPM from {bpm_original:.1f} to {bpm:.1f} (was detecting every other beat)")

# Calculate HRV from peaks
hrv, num_beats = calculate_hrv(signal_filtered, sample_rate)

if bpm is None or hrv is None:
    print("\n❌ Could not detect heart rate")
    print("   Try again with steadier hand")
    exit()

# Validate
if bpm < 50 or bpm > 150:
    print(f"\n⚠️  BPM out of range: {bpm:.1f}")
    print("   Results might not be accurate")

print("\n" + "=" * 60)
print("💓 PHYSIOLOGICAL ANALYSIS")
print("=" * 60)
print(f"Detected heartbeats:     {num_beats}")
print(f"Heart Rate (BPM):        {bpm:.1f}")
print(f"HRV (RMSSD):             {hrv:.1f} ms")
print("=" * 60)

# Emotion classification
print("\n🎭 EMOTION CLASSIFICATION")
print("=" * 60)
print(f"BPM > 80?  {'YES' if bpm > 80 else 'NO'} (BPM = {bpm:.1f})")
print(f"HRV < 50?  {'YES' if hrv < 50 else 'NO'} (HRV = {hrv:.1f})")

if bpm > 80 and hrv < 50:
    emotion = "OVERWHELMED"
    description = "High stress, anxious"
    color = "🔴"
elif bpm > 80 and hrv >= 50:
    emotion = "EXCITED"
    description = "Energized, positive"
    color = "🟡"
elif bpm <= 80 and hrv < 50:
    emotion = "DISAPPOINTED"
    description = "Low energy, sad"
    color = "🔵"
else:
    emotion = "CALM"
    description = "Relaxed, peaceful"
    color = "🟢"

print(f"\n{color} Detected Emotion: {emotion}")
print(f"   ({description})")
print("=" * 60)

print("\n🎨 NEXT STEP:")
print(f"   This emotion '{emotion}' will be sent to the AI art generator")
print("   to create your personalized Emotional Mirror artwork!")

print("\n" + "=" * 60)
print("✅ DETECTION COMPLETE!")
print("=" * 60)

# Save results for Member 3
with open('emotion_result.txt', 'w') as f:
    f.write(f"BPM: {bpm:.1f}\n")
    f.write(f"HRV: {hrv:.1f}\n")
    f.write(f"EMOTION: {emotion}\n")
    f.write(f"BEATS: {num_beats}\n")

print("\n💾 Results saved to: emotion_result.txt")
print("   (Member 3 can read this file for integration)")
