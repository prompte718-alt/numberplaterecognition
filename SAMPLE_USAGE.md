# Sample Image Usage Guide

## Using the System with Sample Images

### Step 1: Prepare Sample Images

Place your images in the `data/` directory:
```
data/
├── plate1.jpg
├── plate2.png
├── traffic_scene.jpg
└── ...
```

### Step 2: Process Single Image

```bash
python main.py --image data/plate1.jpg --save
```

**Output:**
- `output/plate1_detected.jpg` - Image with detected plates
- `output/plate1_plate_1.jpg` - Extracted plate region
- `output/results.json` - Recognition results

### Step 3: Batch Process All Images

```bash
python main.py --directory data --extension .jpg --save
```

### Step 4: View Results

Results are saved as JSON in `output/results.json`:

```json
[
  {
    "image_path": "data/sample.jpg",
    "status": "success",
    "plates_found": 1,
    "recognized_plates": [
      {
        "plate_number": 1,
        "text": "ABC1234",
        "confidence": "92.34%",
        "valid": true,
        "raw_text": "ABC1234"
      }
    ],
    "best_match": "ABC1234",
    "best_match_confidence": "92.34%",
    "processing_time": 1.23
  }
]
```

## Using Test Images

### Creating Test Images

For testing, you can create synthetic images:

```python
import cv2
import numpy as np

# Create a simple test image
img = np.ones((480, 640, 3), dtype=np.uint8) * 255
cv2.putText(img, "ABC1234", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 0), 3)
cv2.imwrite('data/test_plate.jpg', img)
```

### Sample Dataset Sources

Free datasets for testing:
- **OpenALPR**: https://github.com/openalpr
- **Kaggle**: https://kaggle.com/search?q=license+plate
- **GitHub**: Search for "license plate detection dataset"

## Image Requirements

For best results:
- **Resolution**: 640x480 or higher
- **Format**: JPG, PNG, BMP
- **Lighting**: Well-lit, minimal shadows
- **Angle**: Frontal plate view
- **Plate**: Clearly visible, not heavily obstructed

## Expected Results

- **High Quality Images**: 90%+ accuracy
- **Medium Quality**: 70-85% accuracy
- **Low Quality**: 40-60% accuracy

## Debugging

Enable debug output to see processing steps:

```bash
python main.py --image data/sample.jpg --save
```

This will print:
- Detected plates count
- OCR results for each plate
- Confidence scores
- Processing time

## Common Issues and Solutions

| Issue | Solution |
|-------|----------|
| No plates detected | Check image brightness/contrast |
| Low OCR accuracy | Improve image resolution |
| Processing slow | Use smaller images |
| Wrong detections | Adjust CANNY thresholds in config |

---

For more information, see README.md
