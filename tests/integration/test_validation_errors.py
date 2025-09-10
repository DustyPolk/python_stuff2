"""
T010: Integration test for input validation errors
This test validates error handling across the system.
MUST FAIL until implementation is complete.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

import pytest
from decimal import Decimal, InvalidOperation
from services.validator import InputValidator
from services.calculator import CompoundInterestCalculator
from models.investment import InvestmentParameters
from models.frequency import CompoundFrequency


class TestValidationErrors:
    """Test comprehensive input validation error handling."""
    
    def setup_method(self):
        """Set up validator instance."""
        self.validator = InputValidator()
        self.calculator = CompoundInterestCalculator()
    
    def test_negative_principal_validation(self):
        """Test that negative principal amounts are rejected."""
        with pytest.raises(ValueError, match="Principal amount must be positive"):
            parameters = InvestmentParameters(
                principal=Decimal("-1000.00"),
                annual_rate=Decimal("5.0"),
                compound_frequency=CompoundFrequency.MONTHLY,
                time_period=Decimal("10")
            )
            self.validator.validate(parameters)
    
    def test_zero_principal_validation(self):
        """Test that zero principal amount is rejected."""
        with pytest.raises(ValueError, match="Principal amount must be positive"):
            parameters = InvestmentParameters(
                principal=Decimal("0.00"),
                annual_rate=Decimal("5.0"),
                compound_frequency=CompoundFrequency.MONTHLY,
                time_period=Decimal("10")
            )
            self.validator.validate(parameters)
    
    def test_excessive_principal_validation(self):
        """Test that principal over $1 billion is rejected."""
        with pytest.raises(ValueError, match="less than.*billion"):
            parameters = InvestmentParameters(
                principal=Decimal("1000000001.00"),  # Over $1B limit
                annual_rate=Decimal("5.0"),
                compound_frequency=CompoundFrequency.MONTHLY,
                time_period=Decimal("10")
            )
            self.validator.validate(parameters)
    
    def test_negative_rate_validation(self):
        """Test that negative interest rates are rejected."""
        with pytest.raises(ValueError, match="Interest rate must be between 0% and 100%"):
            parameters = InvestmentParameters(
                principal=Decimal("1000.00"),
                annual_rate=Decimal("-2.5"),
                compound_frequency=CompoundFrequency.MONTHLY,
                time_period=Decimal("10")
            )
            self.validator.validate(parameters)
    
    def test_excessive_rate_validation(self):
        """Test that interest rates over 100% are rejected."""
        with pytest.raises(ValueError, match="Interest rate must be between 0% and 100%"):
            parameters = InvestmentParameters(
                principal=Decimal("1000.00"),
                annual_rate=Decimal("150.0"),  # Over 100%
                compound_frequency=CompoundFrequency.MONTHLY,
                time_period=Decimal("10")
            )
            self.validator.validate(parameters)
    
    def test_zero_time_period_validation(self):
        """Test that zero time period is rejected."""
        with pytest.raises(ValueError, match="Time period must be between 0 and 100 years"):
            parameters = InvestmentParameters(
                principal=Decimal("1000.00"),
                annual_rate=Decimal("5.0"),
                compound_frequency=CompoundFrequency.MONTHLY,
                time_period=Decimal("0")
            )
            self.validator.validate(parameters)
    
    def test_excessive_time_period_validation(self):
        """Test that time periods over 100 years are rejected."""
        with pytest.raises(ValueError, match="Time period must be between 0 and 100 years"):
            parameters = InvestmentParameters(
                principal=Decimal("1000.00"),
                annual_rate=Decimal("5.0"),
                compound_frequency=CompoundFrequency.MONTHLY,
                time_period=Decimal("150")  # Over 100 years
            )
            self.validator.validate(parameters)
    
    def test_invalid_decimal_precision_principal(self):
        """Test that principal with more than 2 decimal places is handled."""
        # Should either round or reject
        parameters = InvestmentParameters(
            principal=Decimal("1000.123"),  # 3 decimal places
            annual_rate=Decimal("5.0"),
            compound_frequency=CompoundFrequency.MONTHLY,
            time_period=Decimal("10")
        )
        
        # Validator should handle this appropriately
        try:
            self.validator.validate(parameters)
            # If validation passes, principal should be rounded to 2 places
            assert parameters.principal == Decimal("1000.12")
        except ValueError as e:
            # If validation fails, should have appropriate message
            assert "decimal places" in str(e).lower()
    
    def test_invalid_decimal_precision_rate(self):
        """Test that rate with more than 4 decimal places is handled."""
        parameters = InvestmentParameters(
            principal=Decimal("1000.00"),
            annual_rate=Decimal("5.123456"),  # 6 decimal places
            compound_frequency=CompoundFrequency.MONTHLY,
            time_period=Decimal("10")
        )
        
        try:
            self.validator.validate(parameters)
            # Should be rounded to 4 decimal places
            assert parameters.annual_rate == Decimal("5.1235")
        except ValueError as e:
            assert "decimal places" in str(e).lower()
    
    def test_string_to_decimal_conversion_errors(self):
        """Test handling of non-numeric string inputs."""
        with pytest.raises((ValueError, InvalidOperation)):
            # This would come from CLI string parsing
            Decimal("not_a_number")
        
        with pytest.raises((ValueError, InvalidOperation)):
            Decimal("5.0.0")  # Invalid decimal format
        
        with pytest.raises((ValueError, InvalidOperation)):
            Decimal("")  # Empty string
    
    def test_validation_error_messages(self):
        """Test that validation errors have clear, specific messages."""
        error_cases = [
            (Decimal("-100"), Decimal("5"), CompoundFrequency.MONTHLY, Decimal("10"), "positive"),
            (Decimal("1000"), Decimal("-5"), CompoundFrequency.MONTHLY, Decimal("10"), "between 0% and 100%"),
            (Decimal("1000"), Decimal("5"), CompoundFrequency.MONTHLY, Decimal("-5"), "between 0 and 100 years"),
            (Decimal("2000000000"), Decimal("5"), CompoundFrequency.MONTHLY, Decimal("10"), "billion"),
            (Decimal("1000"), Decimal("200"), CompoundFrequency.MONTHLY, Decimal("10"), "between 0% and 100%"),
        ]
        
        for principal, rate, frequency, years, expected_msg in error_cases:
            with pytest.raises(ValueError) as exc_info:
                parameters = InvestmentParameters(
                    principal=principal,
                    annual_rate=rate,
                    compound_frequency=frequency,
                    time_period=years
                )
                self.validator.validate(parameters)
            
            assert expected_msg.lower() in str(exc_info.value).lower()
    
    def test_multiple_validation_errors(self):
        """Test that validator can collect and report multiple errors."""
        parameters = InvestmentParameters(
            principal=Decimal("-1000"),  # Invalid: negative
            annual_rate=Decimal("150"),  # Invalid: > 100%
            compound_frequency=CompoundFrequency.MONTHLY,
            time_period=Decimal("200")   # Invalid: > 100 years
        )
        
        errors = self.validator.validate_all(parameters)  # Should return list of errors
        
        assert len(errors) >= 3
        error_messages = [error.message for error in errors]
        
        assert any("positive" in msg.lower() for msg in error_messages)
        assert any("100%" in msg for msg in error_messages)  
        assert any("100 years" in msg for msg in error_messages)
    
    def test_edge_case_boundary_values(self):
        """Test validation at exact boundary values."""
        # Test minimum valid values
        min_valid = InvestmentParameters(
            principal=Decimal("0.01"),    # Minimum
            annual_rate=Decimal("0.0"),   # Minimum
            compound_frequency=CompoundFrequency.DAILY,
            time_period=Decimal("0.01")   # Just above zero
        )
        
        # Should validate successfully
        self.validator.validate(min_valid)
        
        # Test maximum valid values  
        max_valid = InvestmentParameters(
            principal=Decimal("1000000000"),  # Maximum
            annual_rate=Decimal("100.0"),     # Maximum
            compound_frequency=CompoundFrequency.DAILY,
            time_period=Decimal("100")        # Maximum
        )
        
        # Should validate successfully
        self.validator.validate(max_valid)