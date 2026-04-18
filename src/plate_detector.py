"""
Plate Detection Module
Detects vehicle number plates from preprocessed images
"""

import cv2
import numpy as np
from .config import (
    MIN_PLATE_AREA, MAX_PLATE_AREA, MIN_PLATE_WIDTH, MIN_PLATE_HEIGHT,
    PLATE_ASPECT_RATIO_MIN, PLATE_ASPECT_RATIO_MAX, CANNY_THRESHOLD_1,
    CANNY_THRESHOLD_2, ENABLE_DEBUG_OUTPUT
)


class PlateDetector:
    """Detects license plates in images"""
    
    def __init__(self):
        self.detected_plates = []
    
    @staticmethod
    def find_contours(image):
        """
        Find contours in image
        
        Args:
            image: Binary image
        
        Returns:
            List of contours
        """
        contours, _ = cv2.findContours(image, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        return contours
    
    @staticmethod
    def get_contour_properties(contour):
        """
        Get properties of a contour
        
        Args:
            contour: A single contour
        
        Returns:
            Dictionary with contour properties
        """
        area = cv2.contourArea(contour)
        x, y, w, h = cv2.boundingRect(contour)
        aspect_ratio = float(w) / h if h > 0 else 0
        
        return {
            'area': area,
            'bbox': (x, y, w, h),
            'aspect_ratio': aspect_ratio,
            'width': w,
            'height': h,
            'contour': contour
        }
    
    @staticmethod
    def is_valid_plate_candidate(properties):
        """
        Check if contour is a valid plate candidate
        
        Args:
            properties: Dictionary of contour properties
        
        Returns:
            Boolean indicating if valid
        """
        area = properties['area']
        aspect_ratio = properties['aspect_ratio']
        width = properties['width']
        height = properties['height']
        
        # Check area constraints
        if not (MIN_PLATE_AREA <= area <= MAX_PLATE_AREA):
            return False
        
        # Check dimension constraints
        if width < MIN_PLATE_WIDTH or height < MIN_PLATE_HEIGHT:
            return False
        
        # Check aspect ratio
        if not (PLATE_ASPECT_RATIO_MIN <= aspect_ratio <= PLATE_ASPECT_RATIO_MAX):
            return False
        
        return True
    
    def detect_plates(self, image, use_edge_detection=True):
        """
        Detect license plates in image
        
        Args:
            image: Preprocessed grayscale image
            use_edge_detection: Use edge detection for better results
        
        Returns:
            List of detected plate candidates with bounding boxes
        """
        self.detected_plates = []
        
        # Apply edge detection if enabled
        if use_edge_detection:
            edges = cv2.Canny(image, CANNY_THRESHOLD_1, CANNY_THRESHOLD_2)
            search_image = edges
        else:
            # Apply thresholding
            _, search_image = cv2.threshold(image, 150, 255, cv2.THRESH_BINARY)
        
        # Dilate to connect broken lines
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
        dilated = cv2.dilate(search_image, kernel, iterations=2)
        
        # Find contours
        contours = self.find_contours(dilated)
        
        # Filter and store valid plates
        for contour in contours:
            properties = self.get_contour_properties(contour)
            
            if self.is_valid_plate_candidate(properties):
                self.detected_plates.append({
                    'bbox': properties['bbox'],
                    'contour': properties['contour'],
                    'area': properties['area'],
                    'aspect_ratio': properties['aspect_ratio']
                })
        
        # Sort by area (largest first)
        self.detected_plates.sort(key=lambda x: x['area'], reverse=True)
        
        if ENABLE_DEBUG_OUTPUT:
            print(f"[DEBUG] Detected {len(self.detected_plates)} plate candidates")
        
        return self.detected_plates
    
    def draw_detected_plates(self, image, color=(0, 255, 0), thickness=2):
        """
        Draw bounding boxes for detected plates
        
        Args:
            image: Original image
            color: Color of bounding box (BGR)
            thickness: Thickness of lines
        
        Returns:
            Image with drawn rectangles
        """
        result = image.copy()
        
        for i, plate in enumerate(self.detected_plates):
            x, y, w, h = plate['bbox']
            cv2.rectangle(result, (x, y), (x + w, y + h), color, thickness)
            cv2.putText(result, f"Plate {i+1}", (x, y - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, thickness)
        
        return result
    
    def get_top_n_plates(self, n=1):
        """
        Get top N detected plates by area
        
        Args:
            n: Number of top plates to return
        
        Returns:
            List of top N plates
        """
        return self.detected_plates[:n]
