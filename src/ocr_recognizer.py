"""
OCR Recognition Module
Extracts text from license plate images using Tesseract OCR
"""

import pytesseract
import cv2
import re
from .config import (
    OCR_LANGUAGE, OCR_CONFIG, MIN_CONFIDENCE_SCORE,
    PLATE_FORMAT_PATTERN, ENABLE_DEBUG_OUTPUT
)


class OCRRecognizer:
    """Recognizes text in license plates using OCR"""
    
    def __init__(self, language=None, config=None):
        """
        Initialize OCR recognizer
        
        Args:
            language: Tesseract language code
            config: Tesseract config string
        """
        self.language = language or OCR_LANGUAGE
        self.config = config or OCR_CONFIG
        self.recognized_text = []
    
    def extract_text(self, plate_image, raw=False):
        """
        Extract text from plate image
        
        Args:
            plate_image: Processed plate image
            raw: Return raw output with confidence scores
        
        Returns:
            Extracted text or dictionary with detailed info
        """
        try:
            if raw:
                data = pytesseract.image_to_data(plate_image, lang=self.language, 
                                                config=self.config, output_type=pytesseract.Output.DICT)
                return data
            else:
                text = pytesseract.image_to_string(plate_image, lang=self.language, 
                                                   config=self.config)
                return text.strip()
        except Exception as e:
            if ENABLE_DEBUG_OUTPUT:
                print(f"[ERROR] OCR extraction failed: {str(e)}")
            return ""
    
    @staticmethod
    def clean_text(text):
        """
        Clean and normalize extracted text
        
        Args:
            text: Raw OCR text
        
        Returns:
            Cleaned text
        """
        # Remove whitespace and special characters
        cleaned = re.sub(r'[^A-Z0-9]', '', text.upper())
        # Remove common OCR errors
        cleaned = cleaned.replace('O', '0')  # O to 0
        cleaned = cleaned.replace('I', '1')  # I to 1
        cleaned = cleaned.replace('S', '5')  # S to 5
        return cleaned
    
    @staticmethod
    def validate_format(text, pattern=None):
        """
        Validate if text matches plate format
        
        Args:
            text: Extracted text
            pattern: Regex pattern to validate
        
        Returns:
            Boolean indicating if valid format
        """
        pattern = pattern or PLATE_FORMAT_PATTERN
        return bool(re.match(pattern, text))
    
    def process_with_confidence(self, plate_image):
        """
        Extract text with confidence scoring
        
        Args:
            plate_image: Processed plate image
        
        Returns:
            Dictionary with text and confidence scores
        """
        data = self.extract_text(plate_image, raw=True)
        
        if not data:
            return {'text': '', 'confidence': 0, 'valid': False}
        
        # Combine recognized words
        words = []
        confidences = []
        
        for i in range(len(data['text'])):
            if int(data['conf'][i]) > 0:  # Only include recognized words
                words.append(data['text'][i])
                confidences.append(int(data['conf'][i]))
        
        combined_text = ''.join(words)
        avg_confidence = sum(confidences) / len(confidences) if confidences else 0
        
        # Clean text
        cleaned_text = self.clean_text(combined_text)
        
        # Validate format
        is_valid = self.validate_format(cleaned_text) if cleaned_text else False
        
        result = {
            'raw_text': combined_text,
            'cleaned_text': cleaned_text,
            'confidence': avg_confidence,
            'valid': is_valid,
            'char_confidences': list(zip(words, confidences)) if confidences else []
        }
        
        self.recognized_text.append(result)
        
        if ENABLE_DEBUG_OUTPUT:
            print(f"[DEBUG] OCR Result - Text: {cleaned_text}, Confidence: {avg_confidence:.2f}%")
        
        return result
    
    def batch_recognize(self, plate_images):
        """
        Recognize text from multiple plates
        
        Args:
            plate_images: List of plate images
        
        Returns:
            List of recognition results
        """
        self.recognized_text = []
        results = []
        
        for i, plate in enumerate(plate_images):
            result = self.process_with_confidence(plate)
            results.append(result)
        
        return results
    
    def get_best_result(self, min_confidence=None):
        """
        Get the recognition result with highest confidence
        
        Args:
            min_confidence: Minimum confidence threshold
        
        Returns:
            Best result dictionary
        """
        min_confidence = min_confidence or MIN_CONFIDENCE_SCORE
        
        valid_results = [r for r in self.recognized_text 
                        if r['confidence'] >= min_confidence and r['valid']]
        
        if valid_results:
            return max(valid_results, key=lambda x: x['confidence'])
        
        # Return highest confidence even if not valid
        if self.recognized_text:
            return max(self.recognized_text, key=lambda x: x['confidence'])
        
        return None
    
    def get_all_results(self):
        """Get all recognized text results"""
        return self.recognized_text
