"""
Image Preprocessing Module
Handles image preprocessing operations like grayscale conversion, 
noise reduction, and edge detection
"""

import cv2
import numpy as np
from .config import (
    GRAYSCALE_ENABLED, GAUSSIAN_BLUR_KERNEL, GAUSSIAN_BLUR_SIGMA,
    CANNY_THRESHOLD_1, CANNY_THRESHOLD_2, MORPH_KERNEL_SIZE
)


class ImagePreprocessor:
    """Preprocesses images for plate detection"""
    
    @staticmethod
    def convert_to_grayscale(image):
        """
        Convert image to grayscale
        
        Args:
            image: Input image (BGR format)
        
        Returns:
            Grayscale image
        """
        if len(image.shape) == 3:
            return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        return image
    
    @staticmethod
    def apply_gaussian_blur(image, kernel_size=None, sigma=None):
        """
        Apply Gaussian blur for noise reduction
        
        Args:
            image: Input image
            kernel_size: Kernel size (default from config)
            sigma: Standard deviation (default from config)
        
        Returns:
            Blurred image
        """
        kernel_size = kernel_size or GAUSSIAN_BLUR_KERNEL
        sigma = sigma or GAUSSIAN_BLUR_SIGMA
        return cv2.GaussianBlur(image, kernel_size, sigma)
    
    @staticmethod
    def apply_bilateral_filter(image, diameter=9, sigma_color=75, sigma_space=75):
        """
        Apply bilateral filter for edge-preserving noise reduction
        
        Args:
            image: Input image
            diameter: Diameter of each pixel neighborhood
            sigma_color: Filter sigma in the color space
            sigma_space: Filter sigma in the coordinate space
        
        Returns:
            Filtered image
        """
        return cv2.bilateralFilter(image, diameter, sigma_color, sigma_space)
    
    @staticmethod
    def apply_canny_edge_detection(image, threshold1=None, threshold2=None):
        """
        Apply Canny edge detection
        
        Args:
            image: Input grayscale image
            threshold1: Lower threshold (default from config)
            threshold2: Upper threshold (default from config)
        
        Returns:
            Edge-detected image
        """
        threshold1 = threshold1 or CANNY_THRESHOLD_1
        threshold2 = threshold2 or CANNY_THRESHOLD_2
        return cv2.Canny(image, threshold1, threshold2)
    
    @staticmethod
    def apply_morphological_operations(image, kernel_size=None, operation='close', iterations=1):
        """
        Apply morphological operations (opening, closing, dilation, erosion)
        
        Args:
            image: Input binary image
            kernel_size: Kernel size (default from config)
            operation: 'open', 'close', 'dilate', 'erode'
            iterations: Number of iterations
        
        Returns:
            Processed image
        """
        kernel_size = kernel_size or MORPH_KERNEL_SIZE
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, kernel_size)
        
        if operation == 'open':
            return cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel, iterations=iterations)
        elif operation == 'close':
            return cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel, iterations=iterations)
        elif operation == 'dilate':
            return cv2.dilate(image, kernel, iterations=iterations)
        elif operation == 'erode':
            return cv2.erode(image, kernel, iterations=iterations)
        
        return image
    
    @staticmethod
    def apply_histogram_equalization(image):
        """
        Apply histogram equalization to improve contrast
        
        Args:
            image: Input grayscale image
        
        Returns:
            Equalized image
        """
        return cv2.equalizeHist(image)
    
    @staticmethod
    def apply_adaptive_histogram_equalization(image, clip_limit=2.0, tile_size=(8, 8)):
        """
        Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
        
        Args:
            image: Input grayscale image
            clip_limit: Contrast limit
            tile_size: Size of grid tiles
        
        Returns:
            Enhanced image
        """
        clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=tile_size)
        return clahe.apply(image)
    
    def preprocess_image(self, image, use_clahe=False):
        """
        Complete preprocessing pipeline
        
        Args:
            image: Input image
            use_clahe: Use CLAHE instead of standard histogram equalization
        
        Returns:
            Preprocessed image
        """
        # Convert to grayscale
        if GRAYSCALE_ENABLED:
            processed = self.convert_to_grayscale(image)
        else:
            processed = image
        
        # Apply bilateral filter for noise reduction while preserving edges
        processed = self.apply_bilateral_filter(processed)
        
        # Enhance contrast
        if use_clahe:
            processed = self.apply_adaptive_histogram_equalization(processed)
        else:
            processed = self.apply_histogram_equalization(processed)
        
        # Apply morphological operations
        processed = self.apply_morphological_operations(processed, operation='close', iterations=2)
        
        return processed
