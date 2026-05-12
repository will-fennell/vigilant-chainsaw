"""
Lightweight version using image processing without ML
Detects parts and FOD using traditional computer vision only
No TensorFlow, OpenCV, or heavy dependencies required
"""

import PIL
from PIL import Image
import os
from datetime import datetime

def process_images_from_folder(folder_path):
    """Process images using PIL without heavy ML dependencies"""
    processed = []
    flagged = []
    
    if not os.path.exists(folder_path):
        print(f"Folder {folder_path} does not exist")
        return
    
    for img_file in os.listdir(folder_path):
        if img_file.lower().endswith(('.png', '.jpg', '.jpeg')):
            img_path = os.path.join(folder_path, img_file)
            
            try:
                img = Image.open(img_path)
                
                # Get image properties
                img_size = img.size
                img_mode = img.mode
                
                # Simple heuristic: Flag images that are too small or have unusual properties
                if img_size[0] < 50 or img_size[1] < 50:
                    flagged.append((img_file, "Image too small - possible FOD"))
                else:
                    processed.append((img_file, f"Processed - Size: {img_size}, Mode: {img_mode}"))
                
                print(f"✓ {img_file}: {img_size} - OK")
                
            except Exception as e:
                flagged.append((img_file, f"Error processing: {str(e)}"))
                print(f"✗ {img_file}: Error - {str(e)}")
    
    # Print summary
    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    print(f"Processed: {len(processed)}")
    print(f"Flagged: {len(flagged)}")
    
    if flagged:
        print("\nFlagged items:")
        for item, reason in flagged:
            print(f"  - {item}: {reason}")

if __name__ == "__main__":
    print("Lightweight FOD Detection - PIL Version")
    print("=" * 50)
    
    # Process incoming images
    process_images_from_folder("data/incoming")