# Number Plate Recognition - Quick Start Guide

## Installation

1. **Install Tesseract OCR** (required)
   - Download from: https://github.com/UB-Mannheim/tesseract/wiki
   - Or: `brew install tesseract` (macOS)
   - Or: `sudo apt-get install tesseract-ocr` (Linux)

2. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Basic Usage

### Process Single Image
```bash
python main.py --image path/to/image.jpg --save
```

### Process Directory
```bash
python main.py --directory path/to/images --extension .jpg
```

### Process Video
```bash
python video_main.py --video path/to/video.mp4 --output-video
```

### Use Webcam
```bash
python video_main.py --webcam --duration 30
```

## Output

Results are saved in the `output/` directory:
- Detected plates visualization
- Extracted plate images
- OCR results as JSON

## Python API Example

```python
from src import NumberPlateRecognitionSystem

# Initialize
system = NumberPlateRecognitionSystem(debug=True)

# Process image
result = system.process_image('image.jpg')

# Print results
if result['best_match']:
    print(f"License Plate: {result['best_match']}")
```

## Troubleshooting

1. **Tesseract not found?**
   - Set path: `pytesseract.pytesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'`

2. **No plates detected?**
   - Check image quality and lighting
   - Adjust CANNY_THRESHOLD in config.py

3. **Low OCR accuracy?**
   - Ensure plates are clearly visible
   - Try different preprocessing methods

See README.md for complete documentation.
