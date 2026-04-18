"""
Integration and Example Tests
"""

import unittest
import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from src import (
    ImagePreprocessor, PlateDetector, PlateExtractor,
    OCRRecognizer, ImageUtils, ValidationUtils
)


class TestEndToEnd(unittest.TestCase):
    """End-to-end system tests"""
    
    def test_system_initialization(self):
        """Test system component initialization"""
        preprocessor = ImagePreprocessor()
        detector = PlateDetector()
        extractor = PlateExtractor()
        recognizer = OCRRecognizer()
        
        self.assertIsNotNone(preprocessor)
        self.assertIsNotNone(detector)
        self.assertIsNotNone(extractor)
        self.assertIsNotNone(recognizer)
    
    def test_preprocessing_workflow(self):
        """Test preprocessing workflow"""
        preprocessor = ImagePreprocessor()
        
        # Create synthetic image
        test_image = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)
        
        # Run preprocessing
        result = preprocessor.preprocess_image(test_image)
        
        self.assertIsNotNone(result)
        self.assertEqual(result.dtype, np.uint8)


if __name__ == '__main__':
    unittest.main()
