"""
T020: Add input validation logic
Input validation service for investment parameters.
"""
from decimal import Decimal, InvalidOperation
from typing import List, Dict, Any
from models.investment import InvestmentParameters
from models.frequency import CompoundFrequency


class ValidationError:
    """Represents a validation error for a specific field."""
    
    def __init__(self, field: str, message: str, value: Any = None):
        self.field = field
        self.message = message
        self.value = value
    
    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization."""
        return {
            'field': self.field,
            'message': self.message
        }


class InputValidator:
    """Service for validating investment parameters."""
    
    # Validation constants from specification
    MIN_PRINCIPAL = Decimal('0.01')
    MAX_PRINCIPAL = Decimal('1000000000.00')  # $1 billion
    MIN_RATE = Decimal('0.0')
    MAX_RATE = Decimal('100.0')
    MIN_TIME_PERIOD = Decimal('0.01')
    MAX_TIME_PERIOD = Decimal('100.0')  # 100 years
    
    def validate(self, parameters: InvestmentParameters) -> None:
        """
        Validate investment parameters, raising ValueError for any issues.
        
        Args:
            parameters: Parameters to validate
            
        Raises:
            ValueError: If any parameter is invalid
        """
        errors = self.validate_all(parameters)
        if errors:
            # Raise the first error found
            raise ValueError(errors[0].message)
    
    def validate_all(self, parameters: InvestmentParameters) -> List[ValidationError]:
        """
        Validate all parameters and return list of all errors found.
        
        Args:
            parameters: Parameters to validate
            
        Returns:
            List of ValidationError objects, empty if all valid
        """
        errors = []
        
        # Validate principal
        principal_errors = self._validate_principal(parameters.principal)
        errors.extend(principal_errors)
        
        # Validate annual rate
        rate_errors = self._validate_annual_rate(parameters.annual_rate)
        errors.extend(rate_errors)
        
        # Validate time period
        time_errors = self._validate_time_period(parameters.time_period)
        errors.extend(time_errors)
        
        # Validate compound frequency (should be valid enum)
        frequency_errors = self._validate_compound_frequency(parameters.compound_frequency)
        errors.extend(frequency_errors)
        
        return errors
    
    def _validate_principal(self, principal: Decimal) -> List[ValidationError]:
        """Validate principal amount."""
        errors = []
        
        if principal <= 0:
            errors.append(ValidationError(
                'principal',
                'Principal amount must be positive',
                principal
            ))
        elif principal > self.MAX_PRINCIPAL:
            errors.append(ValidationError(
                'principal', 
                f'Principal amount must be less than ${self.MAX_PRINCIPAL:,.2f} billion',
                principal
            ))
        
        # Check decimal precision (should be 2 places max)
        if principal.as_tuple().exponent < -2:
            errors.append(ValidationError(
                'principal',
                'Principal amount cannot have more than 2 decimal places',
                principal
            ))
        
        return errors
    
    def _validate_annual_rate(self, annual_rate: Decimal) -> List[ValidationError]:
        """Validate annual interest rate."""
        errors = []
        
        if annual_rate < self.MIN_RATE or annual_rate > self.MAX_RATE:
            errors.append(ValidationError(
                'rate',
                'Interest rate must be between 0% and 100%',
                annual_rate
            ))
        
        # Check decimal precision (should be 4 places max)
        if annual_rate.as_tuple().exponent < -4:
            errors.append(ValidationError(
                'rate',
                'Interest rate cannot have more than 4 decimal places',
                annual_rate
            ))
        
        return errors
    
    def _validate_time_period(self, time_period: Decimal) -> List[ValidationError]:
        """Validate time period."""
        errors = []
        
        if time_period <= 0 or time_period > self.MAX_TIME_PERIOD:
            errors.append(ValidationError(
                'years',
                'Time period must be between 0 and 100 years',
                time_period
            ))
        
        # Check decimal precision (should be 2 places max)
        if time_period.as_tuple().exponent < -2:
            errors.append(ValidationError(
                'years',
                'Time period cannot have more than 2 decimal places',
                time_period
            ))
        
        return errors
    
    def _validate_compound_frequency(self, frequency: CompoundFrequency) -> List[ValidationError]:
        """Validate compound frequency enum."""
        errors = []
        
        if not isinstance(frequency, CompoundFrequency):
            errors.append(ValidationError(
                'frequency',
                'Invalid compounding frequency. Use: annually, semi-annually, quarterly, monthly, or daily',
                frequency
            ))
        
        return errors
    
    @staticmethod
    def validate_and_convert_string_inputs(
        principal_str: str,
        rate_str: str, 
        frequency_str: str,
        years_str: str
    ) -> InvestmentParameters:
        """
        Validate and convert string inputs to InvestmentParameters.
        
        Args:
            principal_str: Principal amount as string
            rate_str: Interest rate as string  
            frequency_str: Compound frequency as string
            years_str: Time period as string
            
        Returns:
            Validated InvestmentParameters object
            
        Raises:
            ValueError: If any input is invalid
        """
        errors = []
        
        # Convert and validate principal
        try:
            principal = Decimal(principal_str.strip())
        except (InvalidOperation, ValueError):
            errors.append(ValidationError('principal', 'Principal must be a valid number'))
            principal = Decimal('0')  # Default for further validation
        
        # Convert and validate rate
        try:
            annual_rate = Decimal(rate_str.strip())
        except (InvalidOperation, ValueError):
            errors.append(ValidationError('rate', 'Interest rate must be a valid number'))
            annual_rate = Decimal('0')
        
        # Convert and validate frequency
        try:
            compound_frequency = CompoundFrequency.from_string(frequency_str.strip())
        except ValueError as e:
            errors.append(ValidationError('frequency', str(e)))
            compound_frequency = CompoundFrequency.ANNUALLY  # Default
        
        # Convert and validate years
        try:
            time_period = Decimal(years_str.strip())
        except (InvalidOperation, ValueError):
            errors.append(ValidationError('years', 'Time period must be a valid number'))
            time_period = Decimal('1')
        
        # If any conversion errors, raise immediately
        if errors:
            raise ValueError('; '.join(error.message for error in errors))
        
        # Create parameters and validate
        parameters = InvestmentParameters(
            principal=principal,
            annual_rate=annual_rate,
            compound_frequency=compound_frequency,
            time_period=time_period
        )
        
        # Validate the parameters
        validator = InputValidator()
        validator.validate(parameters)
        
        return parameters
    
    def is_valid(self, parameters: InvestmentParameters) -> bool:
        """
        Check if parameters are valid without raising exceptions.
        
        Args:
            parameters: Parameters to validate
            
        Returns:
            True if valid, False otherwise
        """
        try:
            self.validate(parameters)
            return True
        except ValueError:
            return False
    
    def get_validation_summary(self, parameters: InvestmentParameters) -> Dict[str, Any]:
        """
        Get comprehensive validation summary.
        
        Args:
            parameters: Parameters to validate
            
        Returns:
            Dictionary with 'valid' boolean and 'errors' list
        """
        errors = self.validate_all(parameters)
        
        return {
            'valid': len(errors) == 0,
            'errors': [error.to_dict() for error in errors],
            'error_count': len(errors)
        }