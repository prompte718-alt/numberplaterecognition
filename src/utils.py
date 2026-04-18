"""
Utility Functions
Helper functions for the Number Plate Recognition System
"""

import cv2
import numpy as np
import os
from datetime import datetime
import json


class ImageUtils:
    """Image utility functions"""
    
    @staticmethod
    def load_image(image_path):
        """
        Load image from file
        
        Args:
            image_path: Path to image file
        
        Returns:
            Image array or None if failed
        """
        if not os.path.exists(image_path):
            print(f"[ERROR] Image file not found: {image_path}")
            return None
        
        image = cv2.imread(image_path)
        if image is None:
            print(f"[ERROR] Failed to load image: {image_path}")
            return None
        
        return image
    
    @staticmethod
    def save_image(image, output_path, filename):
        """
        Save image to file
        
        Args:
            image: Image array
            output_path: Output directory
            filename: Filename to save as
        
        Returns:
            Full path to saved image
        """
        os.makedirs(output_path, exist_ok=True)
        full_path = os.path.join(output_path, filename)
        
        success = cv2.imwrite(full_path, image)
        if success:
            print(f"[INFO] Image saved: {full_path}")
            return full_path
        else:
            print(f"[ERROR] Failed to save image: {full_path}")
            return None
    
    @staticmethod
    def resize_image(image, width=None, height=None, aspect_ratio=None):
        """
        Resize image maintaining aspect ratio
        
        Args:
            image: Input image
            width: Target width
            height: Target height
            aspect_ratio: Custom aspect ratio
        
        Returns:
            Resized image
        """
        h, w = image.shape[:2]
        
        if width and not height:
            height = int((width / w) * h)
        elif height and not width:
            width = int((height / h) * w)
        elif aspect_ratio:
            width = int(h * aspect_ratio)
        else:
            return image
        
        return cv2.resize(image, (width, height), interpolation=cv2.INTER_CUBIC)
    
    @staticmethod
    def convert_color_space(image, conversion):
        """
        Convert image color space
        
        Args:
            image: Input image
            conversion: Conversion type ('BGR2RGB', 'BGR2HSV', etc.)
        
        Returns:
            Converted image
        """
        conv_dict = {
            'BGR2RGB': cv2.COLOR_BGR2RGB,
            'BGR2HSV': cv2.COLOR_BGR2HSV,
            'BGR2GRAY': cv2.COLOR_BGR2GRAY,
            'RGB2BGR': cv2.COLOR_RGB2BGR,
            'GRAY2BGR': cv2.COLOR_GRAY2BGR
        }
        
        conversion_code = conv_dict.get(conversion)
        if conversion_code:
            return cv2.cvtColor(image, conversion_code)
        return image
    
    @staticmethod
    def display_image(image, title='Image', wait_ms=0):
        """
        Display image in window
        
        Args:
            image: Image to display
            title: Window title
            wait_ms: Wait time in milliseconds (0 for infinite)
        """
        cv2.imshow(title, image)
        cv2.waitKey(wait_ms)


class FileUtils:
    """File and directory utility functions"""
    
    @staticmethod
    def create_directory(directory_path):
        """Create directory if it doesn't exist"""
        os.makedirs(directory_path, exist_ok=True)
    
    @staticmethod
    def list_files(directory, extension=None):
        """
        List files in directory
        
        Args:
            directory: Directory path
            extension: File extension to filter (e.g., '.jpg')
        
        Returns:
            List of file paths
        """
        files = []
        
        if not os.path.exists(directory):
            return files
        
        for filename in os.listdir(directory):
            filepath = os.path.join(directory, filename)
            
            if os.path.isfile(filepath):
                if extension is None or filename.endswith(extension):
                    files.append(filepath)
        
        return sorted(files)
    
    @staticmethod
    def save_results(results, output_path, filename='results.json'):
        """
        Save results to JSON file
        
        Args:
            results: Dictionary or list to save
            output_path: Output directory
            filename: Filename to save as
        """
        os.makedirs(output_path, exist_ok=True)
        full_path = os.path.join(output_path, filename)
        
        with open(full_path, 'w') as f:
            json.dump(results, f, indent=2)
        
        print(f"[INFO] Results saved: {full_path}")


class VideoUtils:
    """Video processing utility functions"""
    
    @staticmethod
    def get_video_properties(video_path):
        """
        Get video properties
        
        Args:
            video_path: Path to video file
        
        Returns:
            Dictionary with video properties
        """
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            return None
        
        properties = {
            'frame_count': int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
            'fps': cap.get(cv2.CAP_PROP_FPS),
            'width': int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
            'height': int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
            'codec': int(cap.get(cv2.CAP_PROP_FOURCC))
        }
        
        cap.release()
        return properties
    
    @staticmethod
    def create_video_writer(output_path, filename, fps, frame_size, codec='mp4v'):
        """
        Create video writer object
        
        Args:
            output_path: Output directory
            filename: Filename to save as
            fps: Frames per second
            frame_size: Frame size (width, height)
            codec: Video codec
        
        Returns:
            VideoWriter object
        """
        os.makedirs(output_path, exist_ok=True)
        full_path = os.path.join(output_path, filename)
        
        fourcc = cv2.VideoWriter_fourcc(*codec)
        return cv2.VideoWriter(full_path, fourcc, fps, frame_size)


class TimingUtils:
    """Timing and performance utility functions"""
    
    @staticmethod
    def get_timestamp():
        """Get current timestamp as string"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    @staticmethod
    def get_filename_timestamp():
        """Get timestamp suitable for filenames"""
        return datetime.now().strftime("%Y%m%d_%H%M%S")
    
    @staticmethod
    def calculate_fps(frame_count, elapsed_time):
        """Calculate frames per second"""
        if elapsed_time > 0:
            return frame_count / elapsed_time
        return 0


class ValidationUtils:
    """Validation utility functions"""
    
    @staticmethod
    def is_valid_image_path(file_path):
        """Check if file is a valid image"""
        valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']
        return os.path.isfile(file_path) and \
               any(file_path.lower().endswith(ext) for ext in valid_extensions)
    
    @staticmethod
    def is_valid_video_path(file_path):
        """Check if file is a valid video"""
        valid_extensions = ['.mp4', '.avi', '.mov', '.mkv']
        return os.path.isfile(file_path) and \
               any(file_path.lower().endswith(ext) for ext in valid_extensions)
    
    @staticmethod
    def check_tesseract_installation():
        """Check if Tesseract is installed"""
        try:
            pytesseract = __import__('pytesseract')
            pytesseract.get_tesseract_version()
            print("[INFO] Tesseract OCR is installed and working")
            return True
        except Exception as e:
            print(f"[ERROR] Tesseract OCR not found: {str(e)}")
            return False


import pytesseract
