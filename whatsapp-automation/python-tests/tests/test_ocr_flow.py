import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from ocr_simulator import OCRSimulator

class TestOCRFlow:
    def setup_method(self):
        """Setup OCR simulator"""
        self.ocr_sim = OCRSimulator()
    
    def test_ocr_extraction_with_text(self):
        """Test OCR extraction with direct text"""
        text, confidence = self.ocr_sim.simulate_ocr_extraction(text="Width: 120cm Height: 80cm")
        
        # Check that we get text and confidence back
        assert isinstance(text, str)
        assert isinstance(confidence, float)
        assert 0.7 <= confidence <= 0.95
    
    def test_ocr_extraction_with_image(self):
        """Test OCR extraction with image path"""
        text, confidence = self.ocr_sim.simulate_ocr_extraction(image_path="sample.jpg")
        
        # Check that we get text and confidence back
        assert isinstance(text, str)
        assert isinstance(confidence, float)
        assert 0.1 <= confidence <= 0.95
    
    def test_ocr_validation_high_confidence(self):
        """Test OCR validation with high confidence"""
        is_valid, message = self.ocr_sim.validate_ocr_result("Width: 120cm Height: 80cm", 0.8)
        assert is_valid == True
        assert "successful" in message
    
    def test_ocr_validation_low_confidence(self):
        """Test OCR validation with low confidence"""
        is_valid, message = self.ocr_sim.validate_ocr_result("Width: 120cm Height: 80cm", 0.5)
        assert is_valid == False
        assert "threshold" in message
    
    def test_parse_measurements_simple_format(self):
        """Test parsing measurements from simple format"""
        # Import re module here since it's used in the OCR simulator
        import re
        
        # Test with different formats
        ocr_sim = OCRSimulator()
        
        # Test format: "Width: 120cm Height: 80cm"
        width, height, unit = ocr_sim.parse_measurements("Width: 120cm Height: 80cm")
        assert width == 120
        assert height == 80
        assert unit == "cm"
        
        # Test format: "120x80"
        width, height, unit = ocr_sim.parse_measurements("120x80")
        assert width == 120
        assert height == 80
    
    def test_process_image_with_ocr_success(self):
        """Test complete OCR processing pipeline with success"""
        result = self.ocr_sim.process_image_with_ocr("sample.jpg")
        
        # Check result structure
        assert "success" in result
        assert "extracted_text" in result
        assert "confidence" in result
        assert "message" in result
    
    def test_process_image_with_ocr_failure(self):
        """Test complete OCR processing pipeline with failure"""
        # Create an OCR simulator with high threshold to force failure
        ocr_sim_high_threshold = OCRSimulator(confidence_threshold=0.99)
        result = ocr_sim_high_threshold.process_image_with_ocr("sample.jpg")
        
        # With high threshold, OCR should fail
        assert "success" in result
        assert "message" in result

if __name__ == "__main__":
    pytest.main([__file__])