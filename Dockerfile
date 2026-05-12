FROM python:3.11-slim

WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Create necessary directories
RUN mkdir -p data/train/fod data/train/no_fod data/incoming data/flagged

# Default command
CMD ["python", "assembly_line_fod.py"]