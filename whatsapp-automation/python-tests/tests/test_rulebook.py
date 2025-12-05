import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from rule_validator import RuleValidator

class TestRulebook:
    def setup_method(self):
        """Setup rule validator"""
        self.validator = RuleValidator()
    
    def test_glass_dimension_validation(self):
        """Test glass dimension validation"""
        # Valid dimensions
        assert self.validator.validate_glass_dimensions(120, 80) == True
        assert self.validator.validate_glass_dimensions(150, 150) == True
        
        # Invalid dimensions
        assert self.validator.validate_glass_dimensions(200, 150) == False
        assert self.validator.validate_glass_dimensions(150, 200) == False
    
    def test_panel_dimension_validation(self):
        """Test panel dimension validation"""
        # Valid dimensions
        assert self.validator.validate_panel_dimensions(100, 80) == True
        assert self.validator.validate_panel_dimensions(200, 100) == True
        
        # Invalid dimensions
        assert self.validator.validate_panel_dimensions(250, 100) == False
        assert self.validator.validate_panel_dimensions(200, 150) == False
    
    def test_stabilizer_dimension_validation(self):
        """Test stabilizer dimension validation"""
        # Valid dimensions
        assert self.validator.validate_stabilizer_dimensions(100, 150) == True
        assert self.validator.validate_stabilizer_dimensions(120, 200) == True
        
        # Invalid dimensions
        assert self.validator.validate_stabilizer_dimensions(150, 200) == False
        assert self.validator.validate_stabilizer_dimensions(120, 250) == False
    
    def test_email_validation(self):
        """Test email validation"""
        # Valid emails
        assert self.validator.validate_email("test@example.com") == True
        assert self.validator.validate_email("user.name@domain.co.in") == True
        
        # Invalid emails
        assert self.validator.validate_email("invalid-email") == False
        assert self.validator.validate_email("@example.com") == False
        assert self.validator.validate_email("test@") == False
    
    def test_ocr_confidence_validation(self):
        """Test OCR confidence validation"""
        # Valid confidence scores
        assert self.validator.validate_ocr_confidence(0.7) == True
        assert self.validator.validate_ocr_confidence(0.95) == True
        
        # Invalid confidence scores
        assert self.validator.validate_ocr_confidence(0.5) == False
        assert self.validator.validate_ocr_confidence(0.3) == False
    
    def test_run_all_validations(self):
        """Test running all validations"""
        results = self.validator.run_all_validations()
        
        # Check that we have results for all test cases
        assert len(results) == 5
        
        # Check that each result has the expected structure
        for result in results:
            assert 'id' in result
            assert 'expected' in result
            assert 'actual' in result
            assert 'match' in result

if __name__ == "__main__":
    pytest.main([__file__])