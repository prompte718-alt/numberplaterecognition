"""
Configuration settings for the Number Plate Recognition System
"""

# Image Processing Parameters
GRAYSCALE_ENABLED = True
GAUSSIAN_BLUR_KERNEL = (5, 5)
GAUSSIAN_BLUR_SIGMA = 0
CANNY_THRESHOLD_1 = 100
CANNY_THRESHOLD_2 = 200
MORPH_KERNEL_SIZE = (5, 5)

# Plate Detection Parameters
MIN_PLATE_AREA = 500
MAX_PLATE_AREA = 30000
MIN_PLATE_WIDTH = 10
MIN_PLATE_HEIGHT = 5
PLATE_ASPECT_RATIO_MIN = 2.0
PLATE_ASPECT_RATIO_MAX = 6.0

# Plate Extraction Parameters
PLATE_THRESHOLD_VALUE = 150
PLATE_THRESHOLD_TYPE = 'binary'  # 'binary', 'adaptive'
PLATE_PADDING = 10

# OCR Parameters
OCR_LANGUAGE = 'eng'
OCR_CONFIG = '--psm 8 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
MIN_CONFIDENCE_SCORE = 60

# File Paths
DATA_DIRECTORY = 'data/'
OUTPUT_DIRECTORY = 'output/'
MODELS_DIRECTORY = 'models/'

# Processing Options
PROCESS_VIDEO_FPS_SKIP = 5  # Process every nth frame in video
ENABLE_DEBUG_OUTPUT = True
SAVE_INTERMEDIATE_RESULTS = False

# Validation Patterns
PLATE_FORMAT_PATTERN = r'^[A-Z0-9]{2,10}$'  # Basic alphanumeric pattern
VEHICLE_TYPES = {
    'car': 'CAR',
    'truck': 'TRUCK',
    'bike': 'BIKE',
    'bus': 'BUS'
}
