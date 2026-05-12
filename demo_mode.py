"""
Demo/Simulation version of the FOD detection system
This version simulates the entire workflow without requiring any external dependencies
Useful for testing, demonstrations, and understanding the system flow
"""

import random
import time
from datetime import datetime

# Simulated part types
PART_TYPES = ["Engine Block", "Gear Housing", "Valve Assembly", "Pump Body", "Bracket"]
FOD_PROBABILITY = 0.15  # 15% chance of FOD

class SimulatedPartClassifier:
    """Simulates the part classification model"""
    def predict(self, part_id):
        part_type = random.choice(PART_TYPES)
        confidence = random.uniform(0.75, 0.99)
        return part_type, confidence

class SimulatedFODDetector:
    """Simulates the FOD detection model"""
    def predict(self):
        has_fod = random.random() < FOD_PROBABILITY
        return has_fod

def simulate_assembly_line():
    """Main simulation loop"""
    classifier = SimulatedPartClassifier()
    fod_detector = SimulatedFODDetector()
    
    completed_parts = []
    flagged_parts = []
    
    print("=" * 60)
    print("AUTOMATED ASSEMBLY LINE INSPECTION SYSTEM - DEMO MODE")
    print("=" * 60)
    print()
    
    # Simulate 10 parts passing through
    num_parts = 10
    
    for part_num in range(1, num_parts + 1):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Part #{part_num} detected...")
        time.sleep(1)  # Simulate processing time
        
        # Step 1: Identify part
        part_type, confidence = classifier.predict(part_num)
        print(f"  └─> Part Type: {part_type} (Confidence: {confidence:.2%})")
        
        if confidence < 0.70:
            print(f"  └─> ⚠️  FLAGGED: Low confidence identification")
            flagged_parts.append({
                'part_num': part_num,
                'reason': 'Low confidence identification',
                'part_type': part_type,
                'time': datetime.now()
            })
            continue
        
        # Step 2: Check for FOD
        print(f"  └─> Checking for FOD...")
        time.sleep(0.5)
        has_fod = fod_detector.predict()
        
        if has_fod:
            print(f"  └─> ❌ FOD DETECTED on {part_type}!")
            flagged_parts.append({
                'part_num': part_num,
                'reason': 'FOD detected',
                'part_type': part_type,
                'time': datetime.now()
            })
        else:
            print(f"  └─> ✅ PASSED - {part_type} marked as DONE")
            completed_parts.append({
                'part_num': part_num,
                'part_type': part_type,
                'time': datetime.now()
            })
        
        print()
    
    # Print summary
    print("=" * 60)
    print("INSPECTION SUMMARY")
    print("=" * 60)
    print(f"Total Parts Processed: {num_parts}")
    print(f"Completed (PASS): {len(completed_parts)}")
    print(f"Flagged (REQUIRES REVIEW): {len(flagged_parts)}")
    print()
    
    if completed_parts:
        print("✅ COMPLETED PARTS:")
        for part in completed_parts:
            print(f"  Part #{part['part_num']}: {part['part_type']} at {part['time'].strftime('%H:%M:%S')}")
        print()
    
    if flagged_parts:
        print("⚠️  FLAGGED PARTS (REQUIRE INSPECTION):")
        for part in flagged_parts:
            print(f"  Part #{part['part_num']}: {part['part_type']} - {part['reason']} at {part['time'].strftime('%H:%M:%S')}")
        print()

if __name__ == "__main__":
    simulate_assembly_line()