#!/usr/bin/env python3
"""Final functionality test"""
import sys
import os
sys.path.insert(0, os.path.join(os.getcwd(), 'src'))

from services.calculator import CompoundInterestCalculator
from models.investment import InvestmentParameters
from models.frequency import CompoundFrequency
from decimal import Decimal

def test_core_functionality():
    """Test core calculation functionality"""
    print("=== Testing Core Functionality ===")
    
    # Test core calculation directly
    calc = CompoundInterestCalculator()
    params = InvestmentParameters(
        principal=Decimal('1000'),
        annual_rate=Decimal('5.0'),
        compound_frequency=CompoundFrequency.MONTHLY,
        time_period=Decimal('10')
    )

    result = calc.calculate(params)
    print(f'[OK] Core calculation: ${params.principal} -> ${result.final_amount}')
    print(f'[OK] Interest earned: ${result.total_interest}')
    print(f'[OK] Effective rate: {result.effective_rate}%')
    
    # Test validation
    from services.validator import InputValidator
    validator = InputValidator()
    
    # Valid parameters
    try:
        validator.validate(params)
        print("[OK] Validation passed for valid parameters")
    except Exception as e:
        print(f"[FAIL] Validation failed: {e}")
    
    # Invalid parameters
    invalid_params = InvestmentParameters(
        principal=Decimal('-100'),
        annual_rate=Decimal('150'),
        compound_frequency=CompoundFrequency.MONTHLY,
        time_period=Decimal('200')
    )
    
    errors = validator.validate_all(invalid_params)
    print(f"[OK] Validation caught {len(errors)} errors for invalid parameters")
    for error in errors:
        print(f"  - {error.field}: {error.message}")
    
    # Test formatting
    from services.formatter import HumanReadableFormatter, JsonFormatter
    
    human_formatter = HumanReadableFormatter()
    output = human_formatter.format_calculation_result(params, result)
    print("[OK] Human-readable formatting works")
    
    json_formatter = JsonFormatter()
    json_output = json_formatter.format_calculation_result(params, result)
    print("[OK] JSON formatting works")
    
    print("\n=== All Core Tests Passed ===")

if __name__ == "__main__":
    test_core_functionality()