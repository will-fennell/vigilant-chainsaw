# PowerShell script to run the FOD detection system

# Install Python dependencies (run this once)
# pip install -r requirements.txt

# To train the part classifier (run this first with training data in data/train/part_A, part_B, etc.)
# python train_part_classifier.py

# To train the FOD model (run with training data in data/train/fod and data/train/no_fod)
# python train_fod.py

# To start directory monitoring detection (monitor data/incoming for new images)
# python detect_fod.py

# To start automated assembly line inspection (uses camera for real-time part identification and FOD check)
# python assembly_line_fod.py

# Note: Place images in data/incoming to trigger processing
# Flagged images will be moved to data/flagged and logged in fod_log.txt
# Completed parts logged in completed_parts.log

Write-Host "Automated Assembly Line Inspection System"
Write-Host "1. Train part classifier"
Write-Host "2. Train FOD model"
Write-Host "3. Start directory monitoring detection"
Write-Host "4. Start automated assembly line inspection"
Write-Host "5. Run demo/simulation (no dependencies required)"
Write-Host "6. Run lightweight version (PIL only)"
$choice = Read-Host "Enter choice (1, 2, 3, 4, 5, or 6)"

if ($choice -eq "1") {
    python train_part_classifier.py
} elseif ($choice -eq "2") {
    python train_fod.py
} elseif ($choice -eq "3") {
    python detect_fod.py
} elseif ($choice -eq "4") {
    python assembly_line_fod.py
} elseif ($choice -eq "5") {
    python demo_mode.py
} elseif ($choice -eq "6") {
    python lightweight_version.py
} else {
    Write-Host "Invalid choice"
}