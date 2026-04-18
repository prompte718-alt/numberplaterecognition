"""
Unit Tests for Number Plate Recognition System
"""

import unittest
import cv2
import numpy as np
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.preprocessor import ImagePreprocessor
from src.plate_detector import PlateDetector
from src.plate_extractor import PlateExtractor
from src.ocr_recognizer import OCRRecognizer
from src.utils import ImageUtils, FileUtils, ValidationUtils


class TestImagePreprocessor(unittest.TestCase):
    """Test image preprocessing functions"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.preprocessor = ImagePreprocessor()
        # Create a dummy image
        self.test_image = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)
    
    def test_convert_to_grayscale(self):
        """Test grayscale conversion"""
        gray = self.preprocessor.convert_to_grayscale(self.test_image)
        self.assertEqual(len(gray.shape), 2)
        self.assertEqual(gray.shape, (480, 640))
    
    def test_apply_gaussian_blur(self):
        """Test Gaussian blur"""
        gray = cv2.cvtColor(self.test_image, cv2.COLOR_BGR2GRAY)
        blurred = self.preprocessor.apply_gaussian_blur(gray)
        self.assertEqual(blurred.shape, gray.shape)
    
    def test_apply_canny_edge_detection(self):
        """Test Canny edge detection"""
        gray = cv2.cvtColor(self.test_image, cv2.COLOR_BGR2GRAY)
        edges = self.preprocessor.apply_canny_edge_detection(gray)
        self.assertEqual(edges.shape, gray.shape)


class TestPlateDetector(unittest.TestCase):
    """Test plate detection functions"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.detector = PlateDetector()
    
    def test_get_contour_properties(self):
        """Test contour property extraction"""
        # Create a simple rectangle contour
        rect = np.array([[0, 0], [100, 0], [100, 50], [0, 50]], dtype=np.int32)
        properties = self.detector.get_contour_properties(rect)
        
        self.assertIn('area', properties)
        self.assertIn('bbox', properties)
        self.assertIn('aspect_ratio', properties)
        self.assertGreater(properties['area'], 0)


class TestOCRRecognizer(unittest.TestCase):
    """Test OCR functions"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.recognizer = OCRRecognizer()
    
    def test_clean_text(self):
        """Test text cleaning"""
        text = "ABC123@#$"
        cleaned = self.recognizer.clean_text(text)
        self.assertEqual(cleaned, "ABC123")
    
    def test_validate_format(self):
        """Test format validation"""
        valid = "ABC1234"
        invalid = "!!!@@##"
        
        self.assertTrue(self.recognizer.validate_format(valid))
        self.assertFalse(self.recognizer.validate_format(invalid))


class TestUtils(unittest.TestCase):
    """Test utility functions"""
    
    def test_is_valid_image_path(self):
        """Test image path validation"""
        # This will fail as files don't exist, but tests the logic
        self.assertFalse(ValidationUtils.is_valid_image_path('/nonexistent/image.jpg'))
    
    def test_is_valid_video_path(self):
        """Test video path validation"""
        self.assertFalse(ValidationUtils.is_valid_video_path('/nonexistent/video.mp4'))


class TestIntegration(unittest.TestCase):
    """Integration tests"""
    
    def test_preprocessing_pipeline(self):
        """Test complete preprocessing pipeline"""
        preprocessor = ImagePreprocessor()
        test_image = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)
        
        result = preprocessor.preprocess_image(test_image)
        self.assertIsNotNone(result)
        self.assertEqual(len(result.shape), 2)


if __name__ == '__main__':
    unittest.main()
