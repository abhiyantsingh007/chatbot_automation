import pandas as pd
import yaml
import re

class RuleValidator:
    def __init__(self, config_path="config.yaml"):
        # Load configuration
        with open(config_path, 'r') as file:
            self.config = yaml.safe_load(file)
        
        # Load test data
        measurements_csv = self.config['test_data']['measurements_csv']
        self.measurements_df = pd.read_csv(measurements_csv)
        
        # OCR settings
        self.ocr_confidence_threshold = self.config['ocr']['confidence_threshold']
    
    def validate_glass_dimensions(self, width, height):
        """
        Validate glass dimensions according to rulebook
        Glass max dimensions: 150cm x 150cm
        """
        if width <= 150 and height <= 150:
            return True
        return False
    
    def validate_panel_dimensions(self, width, height):
        """
        Validate panel dimensions according to rulebook
        Panel max dimensions: 200cm x 100cm
        """
        if width <= 200 and height <= 100:
            return True
        return False
    
    def validate_stabilizer_dimensions(self, width, height):
        """
        Validate stabilizer dimensions according to rulebook
        Stabilizer max dimensions: 120cm x 200cm
        """
        if width <= 120 and height <= 200:
            return True
        return False
    
    def validate_measurements(self, width, height, unit, type):
        """
        Validate measurements based on type
        """
        # Convert to cm if needed
        if unit.lower() != 'cm':
            # For simplicity, assuming all inputs are in cm
            pass
        
        if type.lower() == 'glass':
            return self.validate_glass_dimensions(width, height)
        elif type.lower() == 'panel':
            return self.validate_panel_dimensions(width, height)
        elif type.lower() == 'stabilizer':
            return self.validate_stabilizer_dimensions(width, height)
        else:
            return False
    
    def validate_email(self, email):
        """
        Validate email format
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def validate_ocr_confidence(self, confidence_score):
        """
        Validate OCR confidence score
        """
        return confidence_score >= self.ocr_confidence_threshold
    
    def run_all_validations(self):
        """
        Run all validations from the test data
        """
        results = []
        for _, row in self.measurements_df.iterrows():
            is_valid = self.validate_measurements(
                row['width'], 
                row['height'], 
                row['unit'], 
                row['type']
            )
            results.append({
                'id': row['id'],
                'expected': row['expected_validation'],
                'actual': is_valid,
                'match': row['expected_validation'] == is_valid
            })
        return results

# Example usage
if __name__ == "__main__":
    validator = RuleValidator()
    
    # Test email validation
    print("Email validation:", validator.validate_email("test@example.com"))
    
    # Test dimension validation
    print("Glass validation:", validator.validate_glass_dimensions(120, 80))
    
    # Test OCR confidence
    print("OCR validation:", validator.validate_ocr_confidence(0.7))
    
    # Run all validations
    results = validator.run_all_validations()
    print("Validation results:", results)