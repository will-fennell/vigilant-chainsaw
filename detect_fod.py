import os
import shutil
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import cv2

# Define image dimensions
IMG_HEIGHT = 128
IMG_WIDTH = 128

# Load the trained model
model = load_model('fod_model.h5')

# Directories
incoming_dir = 'data/incoming'
flagged_dir = 'data/flagged'

class ImageHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory and event.src_path.lower().endswith(('.png', '.jpg', '.jpeg')):
            self.process_image(event.src_path)

    def process_image(self, img_path):
        # Load and preprocess the image
        img = image.load_img(img_path, target_size=(IMG_HEIGHT, IMG_WIDTH))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array /= 255.0

        # Predict
        prediction = model.predict(img_array)
        if prediction[0][0] > 0.5:  # Threshold for FOD detection
            print(f"FOD detected in {img_path}")
            # Move to flagged directory
            shutil.move(img_path, os.path.join(flagged_dir, os.path.basename(img_path)))
            # Log the detection
            with open('fod_log.txt', 'a') as f:
                f.write(f"FOD detected: {img_path}\n")
        else:
            print(f"No FOD in {img_path}")

if __name__ == "__main__":
    event_handler = ImageHandler()
    observer = Observer()
    observer.schedule(event_handler, incoming_dir, recursive=False)
    observer.start()
    print("Monitoring incoming images for FOD detection...")
    try:
        while True:
            pass
    except KeyboardInterrupt:
        observer.stop()
    observer.join()