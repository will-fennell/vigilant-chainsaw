# How to Run Without Dependencies

There are several ways to test the FOD detection system without installing heavy dependencies like TensorFlow, OpenCV, etc.

## Option 1: Demo/Simulation Mode (No Dependencies)
**Best for**: Quick testing, demonstrations, understanding workflow

This simulates the entire system without any external dependencies installed.

```powershell
python demo_mode.py
```

What it does:
- Simulates 10 parts passing through the assembly line
- Randomly assigns part types (Engine Block, Gear Housing, etc.)
- Simulates FOD detection with realistic probabilities
- Shows flagged vs. completed parts
- No installation required at all

**Try this first!**

---

## Option 2: Lightweight Version (PIL Only)
**Best for**: Testing with real images, minimal dependencies

Only requires Pillow library (lightweight image library), no ML frameworks.

```bash
pip install pillow watchdog
python lightweight_version.py
```

What it does:
- Processes images from `data/incoming/` folder
- Uses basic image properties for detection
- Flags suspicious images (too small, corrupted, etc.)
- Only 2 lightweight dependencies needed

---

## Option 3: Docker Container
**Best for**: Complete isolated environment, no conflicts

All dependencies included in a container, nothing installed on your machine.

### Install Docker
- Windows/Mac: Download [Docker Desktop](https://www.docker.com/products/docker-desktop)
- Linux: `sudo apt-get install docker.io docker-compose`

### Run with Docker
```bash
docker-compose up --build
```

What it does:
- Creates a container with all dependencies installed
- Runs the system inside the container
- Your machine stays clean, no dependency conflicts
- Can easily share with others

---

## Option 4: Google Colab (Cloud-Based)
**Best for**: Free testing without any local installation

1. Go to [Google Colab](https://colab.research.google.com/)
2. Create new notebook
3. Paste this code:

```python
# Install dependencies
!pip install -r https://raw.githubusercontent.com/your-repo/requirements.txt

# Clone your repo
!git clone https://github.com/your-repo/fod-system.git
%cd fod-system

# Run demo
!python demo_mode.py
```

What it does:
- Everything runs in cloud (Google's servers)
- Free GPU access available
- No installation needed on your machine
- Can save notebooks

---

## Comparison Table

| Option | Dependencies | Setup Time | Best For | Cost |
|--------|-------------|-----------|----------|------|
| Demo Mode | None | Instant | Testing workflow | Free |
| Lightweight | Pillow, Watchdog | 1 min | Testing with images | Free |
| Docker | Docker | 5 min | Production-like | Free |
| Google Colab | None | 2 min | Cloud testing | Free |
| Full System | TensorFlow, OpenCV, etc. | 10+ min | Production ML | Free |

---

## Quick Start

### To see the system in action RIGHT NOW:
```bash
python demo_mode.py
```

No installation, no waiting, see the workflow immediately!

### To test with lightweight version:
```bash
pip install pillow watchdog
python lightweight_version.py
```

### To use the full system later:
```bash
pip install -r requirements.txt
python train_part_classifier.py
python assembly_line_fod.py
```

---

## Next Steps

1. **Start with Demo Mode** - Understand the workflow
2. **Try Lightweight Version** - Test with real images if you have them
3. **Scale to Docker** - When ready for isolated testing
4. **Deploy Full System** - Install ML libraries when you want production ML

---

## Questions?

Each mode shows you what the system does. Start with demo mode - it requires literally nothing to install!