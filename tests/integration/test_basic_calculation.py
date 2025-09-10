"""
T008: Integration test for basic calculation scenario
This test validates the core calculation workflow.
MUST FAIL until implementation is complete.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

import pytest
from decimal import Decimal
from services.calculator import CompoundInterestCalculator
from models.investment import InvestmentParameters
from models.frequency import CompoundFrequency


def test_basic_compound_interest_calculation():
    """Test basic compound interest calculation with monthly compounding."""
    calculator = CompoundInterestCalculator()
    
    parameters = InvestmentParameters(
        principal=Decimal("1000.00"),
        annual_rate=Decimal("5.0"), 
        compound_frequency=CompoundFrequency.MONTHLY,
        time_period=Decimal("10")
    )
    
    result = calculator.calculate(parameters)
    
    # Expected: A = P(1 + r/n)^(n*t) = 1000(1 + 0.05/12)^(12*10)
    # Should be approximately $1647.01
    assert abs(result.final_amount - Decimal("1647.01")) < Decimal("0.1")
    assert abs(result.total_interest - Decimal("647.01")) < Decimal("0.1")
    assert abs(result.effective_rate - Decimal("5.116")) < Decimal("0.01")
    assert result.calculation_timestamp is not None


def test_annual_compounding_calculation():
    """Test calculation with annual compounding."""
    calculator = CompoundInterestCalculator()
    
    parameters = InvestmentParameters(
        principal=Decimal("5000.00"),
        annual_rate=Decimal("7.5"),
        compound_frequency=CompoundFrequency.ANNUALLY,
        time_period=Decimal("15")
    )
    
    result = calculator.calculate(parameters)
    
    # Expected: A = 5000(1 + 0.075/1)^(1*15) = 5000(1.075)^15 ≈ $14,888.64
    assert result.final_amount > Decimal("14800")
    assert result.final_amount < Decimal("15000") 
    assert result.total_interest == result.final_amount - parameters.principal


def test_zero_interest_rate():
    """Test calculation with zero interest rate."""
    calculator = CompoundInterestCalculator()
    
    parameters = InvestmentParameters(
        principal=Decimal("2000.00"),
        annual_rate=Decimal("0.0"),
        compound_frequency=CompoundFrequency.MONTHLY,
        time_period=Decimal("5")
    )
    
    result = calculator.calculate(parameters)
    
    # With 0% interest, final amount should equal principal
    assert result.final_amount == parameters.principal
    assert result.total_interest == Decimal("0.0")
    assert result.effective_rate == Decimal("0.0")


def test_daily_compounding():
    """Test calculation with daily compounding."""
    calculator = CompoundInterestCalculator()
    
    parameters = InvestmentParameters(
        principal=Decimal("1500.00"),
        annual_rate=Decimal("4.5"),
        compound_frequency=CompoundFrequency.DAILY,
        time_period=Decimal("3")
    )
    
    result = calculator.calculate(parameters)
    
    # Daily compounding should give higher returns than annual
    # A = 1500(1 + 0.045/365)^(365*3)
    assert result.final_amount > Decimal("1715")  # More than annual compounding
    assert result.total_interest > Decimal("215")


def test_decimal_years():
    """Test calculation with decimal years (2.5 years)."""
    calculator = CompoundInterestCalculator()
    
    parameters = InvestmentParameters(
        principal=Decimal("3000.00"),
        annual_rate=Decimal("6.0"),
        compound_frequency=CompoundFrequency.QUARTERLY,
        time_period=Decimal("2.5")  # 2.5 years
    )
    
    result = calculator.calculate(parameters)
    
    # Should handle fractional years correctly
    assert result.final_amount > parameters.principal
    assert result.total_interest > Decimal("0")
    assert result.final_amount == parameters.principal + result.total_interest


def test_high_precision_calculation():
    """Test that calculations maintain high precision using Decimal."""
    calculator = CompoundInterestCalculator()
    
    parameters = InvestmentParameters(
        principal=Decimal("1234.56"),
        annual_rate=Decimal("5.1234"),  # 4 decimal places
        compound_frequency=CompoundFrequency.MONTHLY,
        time_period=Decimal("7.25")     # Decimal years
    )
    
    result = calculator.calculate(parameters)
    
    # Should handle precision correctly
    assert isinstance(result.final_amount, Decimal)
    assert isinstance(result.total_interest, Decimal) 
    assert isinstance(result.effective_rate, Decimal)
    
    # Result should be different from rounded calculation
    assert result.final_amount != result.final_amount.quantize(Decimal('1'))


def test_maximum_values():
    """Test calculation with maximum allowed values."""
    calculator = CompoundInterestCalculator()
    
    parameters = InvestmentParameters(
        principal=Decimal("1000000000"),  # $1B max
        annual_rate=Decimal("100.0"),     # 100% max
        compound_frequency=CompoundFrequency.DAILY,
        time_period=Decimal("100")        # 100 years max
    )
    
    result = calculator.calculate(parameters)
    
    # Should handle extreme values without overflow
    assert result.final_amount > parameters.principal
    assert result.total_interest > Decimal("0")
    assert isinstance(result.final_amount, Decimal)