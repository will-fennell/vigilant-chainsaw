# Automated Assembly Line Inspection System

This project implements a fully automated AI-powered inspection system using image processing and 3D laser technology for detecting Foreign Object Debris (FOD) and identifying parts at the end of an assembly line. The system uses Convolutional Neural Networks (CNN) to classify parts and detect defects.

## Features

- **Part Classification**: Identifies specific part types using trained AI models
- **FOD Detection**: Detects foreign object debris on identified parts
- **Automated Processing**: Fully automated with no user interaction except for flagged items
- **Real-Time Inspection**: Camera-based detection for parts passing through the assembly line
- **Quality Control Logging**: Logs completed parts and flags issues for review
- **PowerShell Compatibility**: Scripts can be run from PowerShell on Windows or cross-platform

## Setup

1. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Prepare training data:
   - For part classification: Place images of each part type in separate folders under `data/train/` (e.g., `data/train/part_A/`, `data/train/part_B/`)
   - For FOD detection: Place FOD images in `data/train/fod/` and clean images in `data/train/no_fod/`

3. Train the models:
   ```
   python train_part_classifier.py  # For part identification
   python train_fod.py              # For FOD detection
   ```
   or use the PowerShell script: `.\run_fod.ps1` and choose options 1 and 2.

4. Start automated inspection:
   ```
   python assembly_line_fod.py
   ```
   or use the PowerShell script: `.\run_fod.ps1` and choose option 4.

## How It Works

### Automated Inspection Process

1. **Part Detection**: Uses motion detection to identify when a part enters the inspection area
2. **Part Identification**: Classifies the part type using the trained part classifier
3. **FOD Check**: If part is identified with high confidence, checks for foreign object debris
4. **Automated Decision**:
   - If part identified and no FOD: Logs as "DONE" in `completed_parts.log`
   - If FOD detected or part unidentified: Flags for manual inspection, saves image to `data/flagged/`, logs in `fod_log.txt`

### Training Requirements

- **Part Classifier**: Requires images of each part type from various angles and lighting conditions
- **FOD Detector**: Requires examples of parts with and without FOD
- Both models need sufficient data (hundreds of images per class) for accurate performance

## Usage

### Directory Monitoring (Legacy)
- Place new images in `data/incoming/` for processing.
- The system will automatically detect FOD and move flagged images to `data/flagged/`.

### Automated Assembly Line Inspection
- Connect the 3D laser system's camera or a dedicated inspection camera
- The system runs continuously, processing parts as they pass through
- No user interaction required - parts are automatically checked off or flagged
- Press 'q' to quit the camera view

## Integration with 3D Laser System

- **2D Images**: If the 3D laser system provides 2D projections, they can be processed directly
- **Camera Feed**: The system interfaces with camera feeds for real-time inspection
- **3D Data**: For point cloud processing, additional libraries would be needed (e.g., Open3D, PCL)

## Logs and Reports

- `completed_parts.log`: Records successfully processed parts with timestamps
- `fod_log.txt`: Records flagged issues requiring inspection
- `data/flagged/`: Contains images of flagged parts for manual review

## Configuration

- Adjust `min_contour_area` in `assembly_line_fod.py` for part size detection
- Modify confidence thresholds for part identification and FOD detection
- Change camera index if using multiple cameras

## Notes

- The system uses CNN architectures for both classification and detection tasks
- For production use, consider GPU acceleration for faster processing
- Regular retraining with new data improves accuracy over time
- Integration with manufacturing execution systems (MES) can be added for full traceability