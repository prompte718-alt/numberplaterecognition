# API Reference

## Core Classes

### ImagePreprocessor

Handles image preprocessing operations.

```python
from src import ImagePreprocessor

preprocessor = ImagePreprocessor()

# Convert to grayscale
gray = preprocessor.convert_to_grayscale(image)

# Apply blur
blurred = preprocessor.apply_gaussian_blur(gray)

# Edge detection
edges = preprocessor.apply_canny_edge_detection(gray)

# Complete pipeline
processed = preprocessor.preprocess_image(image, use_clahe=True)
```

**Methods:**
- `convert_to_grayscale(image)` - Convert BGR to grayscale
- `apply_gaussian_blur(image, kernel_size=None, sigma=None)` - Gaussian blur
- `apply_bilateral_filter(image, diameter=9, sigma_color=75, sigma_space=75)` - Bilateral filter
- `apply_canny_edge_detection(image, threshold1=None, threshold2=None)` - Canny edge detection
- `apply_morphological_operations(image, kernel_size=None, operation='close', iterations=1)` - Morphological ops
- `apply_histogram_equalization(image)` - Standard histogram equalization
- `apply_adaptive_histogram_equalization(image, clip_limit=2.0, tile_size=(8, 8))` - CLAHE
- `preprocess_image(image, use_clahe=False)` - Complete preprocessing pipeline

---

### PlateDetector

Detects license plates in images.

```python
from src import PlateDetector

detector = PlateDetector()

# Detect plates
plates = detector.detect_plates(preprocessed_image)

# Draw detected plates
result = detector.draw_detected_plates(original_image)

# Get top plates
top_plates = detector.get_top_n_plates(n=3)
```

**Methods:**
- `detect_plates(image, use_edge_detection=True)` - Detect plates in image
- `draw_detected_plates(image, color=(0, 255, 0), thickness=2)` - Draw bounding boxes
- `get_top_n_plates(n=1)` - Get top N plates by area
- `find_contours(image)` - Find contours
- `is_valid_plate_candidate(properties)` - Validate plate candidate
- `get_contour_properties(contour)` - Extract contour properties

**Returns:**
```python
[
    {
        'bbox': (x, y, w, h),
        'contour': contour_array,
        'area': pixel_area,
        'aspect_ratio': float
    },
    ...
]
```

---

### PlateExtractor

Extracts and processes plate regions.

```python
from src import PlateExtractor

extractor = PlateExtractor()

# Extract and process single plate
plate = extractor.extract_and_process_plate(image, bbox)

# Extract multiple plates
plates = extractor.extract_multiple_plates(image, [bbox1, bbox2])
```

**Methods:**
- `extract_and_process_plate(original_image, bbox, preprocess_steps=None)` - Extract and process
- `extract_multiple_plates(original_image, bboxes)` - Extract multiple plates
- `crop_plate_region(image, bbox, padding=None)` - Crop plate region
- `apply_thresholding(image, method=None, threshold_value=None)` - Apply thresholding
- `denoise_plate(image, method='bilateral')` - Denoise image
- `resize_plate(image, target_height=100)` - Resize to standard height
- `enhance_contrast(image)` - Enhance contrast
- `get_extracted_plates()` - Get all extracted plates

---

### OCRRecognizer

Recognizes text in license plates.

```python
from src import OCRRecognizer

recognizer = OCRRecognizer()

# Process with confidence
result = recognizer.process_with_confidence(plate_image)

# Get best result
best = recognizer.get_best_result()

# Batch recognize
results = recognizer.batch_recognize([plate1, plate2])
```

**Methods:**
- `extract_text(plate_image, raw=False)` - Extract text
- `process_with_confidence(plate_image)` - Extract with confidence scoring
- `batch_recognize(plate_images)` - Recognize multiple plates
- `get_best_result(min_confidence=None)` - Get best result
- `get_all_results()` - Get all results
- `clean_text(text)` - Clean and normalize text
- `validate_format(text, pattern=None)` - Validate format

**Returns:**
```python
{
    'raw_text': 'ABC123 4',
    'cleaned_text': 'ABC1234',
    'confidence': 92.34,
    'valid': True,
    'char_confidences': [('A', 95), ('B', 92), ...]
}
```

---

## Utility Classes

### ImageUtils
- `load_image(image_path)` - Load image from file
- `save_image(image, output_path, filename)` - Save image
- `resize_image(image, width=None, height=None, aspect_ratio=None)` - Resize with aspect ratio
- `convert_color_space(image, conversion)` - Convert color space
- `display_image(image, title='Image', wait_ms=0)` - Display in window

### FileUtils
- `create_directory(directory_path)` - Create directory
- `list_files(directory, extension=None)` - List files
- `save_results(results, output_path, filename='results.json')` - Save JSON results

### VideoUtils
- `get_video_properties(video_path)` - Get video properties
- `create_video_writer(output_path, filename, fps, frame_size, codec='mp4v')` - Create writer

### TimingUtils
- `get_timestamp()` - Get timestamp string
- `get_filename_timestamp()` - Get filename-safe timestamp
- `calculate_fps(frame_count, elapsed_time)` - Calculate FPS

### ValidationUtils
- `is_valid_image_path(file_path)` - Validate image file
- `is_valid_video_path(file_path)` - Validate video file
- `check_tesseract_installation()` - Check Tesseract

---

## Main Application Classes

### NumberPlateRecognitionSystem

Complete image recognition system.

```python
system = NumberPlateRecognitionSystem(debug=True)

# Process single image
result = system.process_image('image.jpg', save_outputs=True)

# Process batch
results = system.process_batch('directory/', extension='.jpg')

# Get results
all_results = system.get_results()

# Save and print
system.save_results()
system.print_summary()
```

### VideoPlateRecognition

Video and webcam processing.

```python
processor = VideoPlateRecognition(debug=True)

# Process video
result = processor.process_video('video.mp4', output_video=True)

# Process webcam
result = processor.process_webcam(duration_seconds=30)
```

---

## Configuration

All settings in `src/config.py`:

```python
# Image Processing
GRAYSCALE_ENABLED = True
GAUSSIAN_BLUR_KERNEL = (5, 5)
CANNY_THRESHOLD_1 = 100
CANNY_THRESHOLD_2 = 200

# Plate Detection
MIN_PLATE_AREA = 500
MAX_PLATE_AREA = 30000
PLATE_ASPECT_RATIO_MIN = 2.0
PLATE_ASPECT_RATIO_MAX = 6.0

# OCR
OCR_LANGUAGE = 'eng'
MIN_CONFIDENCE_SCORE = 60
PLATE_FORMAT_PATTERN = r'^[A-Z0-9]{2,10}$'

# Processing
PROCESS_VIDEO_FPS_SKIP = 5
ENABLE_DEBUG_OUTPUT = True
```

---

## Examples

### Basic Usage
```python
from src import NumberPlateRecognitionSystem

system = NumberPlateRecognitionSystem()
result = system.process_image('car.jpg')
print(f"Plate: {result['best_match']}")
```

### Custom Preprocessing
```python
from src import ImagePreprocessor, ImageUtils

preprocessor = ImagePreprocessor()
image = ImageUtils.load_image('car.jpg')

# Custom steps
gray = preprocessor.convert_to_grayscale(image)
clahe = preprocessor.apply_adaptive_histogram_equalization(gray)
edges = preprocessor.apply_canny_edge_detection(clahe)
```

### Batch Processing
```python
system = NumberPlateRecognitionSystem()
results = system.process_batch('images/')

for r in results:
    if r['best_match']:
        print(f"{r['image_path']}: {r['best_match']}")
```

---

## Error Handling

```python
try:
    system = NumberPlateRecognitionSystem()
    result = system.process_image('image.jpg')
    
    if result is None:
        print("Processing failed")
    elif result['status'] == 'no_plates_detected':
        print("No plates found")
    elif result['best_match']:
        print(f"Found: {result['best_match']}")
        
except Exception as e:
    print(f"Error: {str(e)}")
```
