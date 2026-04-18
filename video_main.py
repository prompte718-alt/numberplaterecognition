"""
Video Processing Script
License plate recognition from video streams
"""

import cv2
import argparse
from pathlib import Path
import time

from src.preprocessor import ImagePreprocessor
from src.plate_detector import PlateDetector
from src.plate_extractor import PlateExtractor
from src.ocr_recognizer import OCRRecognizer
from src.utils import ImageUtils, FileUtils, VideoUtils, TimingUtils, ValidationUtils
from src.config import PROCESS_VIDEO_FPS_SKIP, OUTPUT_DIRECTORY


class VideoPlateRecognition:
    """Video processing for license plate recognition"""
    
    def __init__(self, debug=True):
        """
        Initialize video processor
        
        Args:
            debug: Enable debug output
        """
        self.debug = debug
        self.preprocessor = ImagePreprocessor()
        self.detector = PlateDetector()
        self.extractor = PlateExtractor()
        self.recognizer = OCRRecognizer()
        self.frame_results = []
    
    def process_video(self, video_path, output_video=False, skip_frames=None):
        """
        Process video file for license plate recognition
        
        Args:
            video_path: Path to video file
            output_video: Save output video with detected plates
            skip_frames: Process every nth frame
        
        Returns:
            Dictionary with processing results
        """
        # Validate input
        if not ValidationUtils.is_valid_video_path(video_path):
            print(f"[ERROR] Invalid video path: {video_path}")
            return None
        
        skip_frames = skip_frames or PROCESS_VIDEO_FPS_SKIP
        
        if self.debug:
            print(f"\n[INFO] Processing video: {video_path}")
        
        # Get video properties
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            print("[ERROR] Failed to open video")
            return None
        
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        print(f"[INFO] Video info - Frames: {total_frames}, FPS: {fps}, "
              f"Resolution: {width}x{height}")
        
        # Prepare output video writer if requested
        video_writer = None
        if output_video:
            timestamp = TimingUtils.get_filename_timestamp()
            output_filename = f'output_{timestamp}.mp4'
            video_writer = VideoUtils.create_video_writer(
                OUTPUT_DIRECTORY, output_filename, fps, (width, height)
            )
        
        # Process frames
        frame_count = 0
        processed_frames = 0
        start_time = time.time()
        all_detected_plates = []
        
        print(f"[INFO] Processing every {skip_frames}th frame...")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            # Skip frames
            if frame_count % skip_frames != 0:
                if video_writer:
                    video_writer.write(frame)
                continue
            
            processed_frames += 1
            
            # Preprocess
            gray = self.preprocessor.convert_to_grayscale(frame)
            preprocessed = self.preprocessor.preprocess_image(frame)
            
            # Detect plates
            detected = self.detector.detect_plates(preprocessed)
            
            # Draw on frame
            output_frame = frame.copy()
            if detected:
                output_frame = self.detector.draw_detected_plates(output_frame)
                
                # Recognize plates
                for plate_info in detected[:3]:  # Top 3
                    bbox = plate_info['bbox']
                    plate_image = self.extractor.extract_and_process_plate(frame, bbox)
                    ocr_result = self.recognizer.process_with_confidence(plate_image)
                    
                    all_detected_plates.append({
                        'frame': frame_count,
                        'text': ocr_result['cleaned_text'],
                        'confidence': f"{ocr_result['confidence']:.2f}%"
                    })
                    
                    # Draw text on frame
                    x, y, w, h = bbox
                    cv2.putText(output_frame, ocr_result['cleaned_text'],
                               (x, y - 30), cv2.FONT_HERSHEY_SIMPLEX,
                               1, (0, 255, 0), 2)
            
            # Write output frame
            if video_writer:
                video_writer.write(output_frame)
            
            # Progress indicator
            if processed_frames % 30 == 0:
                print(f"[PROGRESS] Processed {processed_frames} frames "
                      f"(Frame {frame_count}/{total_frames})")
        
        # Cleanup
        cap.release()
        if video_writer:
            video_writer.release()
        
        elapsed_time = time.time() - start_time
        fps_processed = processed_frames / elapsed_time if elapsed_time > 0 else 0
        
        result = {
            'video_path': video_path,
            'total_frames': total_frames,
            'processed_frames': processed_frames,
            'plates_detected': len(all_detected_plates),
            'detected_plates': all_detected_plates,
            'processing_time': elapsed_time,
            'fps': fps_processed,
            'output_video': f'output_{TimingUtils.get_filename_timestamp()}.mp4' if output_video else None
        }
        
        print(f"\n[INFO] Processing complete!")
        print(f"[INFO] Processed {processed_frames} frames in {elapsed_time:.2f}s")
        print(f"[INFO] Processing FPS: {fps_processed:.2f}")
        print(f"[INFO] Total plates detected: {len(all_detected_plates)}")
        
        return result
    
    def process_webcam(self, duration_seconds=30):
        """
        Process webcam stream
        
        Args:
            duration_seconds: Duration to capture
        
        Returns:
            Dictionary with processing results
        """
        print(f"\n[INFO] Starting webcam capture for {duration_seconds}s")
        
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("[ERROR] Failed to open webcam")
            return None
        
        start_time = time.time()
        frame_count = 0
        all_detected_plates = []
        
        while (time.time() - start_time) < duration_seconds:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            # Process every nth frame
            if frame_count % PROCESS_VIDEO_FPS_SKIP == 0:
                preprocessed = self.preprocessor.preprocess_image(frame)
                detected = self.detector.detect_plates(preprocessed)
                
                output_frame = frame.copy()
                if detected:
                    output_frame = self.detector.draw_detected_plates(output_frame)
                    
                    for plate_info in detected:
                        bbox = plate_info['bbox']
                        plate_image = self.extractor.extract_and_process_plate(frame, bbox)
                        ocr_result = self.recognizer.process_with_confidence(plate_image)
                        
                        all_detected_plates.append({
                            'frame': frame_count,
                            'text': ocr_result['cleaned_text'],
                            'confidence': f"{ocr_result['confidence']:.2f}%"
                        })
            
            # Display
            cv2.imshow('Webcam - Plate Recognition', output_frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
        
        result = {
            'source': 'webcam',
            'duration': duration_seconds,
            'frames_captured': frame_count,
            'plates_detected': len(all_detected_plates),
            'detected_plates': all_detected_plates
        }
        
        print(f"\n[INFO] Captured {frame_count} frames")
        print(f"[INFO] Total plates detected: {len(all_detected_plates)}")
        
        return result


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Video License Plate Recognition System'
    )
    parser.add_argument('-v', '--video', type=str,
                       help='Path to video file')
    parser.add_argument('-w', '--webcam', action='store_true',
                       help='Use webcam as input')
    parser.add_argument('-d', '--duration', type=int, default=30,
                       help='Webcam capture duration in seconds')
    parser.add_argument('--output-video', action='store_true',
                       help='Save output video with detected plates')
    parser.add_argument('--skip-frames', type=int,
                       help='Process every nth frame')
    parser.add_argument('--no-debug', action='store_true',
                       help='Disable debug output')
    
    args = parser.parse_args()
    
    # Initialize system
    debug = not args.no_debug
    processor = VideoPlateRecognition(debug=debug)
    
    # Process input
    if args.video:
        result = processor.process_video(args.video, output_video=args.output_video,
                                        skip_frames=args.skip_frames)
    elif args.webcam:
        result = processor.process_webcam(duration_seconds=args.duration)
    else:
        parser.print_help()
        return
    
    # Save results
    if result:
        FileUtils.save_results(result, OUTPUT_DIRECTORY, 'video_results.json')


if __name__ == '__main__':
    main()
