# Number Plate Recognition System

An AI-powered system that detects vehicle number plates from images or video streams and extracts the alphanumeric license number using computer vision and OCR techniques.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Performance Metrics](#performance-metrics)
- [Troubleshooting](#troubleshooting)
- [Future Enhancements](#future-enhancements)

## 🎯 Overview

The Number Plate Recognition System is an intermediate-level computer vision project that implements a complete pipeline for:

1. **Detecting** vehicle license plates in images or video streams
2. **Extracting** text from detected plates using Tesseract OCR
3. **Validating** extracted text against known plate formats
4. **Processing** real-time video feeds efficiently

### Domain
Computer Vision & Optical Character Recognition (OCR)

### Difficulty Level
Intermediate

## ✨ Features

- **Automatic Number Plate Detection**: Identifies license plate regions using contour analysis
- **Real-time OCR Extraction**: Extracts alphanumeric characters with confidence scoring
- **Multi-source Support**: Processes images, video files, and webcam streams
- **Noise Reduction**: Advanced image preprocessing for accuracy under various conditions
- **Format Validation**: Basic validation of license plate format
- **Batch Processing**: Process multiple images in one operation
- **Intermediate Results**: Save detected plates and preprocessing steps
- **Confidence Scoring**: Track OCR confidence levels for each extraction
- **Debug Output**: Comprehensive logging for debugging and analysis

## 🏗️ System Architecture

### Processing Pipeline

```
INPUT (Image/Video)
    ↓
1. PREPROCESSING
   - Convert to grayscale
   - Bilateral filtering (noise reduction)
   - Histogram equalization/CLAHE
   - Morphological operations
    ↓
2. PLATE DETECTION
   - Canny edge detection
   - Dilate to connect lines
   - Find contours
   - Filter by size & aspect ratio
   - Sort by area
    ↓
3. PLATE EXTRACTION
   - Crop detected region with padding
   - Denoise plate area
   - Apply adaptive thresholding
   - Resize to standard height
   ↓
4. TEXT RECOGNITION (OCR)
   - Tesseract OCR processing
   - Character confidence scoring
   - Text cleaning (remove noise)
   - Format validation
    ↓
OUTPUT (License Plate Number + Metadata)
```

## 📦 Tech Stack

### Programming Language
- **Python** 3.7+

### Core Libraries
- **OpenCV** (4.8.1.78): Computer vision and image processing
- **NumPy** (1.24.3): Numerical computing
- **Tesseract OCR**: Text recognition engine
- **imutils** (0.5.4): Image processing utilities
- **Pillow** (10.0.0): Image handling
- **scikit-image** (0.21.0): Image processing algorithms

### Tools Required
- Tesseract Engine (separate installation required)
- VS Code or PyCharm (IDE)
- Python pip package manager

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager
- Tesseract OCR engine

### Step 1: Install Tesseract

**Windows:**
1. Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer (default path: `C:\Program Files\Tesseract-OCR`)
3. Verify installation in command prompt:
   ```bash
   tesseract --version
   ```

**macOS:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### Step 2: Install Python Dependencies

1. Navigate to project directory:
   ```bash
   cd number_plate_recognition
   ```

2. Create virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

4. (Windows only) Set Tesseract path in Python:
   ```python
   import pytesseract
   pytesseract.pytesseract.pytesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
   ```

## 💻 Usage

### Image Processing

#### Process Single Image
```bash
python main.py --image path/to/image.jpg --save
```

**Options:**
- `--image, -i`: Path to image file
- `--save`: Save detected plates and preprocessing results
- `--no-debug`: Disable debug output

#### Process Directory
```bash
python main.py --directory path/to/images --extension .jpg --save
```

**Options:**
- `--directory, -d`: Directory containing images
- `--extension, -e`: File extension to process (default: .jpg)

#### Example
```bash
# Process single image with output
python main.py -i ./data/sample.jpg --save

# Process all PNG images in directory
python main.py -d ./data --extension .png --save
```

### Video Processing

#### Process Video File
```bash
python video_main.py --video path/to/video.mp4 --output-video
```

**Options:**
- `--video, -v`: Path to video file
- `--output-video`: Save output video with detected plates
- `--skip-frames`: Process every nth frame (default: 5)
- `--no-debug`: Disable debug output

#### Webcam Processing
```bash
python video_main.py --webcam --duration 30
```

**Options:**
- `--webcam, -w`: Use webcam as input
- `--duration, -d`: Capture duration in seconds (default: 30)

#### Examples
```bash
# Process video and save output
python video_main.py -v ./data/traffic.mp4 --output-video

# Use webcam for 60 seconds
python video_main.py --webcam --duration 60

# Process every 10th frame
python video_main.py -v ./data/video.mp4 --skip-frames 10
```

## 📁 Project Structure

```
number_plate_recognition/
├── src/
│   ├── __init__.py                 # Package initialization
│   ├── config.py                   # Configuration settings
│   ├── preprocessor.py             # Image preprocessing module
│   ├── plate_detector.py           # Plate detection module
│   ├── plate_extractor.py          # Plate extraction module
│   ├── ocr_recognizer.py           # OCR text recognition module
│   └── utils.py                    # Utility functions
├── tests/
│   ├── __init__.py
│   ├── test_system.py              # Unit tests
│   └── test_integration.py         # Integration tests
├── data/                           # Input images/videos directory
├── models/                         # Pre-trained models (future)
├── output/                         # Output results directory
├── main.py                         # Image processing entry point
├── video_main.py                   # Video processing entry point
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## ⚙️ Configuration

Edit `src/config.py` to customize system behavior:

### Image Processing
```python
GRAYSCALE_ENABLED = True                    # Convert to grayscale
GAUSSIAN_BLUR_KERNEL = (5, 5)              # Blur kernel size
CANNY_THRESHOLD_1 = 100                     # Canny lower threshold
CANNY_THRESHOLD_2 = 200                     # Canny upper threshold
```

### Plate Detection
```python
MIN_PLATE_AREA = 500                        # Minimum plate area (pixels)
MAX_PLATE_AREA = 30000                      # Maximum plate area (pixels)
MIN_PLATE_WIDTH = 10                        # Minimum plate width
MIN_PLATE_HEIGHT = 5                        # Minimum plate height
PLATE_ASPECT_RATIO_MIN = 2.0               # Aspect ratio constraints
PLATE_ASPECT_RATIO_MAX = 6.0
```

### OCR Settings
```python
OCR_LANGUAGE = 'eng'                        # Language code
MIN_CONFIDENCE_SCORE = 60                   # Min confidence threshold
```

### Video Processing
```python
PROCESS_VIDEO_FPS_SKIP = 5                  # Process every nth frame
SAVE_INTERMEDIATE_RESULTS = False           # Save all results
ENABLE_DEBUG_OUTPUT = True                  # Debug logging
```

## 📊 Performance Metrics

### Expected Accuracy
- **Detection Accuracy**: 85-95% (depends on image quality)
- **OCR Accuracy**: 80-90% (with clean plates)
- **Processing Time**: 100-500ms per image (varies by resolution)

### Factors Affecting Performance
1. **Image Quality**: Higher quality = better accuracy
2. **Lighting Conditions**: Good lighting improves detection
3. **Plate Angle**: Frontal angles work best
4. **Plate Format**: System optimized for standard formats
5. **Hardware**: GPU acceleration not currently implemented

## 🔧 Troubleshooting

### Common Issues

#### 1. "Tesseract is not installed" Error
**Solution:**
- Install Tesseract from official repository
- Set path: `pytesseract.pytesseract_cmd = r'path/to/tesseract.exe'`

#### 2. "No plates detected"
**Solutions:**
- Improve image lighting and contrast
- Adjust CANNY_THRESHOLD values in config.py
- Ensure plate is clearly visible in frame
- Try different preprocessing parameters

#### 3. Low OCR Accuracy
**Solutions:**
- Increase image resolution
- Adjust thresholding method in config
- Use bilateral filter instead of Gaussian
- Fine-tune aspect ratio constraints

#### 4. Out of Memory
**Solutions:**
- Process video with higher frame skip rate
- Reduce image resolution
- Process in batches instead of all at once

#### 5. Slow Processing
**Solutions:**
- Reduce image resolution
- Increase skip_frames for video
- Disable intermediate result saving
- Use edge detection instead of morphological operations

## 🚀 Usage Examples

### Example 1: Process Single Image
```python
from src import NumberPlateRecognitionSystem

system = NumberPlateRecognitionSystem(debug=True)
result = system.process_image('path/to/image.jpg', save_outputs=True)

if result['status'] == 'success':
    print(f"License plate: {result['best_match']}")
    print(f"Confidence: {result['best_match_confidence']}")
```

### Example 2: Batch Processing
```python
from src import NumberPlateRecognitionSystem

system = NumberPlateRecognitionSystem()
results = system.process_batch('path/to/images_directory')

for result in results:
    if result['best_match']:
        print(f"{result['image_path']}: {result['best_match']}")

system.save_results('output/batch_results.json')
```

### Example 3: Custom Preprocessing
```python
from src import ImagePreprocessor, ImageUtils

preprocessor = ImagePreprocessor()
image = ImageUtils.load_image('path/to/image.jpg')

# Custom preprocessing steps
processed = image.copy()
processed = preprocessor.apply_bilateral_filter(processed)
processed = preprocessor.apply_adaptive_histogram_equalization(processed)
```

## 📈 Evaluation Metrics

The system tracks several metrics:

1. **Detection Accuracy**: Ratio of correctly detected plates
2. **OCR Accuracy**: Ratio of correctly recognized characters
3. **Processing Time**: Milliseconds per frame/image
4. **False Positive Rate**: Incorrect detections
5. **Confidence Scores**: Average OCR confidence per plate

Results are saved in `output/results.json`

## 🔮 Future Enhancements

### Short Term
- [ ] Support for multi-language plates
- [ ] Database integration for vehicle lookup
- [ ] Web dashboard for monitoring
- [ ] REST API for cloud deployment

### Medium Term
- [ ] Deep learning-based detection (YOLO, SSD)
- [ ] Support for different plate formats (motorcycle, commercial)
- [ ] GPU acceleration with CUDA
- [ ] Mobile app integration

### Long Term
- [ ] Real-time vehicle tracking across frames
- [ ] Automatic number plate masking for privacy
- [ ] Integration with traffic systems
- [ ] Cloud-based deployment

## 📝 License

This project is educational material for computer vision and OCR learning.

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

1. Enhance detection accuracy
2. Optimize performance
3. Add new preprocessing techniques
4. Improve OCR post-processing
5. Add more test cases
6. Improve documentation

## 📚 References

- OpenCV Documentation: https://docs.opencv.org/
- Tesseract OCR: https://github.com/UB-Mannheim/tesseract
- Computer Vision Basics: https://en.wikipedia.org/wiki/Computer_vision
- Image Processing: https://en.wikipedia.org/wiki/Digital_image_processing

## 🎓 Learning Outcomes

By completing this project, you will learn:

1. **Computer Vision Fundamentals**
   - Image processing pipelines
   - Edge detection algorithms
   - Contour analysis and filtering
   - Image preprocessing techniques

2. **OCR Implementation**
   - Tesseract integration
   - Confidence scoring
   - Text validation
   - Post-processing techniques

3. **Software Engineering**
   - Modular code design
   - Configuration management
   - Error handling
   - Batch processing

4. **Performance Optimization**
   - Frame skipping
   - Memory management
   - Processing pipeline optimization

## 📧 Support

For questions or issues:
1. Check the Troubleshooting section
2. Review configuration settings
3. Consult OpenCV/Tesseract documentation
4. Test with sample images first

---

**Version**: 1.0.0  
**Last Updated**: 2026  
**Status**: Production Ready
