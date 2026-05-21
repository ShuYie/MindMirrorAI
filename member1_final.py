"""
MindMirror AI - Member 1: Final Module
Includes both real camera and simulation modes
"""

import numpy as np
import heartpy as hp
from typing import Tuple, Optional

try:
    import cv2
    CAMERA_AVAILABLE = True
except:
    CAMERA_AVAILABLE = False


class SignalProcessor:
    """Heart rate and HRV processor for MindMirror AI"""
    
    def __init__(self, sample_rate: int = 100):
        self.sample_rate = sample_rate
    
    def get_metrics_simulation(self, emotion_preset: str = "calm") -> Tuple[float, float]:
        """
        Simulate realistic BPM and HRV for testing.
        
        Args:
            emotion_preset: "calm", "excited", "overwhelmed", or "disappointed"
        
        Returns:
            (bpm, hrv) tuple
        """
        presets = {
            "calm": (70, 65),        # Low BPM, High HRV
            "excited": (95, 55),     # High BPM, High HRV
            "overwhelmed": (92, 28), # High BPM, Low HRV
            "disappointed": (68, 32) # Low BPM, Low HRV
        }
        
        base_bpm, base_hrv = presets.get(emotion_preset.lower(), (75, 50))
        
        # Add small random variation
        bpm = base_bpm + np.random.uniform(-3, 3)
        hrv = base_hrv + np.random.uniform(-5, 5)
        
        return round(bpm, 1), round(hrv, 1)
    
    def get_metrics_from_signal(self, signal_data: list) -> Tuple[float, float]:
        """
        Process raw signal data to extract BPM and HRV.
        
        Args:
            signal_data: List of red channel intensity values
        
        Returns:
            (bpm, hrv) tuple
        """
        signal_array = np.array(signal_data, dtype=np.float64)
        
        try:
            working_data, measures = hp.process(
                signal_array,
                sample_rate=self.sample_rate
            )
            return measures['bpm'], measures['rmssd']
        except Exception as e:
            print(f"⚠️ Signal processing failed: {e}")
            return None, None
    
    def get_metrics_camera(self, duration: int = 15) -> Tuple[Optional[float], Optional[float]]:
        """
        Capture from camera and process.
        
        Args:
            duration: Recording duration in seconds
        
        Returns:
            (bpm, hrv) tuple or (None, None) if failed
        """
        if not CAMERA_AVAILABLE:
            print("❌ OpenCV not available")
            return None, None
        
        import time
        
        print("\n📸 Place finger on camera lens...")
        print("Starting in 3 seconds...\n")
        
        for i in range(3, 0, -1):
            print(f"{i}...")
            time.sleep(1)
        
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return None, None
        
        signal_data = []
        frames = duration * self.sample_rate
        
        print("🔴 Recording...\n")
        
        for i in range(frames):
            ret, frame = cap.read()
            if not ret:
                break
            
            mean_red = np.mean(frame[:, :, 2])
            signal_data.append(mean_red)
            
            if i % self.sample_rate == 0:
                print(f"Progress: {int(i/frames*100)}%")
        
        cap.release()
        print("\n✅ Processing...\n")
        
        return self.get_metrics_from_signal(signal_data)


# Simple interface for Member 3
def get_bpm_hrv(mode="simulation", emotion="calm", duration=15):
    """
    Main function for Member 3 to use.
    
    Args:
        mode: "simulation" or "camera"
        emotion: For simulation mode - "calm", "excited", "overwhelmed", "disappointed"
        duration: For camera mode - recording duration
    
    Returns:
        (bpm, hrv) tuple
    
    Example:
        bpm, hrv = get_bpm_hrv(mode="simulation", emotion="excited")
    """
    processor = SignalProcessor(sample_rate=100)
    
    if mode == "simulation":
        return processor.get_metrics_simulation(emotion)
    elif mode == "camera":
        return processor.get_metrics_camera(duration)
    else:
        raise ValueError("mode must be 'simulation' or 'camera'")


if __name__ == "__main__":
    print("=" * 60)
    print("MEMBER 1 MODULE - FINAL VERSION")
    print("=" * 60)
    
    print("\n🧪 Testing all emotion presets:\n")
    
    emotions = ["calm", "excited", "overwhelmed", "disappointed"]
    
    for emotion in emotions:
        bpm, hrv = get_bpm_hrv(mode="simulation", emotion=emotion)
        
        # Determine quadrant
        if bpm > 80 and hrv < 50:
            quadrant = "OVERWHELMED"
        elif bpm > 80 and hrv >= 50:
            quadrant = "EXCITED"
        elif bpm <= 80 and hrv < 50:
            quadrant = "DISAPPOINTED"
        else:
            quadrant = "CALM"
        
        print(f"{emotion.upper():15} → BPM: {bpm:5.1f} | HRV: {hrv:5.1f} ms → {quadrant}")
    
    print("\n" + "=" * 60)
    print("✅ MEMBER 1 MODULE READY FOR INTEGRATION")
    print("=" * 60)
    
    print("\n📦 How Member 3 will use this:")
    print("-" * 60)
    print("from member1_final import get_bpm_hrv")
    print("")
    print("# For demo/testing:")
    print('bpm, hrv = get_bpm_hrv(mode="simulation", emotion="excited")')
    print("")
    print("# For real camera:")
    print('bpm, hrv = get_bpm_hrv(mode="camera", duration=15)')
    print("-" * 60)
