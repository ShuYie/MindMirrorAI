# Member 1: Signal Processing Guide
## Team Lumina - MindMirror AI

---

## 🎯 Your Mission
Extract clean **BPM** (heart rate) and **HRV** (heart rate variability) from camera footage using the rPPG technique.

---

## 📦 Step 1: Install Dependencies

Open your terminal and run:

```bash
pip install -r requirements.txt
```

This installs:
- `opencv-python` - For camera access
- `heartpy` - For signal processing (the magic!)
- `numpy` - For numerical operations

---

## 🧪 Step 2: Test with Demo Data (No Camera Needed)

Before using the real camera, test that everything works:

```bash
python member1_signal_processor.py --demo
```

You should see output like:
```
🧪 DEMO MODE: Using synthetic test data
🧠 Processing signal with HeartPy...
==================================================
📊 RESULTS
==================================================
Heart Rate (BPM): 75.2
HRV (RMSSD):      42.3 ms
==================================================
```

✅ If you see this, HeartPy is working correctly!

---

## 📸 Step 3: Test with Real Camera

Now try with your actual webcam:

```bash
python member1_signal_processor.py
```

### What will happen:
1. **Camera opens** - You'll see a live video feed
2. **Position your finger** - Place your fingertip over the camera lens
3. **Press SPACE** - Start the 15-second recording
4. **Keep still** - Don't move your finger during recording
5. **Results appear** - BPM and HRV will be calculated

### 💡 Tips for Best Results:
- **Cover the lens completely** with your fingertip
- **Use good lighting** (not too bright, not too dark)
- **Stay relaxed** - tension affects the signal
- **Don't press too hard** - just gentle contact
- **Keep your hand steady** - movement creates noise

---

## 🔬 How It Works (The Science)

### The rPPG Technique:
1. **Blood absorbs red light** - When your heart beats, blood volume in your finger changes
2. **Camera detects changes** - The red channel intensity fluctuates with each heartbeat
3. **Signal processing** - HeartPy finds the peaks and calculates metrics

### The Code Flow:
```
Camera → Red Channel → Signal Array → HeartPy → BPM + HRV
```
whatsa
### Key Variables:
- **`signal_data`** - List of red channel intensities over time
- **`measures['bpm']`** - Heart rate in beats per minute
- **`measures['rmssd']`** - HRV metric (Root Mean Square of Successive Differences)

---

## 🧩 Step 4: Integration with Member 3

Member 3 will use your module like this:

```python
from member1_signal_processor import SignalProcessor

# Create processor
processor = SignalProcessor(sample_rate=30)

# Get metrics
bpm, hrv = processor.get_metrics(duration=15)

# Pass to emotion engine
print(f"BPM: {bpm}, HRV: {hrv}")
```

Your deliverable is **two clean numbers**: BPM and HRV.

---

## 🐛 Troubleshooting

### Problem: "Cannot access camera"
**Solution**: 
- Check if another app is using the camera
- Grant camera permissions to Python
- Try a different camera index: `cv2.VideoCapture(1)`

### Problem: "Signal processing failed"
**Solution**:
- Recording might be too short - try 20 seconds
- Finger might not be covering lens fully
- Try in better lighting conditions
- Make sure finger is steady

### Problem: BPM seems wrong (too high/low)
**Solution**:
- This is normal for first attempts
- The algorithm needs a clean signal
- Practice the finger placement technique
- Try the demo mode to verify HeartPy is working

---

## 📊 Understanding Your Output

### Normal Ranges:
- **BPM**: 60-100 (resting adult)
- **HRV (RMSSD)**: 20-100 ms (higher = better variability)

### For the Competition:
Member 3's emotion engine uses these thresholds:
- **High BPM**: > 80
- **Low BPM**: < 80
- **High HRV**: > 50 ms
- **Low HRV**: < 50 ms

---

## 🎓 Advanced: Understanding the Code

### Key Class: `SignalProcessor`

```python
class SignalProcessor:
    def __init__(self, sample_rate=30):
        # sample_rate = camera FPS (frames per second)
        
    def capture_finger_signal(self, duration=15):
        # Returns: list of red channel values
        
    def process_signal(self, signal_data):
        # Returns: {'bpm': float, 'rmssd': float}
        
    def get_metrics(self, duration=15):
        # Convenience: capture + process in one call
        # Returns: (bpm, hrv)
```

### The HeartPy Magic:

```python
working_data, measures = hp.process(
    signal_data,      # Your red channel array
    sample_rate=30    # Camera FPS
)

bpm = measures['bpm']      # Heart rate
hrv = measures['rmssd']    # Heart rate variability
```

HeartPy automatically:
- Filters noise
- Detects heartbeat peaks
- Calculates time-domain HRV metrics
- Validates signal quality

---

## ✅ Deliverable Checklist

- [ ] `requirements.txt` installed
- [ ] Demo mode works (`--demo` flag)
- [ ] Real camera capture works
- [ ] Can consistently get BPM and HRV values
- [ ] Understand how to use `SignalProcessor` class
- [ ] Ready to integrate with Member 3's code

---

## 🚀 Next Steps

Once you have clean BPM and HRV output:
1. **Document your findings** - What lighting works best? What finger position?
2. **Test edge cases** - What happens with movement? Different lighting?
3. **Coordinate with Member 3** - Share your test results
4. **Prepare for demo day** - Practice the finger placement technique

---

## 📞 Questions?

Common questions:

**Q: Why 15 seconds?**  
A: HeartPy needs enough data to detect multiple heartbeats. 10-20 seconds is ideal.

**Q: Why the red channel?**  
A: Hemoglobin (in blood) absorbs red light strongly, making it most sensitive to blood volume changes.

**Q: Can I use a pre-recorded video?**  
A: Yes! Modify `cv2.VideoCapture(0)` to `cv2.VideoCapture('video.mp4')`

**Q: What if the camera quality is poor?**  
A: That's why we have the "Manual Vibe Toggle" fallback in Member 3's module!

---

**Good luck, Signal Lead! 🎯**
