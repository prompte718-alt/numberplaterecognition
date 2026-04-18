"""
Plate Extraction Module
Extracts and enhances detected license plate regions
"""

import cv2
import numpy as np
from .config import (
    PLATE_THRESHOLD_VALUE, PLATE_THRESHOLD_TYPE, PLATE_PADDING,
    ENABLE_DEBUG_OUTPUT
)


class PlateExtractor:
    """Extracts and processes license plate regions"""
    
    def __init__(self):
        self.extracted_plates = []
    
    @staticmethod
    def crop_plate_region(image, bbox, padding=None):
        """
        Crop plate region from image
        
        Args:
            image: Original image
            bbox: Bounding box (x, y, w, h)
            padding: Extra padding around plate
        
        Returns:
            Cropped plate image
        """
        padding = padding or PLATE_PADDING
        x, y, w, h = bbox
        
        # Add padding
        x1 = max(0, x - padding)
        y1 = max(0, y - padding)
        x2 = min(image.shape[1], x + w + padding)
        y2 = min(image.shape[0], y + h + padding)
        
        return image[y1:y2, x1:x2]
    
    @staticmethod
    def apply_thresholding(image, method=None, threshold_value=None):
        """
        Apply thresholding to plate image
        
        Args:
            image: Plate image
            method: 'binary', 'adaptive', 'otsu'
            threshold_value: Threshold value for binary
        
        Returns:
            Thresholded image
        """
        method = method or PLATE_THRESHOLD_TYPE
        threshold_value = threshold_value or PLATE_THRESHOLD_VALUE
        
        if method == 'binary':
            _, thresh = cv2.threshold(image, threshold_value, 255, cv2.THRESH_BINARY)
        elif method == 'otsu':
            _, thresh = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        elif method == 'adaptive':
            thresh = cv2.adaptiveThreshold(image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                          cv2.THRESH_BINARY, 11, 2)
        else:
            thresh = image
        
        return thresh
    
    @staticmethod
    def denoise_plate(image, method='bilateral'):
        """
        Denoise the plate image
        
        Args:
            image: Plate image
            method: 'bilateral', 'morphological', 'median'
        
        Returns:
            Denoised image
        """
        if method == 'bilateral':
            return cv2.bilateralFilter(image, 11, 17, 17)
        elif method == 'median':
            return cv2.medianBlur(image, 5)
        elif method == 'morphological':
            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
            return cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel)
        return image
    
    @staticmethod
    def resize_plate(image, target_height=100):
        """
        Resize plate to standard height
        
        Args:
            image: Plate image
            target_height: Target height in pixels
        
        Returns:
            Resized image
        """
        h, w = image.shape[:2]
        aspect_ratio = w / h
        target_width = int(target_height * aspect_ratio)
        
        return cv2.resize(image, (target_width, target_height), interpolation=cv2.INTER_CUBIC)
    
    @staticmethod
    def enhance_contrast(image):
        """
        Enhance contrast of plate image
        
        Args:
            image: Plate image
        
        Returns:
            Contrast-enhanced image
        """
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        return clahe.apply(image)
    
    def extract_and_process_plate(self, original_image, bbox, preprocess_steps=None):
        """
        Extract plate region and apply processing steps
        
        Args:
            original_image: Original image
            bbox: Bounding box of plate
            preprocess_steps: List of preprocessing steps to apply
        
        Returns:
            Processed plate image
        """
        # Default preprocessing steps
        if preprocess_steps is None:
            preprocess_steps = ['crop', 'denoise', 'enhance', 'resize', 'threshold']
        
        plate = original_image.copy()
        
        for step in preprocess_steps:
            if step == 'crop':
                plate = self.crop_plate_region(plate, bbox)
            elif step == 'denoise':
                plate = self.denoise_plate(plate)
            elif step == 'enhance':
                if len(plate.shape) == 2:  # Grayscale
                    plate = self.enhance_contrast(plate)
            elif step == 'resize':
                plate = self.resize_plate(plate)
            elif step == 'threshold':
                if len(plate.shape) == 2:  # Grayscale
                    plate = self.apply_thresholding(plate, method='adaptive')
        
        self.extracted_plates.append(plate)
        
        if ENABLE_DEBUG_OUTPUT:
            print(f"[DEBUG] Extracted and processed plate: {plate.shape}")
        
        return plate
    
    def extract_multiple_plates(self, original_image, bboxes):
        """
        Extract multiple plate regions
        
        Args:
            original_image: Original image
            bboxes: List of bounding boxes
        
        Returns:
            List of processed plate images
        """
        self.extracted_plates = []
        
        for bbox in bboxes:
            plate = self.extract_and_process_plate(original_image, bbox)
            self.extracted_plates.append(plate)
        
        return self.extracted_plates
    
    def get_extracted_plates(self):
        """Get all extracted plates"""
        return self.extracted_plates
