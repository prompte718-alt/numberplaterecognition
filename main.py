"""
Main Application Script
Single-image license plate recognition
"""

import cv2
import argparse
from pathlib import Path
import time

from src.preprocessor import ImagePreprocessor
from src.plate_detector import PlateDetector
from src.plate_extractor import PlateExtractor
from src.ocr_recognizer import OCRRecognizer
from src.utils import ImageUtils, FileUtils, TimingUtils, ValidationUtils
from src.config import ENABLE_DEBUG_OUTPUT, OUTPUT_DIRECTORY


class NumberPlateRecognitionSystem:
    """Complete license plate recognition system"""
    
    def __init__(self, debug=True):
        """
        Initialize the system
        
        Args:
            debug: Enable debug output
        """
        self.debug = debug
        self.preprocessor = ImagePreprocessor()
        self.detector = PlateDetector()
        self.extractor = PlateExtractor()
        self.recognizer = OCRRecognizer()
        self.results = []
    
    def process_image(self, image_path, save_outputs=True):
        """
        Process a single image for license plate recognition
        
        Args:
            image_path: Path to image file
            save_outputs: Save intermediate results
        
        Returns:
            Dictionary with processing results
        """
        start_time = time.time()
        
        # Validate input
        if not ValidationUtils.is_valid_image_path(image_path):
            print(f"[ERROR] Invalid image path: {image_path}")
            return None
        
        # Load image
        if self.debug:
            print(f"\n[INFO] Processing image: {image_path}")
        
        original_image = ImageUtils.load_image(image_path)
        if original_image is None:
            return None
        
        # Step 1: Preprocessing
        if self.debug:
            print("[STEP] 1. Preprocessing image...")
        
        preprocessed = self.preprocessor.preprocess_image(original_image, use_clahe=True)
        
        # Step 2: Plate Detection
        if self.debug:
            print("[STEP] 2. Detecting license plates...")
        
        detected_plates = self.detector.detect_plates(preprocessed, use_edge_detection=True)
        
        if not detected_plates:
            print("[WARNING] No plates detected in image")
            result = {
                'image_path': image_path,
                'status': 'no_plates_detected',
                'plates_found': 0,
                'recognized_plates': [],
                'processing_time': time.time() - start_time
            }
            self.results.append(result)
            return result
        
        print(f"[INFO] Found {len(detected_plates)} potential plate(s)")
        
        # Save detection visualization if requested
        if save_outputs:
            detected_vis = self.detector.draw_detected_plates(original_image)
            output_filename = Path(image_path).stem + '_detected.jpg'
            ImageUtils.save_image(detected_vis, OUTPUT_DIRECTORY, output_filename)
        
        # Step 3: Plate Extraction and Recognition
        if self.debug:
            print("[STEP] 3. Extracting and recognizing plates...")
        
        recognized_plates = []
        
        for i, plate_info in enumerate(detected_plates[:5]):  # Limit to top 5
            bbox = plate_info['bbox']
            
            # Extract plate
            plate_image = self.extractor.extract_and_process_plate(
                original_image, bbox
            )
            
            # Recognize text
            ocr_result = self.recognizer.process_with_confidence(plate_image)
            
            plate_result = {
                'plate_number': i + 1,
                'text': ocr_result['cleaned_text'],
                'confidence': f"{ocr_result['confidence']:.2f}%",
                'valid': ocr_result['valid'],
                'raw_text': ocr_result['raw_text']
            }
            
            recognized_plates.append(plate_result)
            
            # Save extracted plate if requested
            if save_outputs:
                plate_filename = Path(image_path).stem + f'_plate_{i+1}.jpg'
                ImageUtils.save_image(plate_image, OUTPUT_DIRECTORY, plate_filename)
            
            if self.debug:
                print(f"  Plate {i+1}: {ocr_result['cleaned_text']} "
                      f"(Confidence: {ocr_result['confidence']:.2f}%)")
        
        # Get best result
        best_result = self.recognizer.get_best_result(min_confidence=50)
        
        # Prepare final result
        result = {
            'image_path': image_path,
            'status': 'success',
            'plates_found': len(detected_plates),
            'recognized_plates': recognized_plates,
            'best_match': best_result['cleaned_text'] if best_result else None,
            'best_match_confidence': f"{best_result['confidence']:.2f}%" if best_result else None,
            'processing_time': time.time() - start_time
        }
        
        self.results.append(result)
        return result
    
    def process_batch(self, image_directory, extension='.jpg'):
        """
        Process multiple images in a directory
        
        Args:
            image_directory: Directory containing images
            extension: Image file extension to process
        
        Returns:
            List of results
        """
        image_files = FileUtils.list_files(image_directory, extension)
        
        if not image_files:
            print(f"[WARNING] No image files found in {image_directory}")
            return []
        
        print(f"\n[INFO] Processing {len(image_files)} image(s)")
        
        results = []
        for image_path in image_files:
            result = self.process_image(image_path)
            if result:
                results.append(result)
        
        return results
    
    def get_results(self):
        """Get all processing results"""
        return self.results
    
    def save_results(self, output_filename='results.json'):
        """Save results to JSON file"""
        FileUtils.save_results(self.results, OUTPUT_DIRECTORY, output_filename)
    
    def print_summary(self):
        """Print processing summary"""
        if not self.results:
            print("\n[INFO] No results to summarize")
            return
        
        print("\n" + "="*60)
        print("PROCESSING SUMMARY")
        print("="*60)
        
        total_images = len(self.results)
        successful = sum(1 for r in self.results if r.get('status') == 'success')
        total_plates = sum(r.get('plates_found', 0) for r in self.results)
        total_time = sum(r.get('processing_time', 0) for r in self.results)
        
        print(f"Total images processed: {total_images}")
        print(f"Successful: {successful}")
        print(f"Total plates detected: {total_plates}")
        print(f"Total processing time: {total_time:.2f}s")
        
        if total_images > 0:
            print(f"Average time per image: {total_time/total_images:.2f}s")
        
        print("\nDetailed Results:")
        print("-"*60)
        
        for result in self.results:
            print(f"\nImage: {Path(result['image_path']).name}")
            print(f"Status: {result.get('status', 'unknown')}")
            print(f"Plates found: {result.get('plates_found', 0)}")
            
            if result.get('best_match'):
                print(f"Best match: {result['best_match']} "
                      f"({result.get('best_match_confidence', 'N/A')})")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Number Plate Recognition System'
    )
    parser.add_argument('-i', '--image', type=str,
                       help='Path to image file')
    parser.add_argument('-d', '--directory', type=str,
                       help='Path to directory containing images')
    parser.add_argument('-e', '--extension', type=str, default='.jpg',
                       help='Image file extension (default: .jpg)')
    parser.add_argument('--save', action='store_true',
                       help='Save intermediate results')
    parser.add_argument('--no-debug', action='store_true',
                       help='Disable debug output')
    
    args = parser.parse_args()
    
    # Initialize system
    debug = not args.no_debug
    system = NumberPlateRecognitionSystem(debug=debug)
    
    # Process input
    if args.image:
        system.process_image(args.image, save_outputs=args.save)
    elif args.directory:
        system.process_batch(args.directory, extension=args.extension)
    else:
        parser.print_help()
        return
    
    # Print summary and save results
    system.print_summary()
    system.save_results()


if __name__ == '__main__':
    main()
