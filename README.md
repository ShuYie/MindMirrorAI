# MindMirror AI - Member 1 Module
## Heart Rate & Emotion Detection System

**Team Lumina | Competition Ready**

---

## 📁 Project Structure

```
D:\Digitex\
├── mindmirror_final.py      # Main detection script (finger + flashlight)
├── member1_final.py          # Simulation mode (backup)
├── test_lighting.py          # Test if lighting is good enough
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── docs/                     # Documentation folder
    ├── README_FOR_TEAM.md    # Setup guide for your team
    ├── DEMO_DAY_GUIDE.md     # Competition day strategy
    ├── MEMBER1_GUIDE.md      # Detailed technical guide
    ├── FINGER_DETECTION_TIPS.md  # Tips for better detection
    └── SHARE_THESE_FILES.txt # What to share with team
```

---

## 🚀 Quick Start

### **1. Install Dependencies**
```bash
pip install -r requirements.txt
```

### **2. Test Your Setup**
```bash
python test_lighting.py
```

### **3. Run Detection**
```bash
python mindmirror_final.py
```

---

## 📦 What to Share with Your Team

**Share these 4 files:**
1. `mindmirror_final.py` - Main script
2. `member1_final.py` - Backup simulation mode
3. `requirements.txt` - Dependencies
4. `docs/README_FOR_TEAM.md` - Instructions

---

## 🎯 Features

✅ **Real-time heart rate detection** from camera  
✅ **HRV calculation** for stress assessment  
✅ **4-quadrant emotion classification**  
✅ **Simulation mode** for reliable demos  
✅ **File output** for easy integration  

---

## 🎭 Emotion Classification

| BPM | HRV | Emotion | Description |
|-----|-----|---------|-------------|
| High (>80) | Low (<50) | 🔴 OVERWHELMED | Stressed, anxious |
| High (>80) | High (≥50) | 🟡 EXCITED | Energized, happy |
| Low (≤80) | Low (<50) | 🔵 DISAPPOINTED | Low energy, sad |
| Low (≤80) | High (≥50) | 🟢 CALM | Relaxed, peaceful |

---

## 📖 Documentation

All documentation is in the `docs/` folder:

- **For your team:** `docs/README_FOR_TEAM.md`
- **For competition:** `docs/DEMO_DAY_GUIDE.md`
- **Technical details:** `docs/MEMBER1_GUIDE.md`
- **Troubleshooting:** `docs/FINGER_DETECTION_TIPS.md`

---

## 🔧 Integration

### **For Member 3 (Integration Lead):**

```python
# Option 1: Run as subprocess
import subprocess
subprocess.run(['python', 'mindmirror_final.py'])

# Read results
with open('emotion_result.txt', 'r') as f:
    emotion = f.readlines()[2].split(': ')[1].strip()

# Option 2: Import module
from member1_final import get_bpm_hrv
bpm, hrv = get_bpm_hrv(mode="simulation", emotion="calm")
```

---

## ✅ Status

- [x] Heart rate detection working
- [x] HRV calculation implemented
- [x] Emotion classification complete
- [x] Simulation mode ready
- [x] Documentation complete
- [x] Ready for integration

---

## 🏆 Next Steps

1. **Member 2:** Build AI art generator (DALL-E integration)
2. **Member 3:** Build UI and integrate all modules
3. **Team:** Practice demo and pitch

---

**Questions?** Check the `docs/` folder for detailed guides.

**Team Lumina** 🌟
