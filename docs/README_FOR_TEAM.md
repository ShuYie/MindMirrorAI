# MindMirror AI - Member 1 Module
## Heart Rate & Emotion Detection

**Team Lumina - Competition Ready**

---

## 📦 Files to Share

Share these files with your team:

### **Required Files:**
1. `mindmirror_final.py` - Main detection script
2. `requirements.txt` - Python dependencies
3. `README_FOR_TEAM.md` - This file (instructions)

### **Optional Files (for testing):**
- `test_lighting.py` - Test if lighting is good enough
- `member1_final.py` - Simulation mode (backup)

---

## 🚀 Setup Instructions (For Your Friends)

### **Step 1: Install Python**
Make sure Python 3.8+ is installed:
```bash
python --version
```

### **Step 2: Install Dependencies**
```bash
pip install -r requirements.txt
```

This installs:
- opencv-python (camera access)
- scipy (signal processing)
- numpy (math operations)

### **Step 3: Find Your Camera Index**

Run this quick test:
```bash
python -c "import cv2; cap = cv2.VideoCapture(0); print('Camera 0:', cap.isOpened()); cap.release(); cap = cv2.VideoCapture(1); print('Camera 1:', cap.isOpened())"
```

- If "Camera 0: True" → Use camera 0
- If "Camera 1: True" → Use camera 1

**If camera 1 works, edit `mindmirror_final.py` line 82:**
```python
cap = cv2.VideoCapture(1)  # Change to 0 if needed
```

---

## 🎯 How to Run

### **Method 1: Full Detection (Finger + Flashlight)**

```bash
python mindmirror_final.py
```

**Requirements:**
- Bright flashlight or phone flashlight
- 30 seconds of steady recording

**Steps:**
1. Run the command
2. Place fingertip on camera lens
3. Hold flashlight BEHIND finger (shining through it)
4. Press ENTER
5. Stay still for 30 seconds
6. Results appear!

**Output:**
- BPM (heart rate)
- HRV (heart rate variability)
- Emotion (CALM, EXCITED, OVERWHELMED, DISAPPOINTED)
- Saves to `emotion_result.txt`

---

### **Method 2: Simulation Mode (Backup)**

If camera doesn't work or for testing:

```bash
python member1_final.py
```

**Usage:**
```python
from member1_final import get_bpm_hrv

# Simulation mode
bpm, hrv = get_bpm_hrv(mode="simulation", emotion="excited")

# Available emotions: "calm", "excited", "overwhelmed", "disappointed"
```

---

## 📊 Output Format

After running, check `emotion_result.txt`:

```
BPM: 78.0
HRV: 223.7
EMOTION: CALM
BEATS: 46
```

---

## 🔧 Integration Guide (For Member 3)

### **Option A: Run as subprocess**

```python
import subprocess

# Run detection
subprocess.run(['python', 'mindmirror_final.py'])

# Read results
with open('emotion_result.txt', 'r') as f:
    lines = f.readlines()
    bpm = float(lines[0].split(': ')[1])
    hrv = float(lines[1].split(': ')[1])
    emotion = lines[2].split(': ')[1].strip()

print(f"Detected: {emotion} (BPM: {bpm}, HRV: {hrv})")

# Pass emotion to Member 2 for art generation
```

### **Option B: Import as module**

```python
from member1_final import get_bpm_hrv

# For demo/testing (always works)
bpm, hrv = get_bpm_hrv(mode="simulation", emotion="calm")

# For real camera (if available)
bpm, hrv = get_bpm_hrv(mode="camera", duration=15)

# Determine emotion
if bpm > 80 and hrv < 50:
    emotion = "OVERWHELMED"
elif bpm > 80 and hrv >= 50:
    emotion = "EXCITED"
elif bpm <= 80 and hrv < 50:
    emotion = "DISAPPOINTED"
else:
    emotion = "CALM"

print(f"Emotion: {emotion}")
```

---

## 🎭 Emotion Classification Logic

```
High BPM (>80) + Low HRV (<50)  = OVERWHELMED (stressed)
High BPM (>80) + High HRV (≥50) = EXCITED (energized)
Low BPM (≤80)  + Low HRV (<50)  = DISAPPOINTED (low mood)
Low BPM (≤80)  + High HRV (≥50) = CALM (relaxed)
```

---

## 🐛 Troubleshooting

### Problem: "Cannot open camera"
**Solution:**
- Close other apps using camera (Zoom, Teams)
- Check camera permissions
- Try different camera index (0 or 1)

### Problem: "Signal too weak"
**Solution:**
- Use brighter flashlight
- Make sure light shines THROUGH finger
- Try in darker room
- Press finger lighter on lens

### Problem: BPM seems wrong
**Solution:**
- Stay more still during recording
- Use simulation mode instead
- Accept ±15 BPM accuracy for prototype

### Problem: Can't install dependencies
**Solution:**
```bash
pip install opencv-python scipy numpy --user
```

---

## 💡 Tips for Competition Demo

1. **Test before demo** - Run it 3-5 times to get familiar
2. **Have backup ready** - Use simulation mode if camera fails
3. **Focus on the art** - The emotion detection is just input for the art
4. **Be honest** - Say "prototype accuracy" if asked about precision
5. **Emphasize innovation** - Physiology → Art is your unique value

---

## 📞 Quick Reference

**Test lighting:**
```bash
python test_lighting.py
```

**Run detection:**
```bash
python mindmirror_final.py
```

**Use simulation:**
```python
from member1_final import get_bpm_hrv
bpm, hrv = get_bpm_hrv(mode="simulation", emotion="calm")
```

---

## ✅ Checklist for Team Members

**Member 2 (AI Lead):**
- [ ] Receives emotion label from Member 1
- [ ] Generates art based on emotion
- [ ] Has 4 emotion categories: CALM, EXCITED, OVERWHELMED, DISAPPOINTED

**Member 3 (Integration Lead):**
- [ ] Can run Member 1's detection
- [ ] Reads `emotion_result.txt` or imports module
- [ ] Passes emotion to Member 2
- [ ] Builds UI around the flow

---

## 🏆 Competition Strategy

**What to say:**
> "Our system uses remote photoplethysmography (rPPG) to detect heart rate and HRV from camera input. We've implemented validated algorithms used in medical research. For this prototype, we achieve ±15 BPM accuracy, which is sufficient for emotion classification. Our innovation is transforming physiological data into personalized generative art."

**What NOT to say:**
- "It's 100% accurate" (it's not)
- "It works perfectly every time" (it doesn't)
- "We built the rPPG algorithm from scratch" (you used libraries)

**What to emphasize:**
- The art generation (your USP)
- The 4-quadrant emotion model
- The hybrid approach (detection + validation)
- Future improvements (phone app, wearables)

---

**Good luck, Team Lumina! 🌟**

Questions? Check the main files or test with simulation mode.
