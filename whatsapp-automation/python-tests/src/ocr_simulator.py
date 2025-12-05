import cv2
import numpy as np
from PIL import Image
import pytesseract
import random
import re

class OCRSimulator:
    def __init__(self, confidence_threshold=0.65):
        self.confidence_threshold = confidence_threshold
    
    def simulate_ocr_extraction(self, image_path=None, text=None):
        """
        Simulate OCR extraction from an image or text
        Returns extracted text and confidence score
        """
        # If text is provided, use it directly (simulating high confidence OCR)
        if text:
            confidence = random.uniform(0.7, 0.95)
            return text, confidence
        
        # If image path is provided, simulate OCR processing
        if image_path:
            # In a real scenario, we would load and process the image
            # For simulation, we'll generate random results
            simulated_texts = [
                "Width: 120cm Height: 80cm",
                "W:150 H:100",
                "Measurements: 200 x 150 cm",
                "120x80",
                "Invalid text",
                ""
            ]
            
            extracted_text = random.choice(simulated_texts)
            confidence = random.uniform(0.1, 0.95)
            
            return extracted_text, confidence
        
        # Default case
        return "", 0.0
    
    def validate_ocr_result(self, extracted_text, confidence):
        """
        Validate OCR result based on confidence threshold
        """
        if confidence >= self.confidence_threshold:
            return True, "OCR extraction successful"
        else:
            return False, "OCR confidence below threshold"
    
    def parse_measurements(self, ocr_text):
        """
        Parse measurements from OCR text
        """
        # Simple regex patterns to extract measurements
        patterns = [
            r'[Ww]idth[:\s]*([0-9]+)[^\d]*[Hh]eight[:\s]*([0-9]+)',
            r'([0-9]+)[^\d]*[xX][^\d]*([0-9]+)',
            r'([0-9]+)[:\s]*[cC][mM][^\d]*([0-9]+)[:\s]*[cC][mM]'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, ocr_text)
            if match:
                width = int(match.group(1))
                height = int(match.group(2))
                return width, height, "cm"
        
        return None, None, None
    
    def process_image_with_ocr(self, image_path):
        """
        Complete OCR processing pipeline
        """
        # Extract text and confidence
        extracted_text, confidence = self.simulate_ocr_extraction(image_path=image_path)
        
        # Validate result
        is_valid, message = self.validate_ocr_result(extracted_text, confidence)
        
        if is_valid:
            # Parse measurements
            width, height, unit = self.parse_measurements(extracted_text)
            return {
                "success": True,
                "extracted_text": extracted_text,
                "confidence": confidence,
                "width": width,
                "height": height,
                "unit": unit,
                "message": "OCR processing successful"
            }
        else:
            return {
                "success": False,
                "extracted_text": extracted_text,
                "confidence": confidence,
                "message": message
            }

# Example usage
if __name__ == "__main__":
    import re
    
    ocr_sim = OCRSimulator()
    
    # Test with direct text
    text, conf = ocr_sim.simulate_ocr_extraction(text="Width: 120cm Height: 80cm")
    print(f"Extracted: {text}, Confidence: {conf}")
    
    # Test with image path
    result = ocr_sim.process_image_with_ocr("sample_image.jpg")
    print(f"OCR Result: {result}")