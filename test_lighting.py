"""
Quick test to check if your lighting is good enough
"""

import cv2
import numpy as np
import time

print("=" * 60)
print("💡 LIGHTING TEST")
print("=" * 60)
print("\n📋 Instructions:")
print("1. Place your finger on the camera lens")
print("2. Hold a flashlight BEHIND your finger")
print("3. The flashlight should shine THROUGH your finger")
print("4. Your finger should look red/orange")
print("\n⏱️  Test will run for 10 seconds")
print("=" * 60)

input("\nPress ENTER when finger + flashlight are in position...")

cap = cv2.VideoCapture(1)

if not cap.isOpened():
    print("❌ Cannot open camera")
    exit()

print("\n📊 Monitoring signal...\n")

values = []

for i in range(300):  # 10 seconds at 30fps
    ret, frame = cap.read()
    
    if not ret:
        break
    
    mean_red = np.mean(frame[:, :, 2])
    values.append(mean_red)
    
    if i % 30 == 0:  # Every second
        print(f"   {i//30}s: Signal = {mean_red:.2f}")

cap.release()

# Analyze
values_array = np.array(values)
mean_val = np.mean(values_array)
std_val = np.std(values_array)
min_val = np.min(values_array)
max_val = np.max(values_array)
range_val = max_val - min_val

print("\n" + "=" * 60)
print("📊 RESULTS")
print("=" * 60)
print(f"Mean:       {mean_val:.2f}")
print(f"Std Dev:    {std_val:.2f}")
print(f"Min:        {min_val:.2f}")
print(f"Max:        {max_val:.2f}")
print(f"Range:      {range_val:.2f}")
print("=" * 60)

# Verdict
print("\n🔬 VERDICT:")

if std_val < 1.0:
    print("❌ SIGNAL TOO FLAT - Won't work")
    print("\n💡 What to do:")
    print("   - Use a BRIGHTER flashlight")
    print("   - Make sure light shines THROUGH finger")
    print("   - Try in a darker room")
    print("   - Press finger lighter on lens")
    
elif std_val < 3.0:
    print("⚠️  SIGNAL WEAK - Might work, might not")
    print("\n💡 Recommendation:")
    print("   - Try with brighter light")
    print("   - Stay more still")
    
elif std_val < 10.0:
    print("✅ SIGNAL GOOD - Should work!")
    print("\n🎯 Next step:")
    print("   Run: python finger_detection_improved.py")
    
else:
    print("✅ SIGNAL EXCELLENT - Will definitely work!")
    print("\n🎯 Next step:")
    print("   Run: python finger_detection_improved.py")

print("\n" + "=" * 60)
