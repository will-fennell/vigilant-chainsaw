import cv2
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import time
import os
import json

# Define image dimensions
IMG_HEIGHT = 128
IMG_WIDTH = 128

# Load the trained models
fod_model = load_model('fod_model.h5')
part_model = load_model('part_classifier.h5')

# Load part classes
with open('part_classes.json', 'r') as f:
    part_classes = json.load(f)
part_classes_inv = {v: k for k, v in part_classes.items()}

# Camera settings
cap = cv2.VideoCapture(0)  # Use 0 for default camera, adjust if needed
if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

# Background subtractor for motion detection
fgbg = cv2.createBackgroundSubtractorMOG2()

# Parameters
min_contour_area = 500  # Minimum area for contour to be considered a part
capture_interval = 2  # Seconds between captures
last_capture_time = time.time()

# Log file for completed parts
completed_log = 'completed_parts.log'

print("Starting automated assembly line inspection...")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    # Apply background subtraction
    fgmask = fgbg.apply(frame)
    
    # Find contours
    contours, _ = cv2.findContours(fgmask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    current_time = time.time()
    if current_time - last_capture_time > capture_interval:
        for contour in contours:
            if cv2.contourArea(contour) > min_contour_area:
                # Draw bounding box
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                
                # Extract ROI
                roi = frame[y:y+h, x:x+w]
                if roi.size > 0:
                    # Resize and preprocess
                    roi_resized = cv2.resize(roi, (IMG_WIDTH, IMG_HEIGHT))
                    img_array = image.img_to_array(roi_resized)
                    img_array = np.expand_dims(img_array, axis=0)
                    img_array /= 255.0
                    
                    # First, classify the part
                    part_prediction = part_model.predict(img_array, verbose=0)
                    part_class_idx = np.argmax(part_prediction)
                    part_type = part_classes_inv[part_class_idx]
                    confidence = part_prediction[0][part_class_idx]
                    
                    if confidence > 0.7:  # Confidence threshold for identification
                        # Now check for FOD
                        fod_prediction = fod_model.predict(img_array, verbose=0)
                        has_fod = fod_prediction[0][0] > 0.5
                        
                        if has_fod:
                            print(f"FOD detected on {part_type}!")
                            # Save flagged image
                            timestamp = int(time.time())
                            cv2.imwrite(f"data/flagged/fod_{part_type}_{timestamp}.jpg", roi)
                            # Log
                            with open('fod_log.txt', 'a') as f:
                                f.write(f"FOD detected on {part_type} at {time.ctime()}\n")
                            # Alert
                            cv2.putText(frame, f"FOD on {part_type}!", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
                        else:
                            print(f"{part_type} processed successfully - DONE")
                            # Log completion
                            with open(completed_log, 'a') as f:
                                f.write(f"{part_type} completed at {time.ctime()}\n")
                            # Visual confirmation
                            cv2.putText(frame, f"{part_type} OK", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
                    else:
                        print("Part unidentified - flagged for inspection")
                        # Save for manual review
                        timestamp = int(time.time())
                        cv2.imwrite(f"data/flagged/unidentified_{timestamp}.jpg", roi)
                        with open('fod_log.txt', 'a') as f:
                            f.write(f"Unidentified part at {time.ctime()}\n")
                        cv2.putText(frame, "UNKNOWN PART", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
        
        last_capture_time = current_time

    # Display frame
    cv2.imshow('Automated Assembly Line Inspection', frame)
    
    # Exit on 'q' press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()