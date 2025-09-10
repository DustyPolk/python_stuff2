"""
T013: Integration test for edge cases (zero rate, max values)
This test validates system behavior at boundary conditions.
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


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up calculator instance."""
        self.calculator = CompoundInterestCalculator()
    
    def test_zero_interest_rate_all_frequencies(self):
        """Test zero interest rate with all compounding frequencies."""
        principal = Decimal("1000.00")
        test_cases = [
            CompoundFrequency.ANNUALLY,
            CompoundFrequency.SEMI_ANNUALLY,
            CompoundFrequency.QUARTERLY,
            CompoundFrequency.MONTHLY,
            CompoundFrequency.DAILY
        ]
        
        for frequency in test_cases:
            parameters = InvestmentParameters(
                principal=principal,
                annual_rate=Decimal("0.0"),
                compound_frequency=frequency,
                time_period=Decimal("10")
            )
            
            result = self.calculator.calculate(parameters)
            
            # With 0% interest, final amount should always equal principal
            assert result.final_amount == principal
            assert result.total_interest == Decimal("0.0")
            assert result.effective_rate == Decimal("0.0")
    
    def test_maximum_principal_amount(self):
        """Test calculation with maximum allowed principal ($1 billion)."""
        parameters = InvestmentParameters(
            principal=Decimal("1000000000.00"),  # $1 billion
            annual_rate=Decimal("5.0"),
            compound_frequency=CompoundFrequency.ANNUALLY,
            time_period=Decimal("1")  # 1 year to avoid overflow
        )
        
        result = self.calculator.calculate(parameters)
        
        # Should handle large numbers without overflow
        expected_final = parameters.principal * Decimal("1.05")  # Simple annual
        assert abs(result.final_amount - expected_final) < Decimal("1000")  # Allow some precision variance
        assert result.total_interest > Decimal("0")
        assert result.effective_rate == Decimal("5.0")
    
    def test_maximum_interest_rate(self):
        """Test calculation with maximum allowed interest rate (100%)."""
        parameters = InvestmentParameters(
            principal=Decimal("1000.00"),
            annual_rate=Decimal("100.0"),  # 100% interest
            compound_frequency=CompoundFrequency.ANNUALLY,
            time_period=Decimal("1")
        )
        
        result = self.calculator.calculate(parameters)
        
        # At 100% annual interest for 1 year: A = 1000(1 + 1)^1 = 2000
        assert result.final_amount == Decimal("2000.00")
        assert result.total_interest == Decimal("1000.00")
        assert result.effective_rate == Decimal("100.0")
    
    def test_maximum_time_period(self):
        """Test calculation with maximum allowed time period (100 years)."""
        parameters = InvestmentParameters(
            principal=Decimal("1000.00"),
            annual_rate=Decimal("1.0"),  # Low rate to prevent overflow
            compound_frequency=CompoundFrequency.ANNUALLY,
            time_period=Decimal("100")  # 100 years
        )
        
        result = self.calculator.calculate(parameters)
        
        # Should handle long time periods
        # A = 1000(1.01)^100 ≈ 2704.81
        assert result.final_amount > Decimal("2700")
        assert result.final_amount < Decimal("2710")
        assert result.total_interest > Decimal("1700")
    
    def test_minimum_principal_amount(self):
        """Test calculation with minimum principal (1 cent)."""
        parameters = InvestmentParameters(
            principal=Decimal("0.01"),
            annual_rate=Decimal("100.0"),  # High rate to see meaningful change
            compound_frequency=CompoundFrequency.ANNUALLY,
            time_period=Decimal("1")
        )
        
        result = self.calculator.calculate(parameters)
        
        # Should handle very small amounts
        assert result.final_amount == Decimal("0.02")  # 1 cent becomes 2 cents
        assert result.total_interest == Decimal("0.01")
        assert result.effective_rate == Decimal("100.0")
    
    def test_minimum_time_period(self):
        """Test calculation with very small time period (0.01 years)."""
        parameters = InvestmentParameters(
            principal=Decimal("1000.00"),
            annual_rate=Decimal("12.0"),  # Monthly equivalent
            compound_frequency=CompoundFrequency.DAILY,
            time_period=Decimal("0.01")  # About 3.65 days
        )
        
        result = self.calculator.calculate(parameters)
        
        # Should handle very short periods
        assert result.final_amount > parameters.principal
        assert result.total_interest > Decimal("0")
        assert result.final_amount < Decimal("1010")  # Small change for short period
    
    def test_daily_compounding_high_rate_long_term(self):
        """Test daily compounding with high rate over long term (potential overflow risk)."""
        parameters = InvestmentParameters(
            principal=Decimal("100.00"),  # Small principal to prevent overflow
            annual_rate=Decimal("10.0"),
            compound_frequency=CompoundFrequency.DAILY,
            time_period=Decimal("50")
        )
        
        result = self.calculator.calculate(parameters)
        
        # Should handle without overflow/underflow
        assert result.final_amount > parameters.principal
        assert result.total_interest > Decimal("0")
        assert isinstance(result.final_amount, Decimal)
        # Daily compounding should give significant growth over 50 years at 10%
        assert result.final_amount > Decimal("10000")  # Should be much higher than principal
    
    def test_fractional_years_precision(self):
        """Test various fractional year values."""
        test_periods = [
            Decimal("0.25"),   # 3 months
            Decimal("0.5"),    # 6 months  
            Decimal("1.5"),    # 1.5 years
            Decimal("2.25"),   # 2.25 years
            Decimal("10.75")   # 10.75 years
        ]
        
        for period in test_periods:
            parameters = InvestmentParameters(
                principal=Decimal("1000.00"),
                annual_rate=Decimal("6.0"),
                compound_frequency=CompoundFrequency.MONTHLY,
                time_period=period
            )
            
            result = self.calculator.calculate(parameters)
            
            # Should handle fractional periods correctly
            assert result.final_amount > parameters.principal
            assert result.total_interest > Decimal("0")
            
            # Longer periods should generally yield more interest (with positive rate)
            if period >= Decimal("1.0"):
                assert result.total_interest >= Decimal("50")  # Some meaningful interest
    
    def test_very_high_precision_inputs(self):
        """Test inputs with many decimal places."""
        parameters = InvestmentParameters(
            principal=Decimal("1234.5678"),   # More than 2 decimal places
            annual_rate=Decimal("5.123456"),  # More than 4 decimal places
            compound_frequency=CompoundFrequency.DAILY,
            time_period=Decimal("3.14159")    # Pi years
        )
        
        # Should handle high precision (may round to spec limits)
        result = self.calculator.calculate(parameters)
        
        assert result.final_amount > parameters.principal
        assert isinstance(result.final_amount, Decimal)
        assert isinstance(result.total_interest, Decimal)
        assert isinstance(result.effective_rate, Decimal)
    
    def test_compound_frequency_edge_cases(self):
        """Test all compound frequencies with same parameters."""
        base_parameters = InvestmentParameters(
            principal=Decimal("1000.00"),
            annual_rate=Decimal("6.0"),
            compound_frequency=CompoundFrequency.ANNUALLY,  # Will be overridden
            time_period=Decimal("2")
        )
        
        frequencies = [
            (CompoundFrequency.ANNUALLY, 1),
            (CompoundFrequency.SEMI_ANNUALLY, 2),
            (CompoundFrequency.QUARTERLY, 4),
            (CompoundFrequency.MONTHLY, 12),
            (CompoundFrequency.DAILY, 365)
        ]
        
        results = []
        for frequency, n_value in frequencies:
            parameters = InvestmentParameters(
                principal=base_parameters.principal,
                annual_rate=base_parameters.annual_rate,
                compound_frequency=frequency,
                time_period=base_parameters.time_period
            )
            
            result = self.calculator.calculate(parameters)
            results.append((frequency, result.final_amount, n_value))
        
        # More frequent compounding should yield higher returns
        prev_amount = Decimal("0")
        for frequency, amount, n_value in results:
            assert amount > prev_amount  # Each should be higher than the previous
            assert amount > base_parameters.principal  # All should be higher than principal
            prev_amount = amount
    
    def test_effective_rate_calculation_accuracy(self):
        """Test that effective rate calculation is accurate for all frequencies."""
        # Effective rate formula: (1 + r/n)^n - 1
        test_cases = [
            (Decimal("5.0"), CompoundFrequency.ANNUALLY, Decimal("5.0")),        # Should equal nominal
            (Decimal("5.0"), CompoundFrequency.MONTHLY, Decimal("5.116")),       # Should be higher
            (Decimal("5.0"), CompoundFrequency.DAILY, Decimal("5.127")),         # Should be highest
        ]
        
        for nominal_rate, frequency, expected_effective in test_cases:
            parameters = InvestmentParameters(
                principal=Decimal("1000.00"),
                annual_rate=nominal_rate,
                compound_frequency=frequency,
                time_period=Decimal("1")  # 1 year for effective rate calculation
            )
            
            result = self.calculator.calculate(parameters)
            
            # Allow small tolerance for rounding
            assert abs(result.effective_rate - expected_effective) < Decimal("0.01")
    
    def test_numerical_stability(self):
        """Test numerical stability with extreme but valid combinations."""
        # Very small principal, very high rate, very long time
        parameters = InvestmentParameters(
            principal=Decimal("0.01"),     # 1 cent
            annual_rate=Decimal("99.99"),  # Near maximum rate
            compound_frequency=CompoundFrequency.DAILY,
            time_period=Decimal("99.99")   # Near maximum time
        )
        
        # Should complete without throwing overflow exceptions
        result = self.calculator.calculate(parameters)
        
        # Results should be finite Decimals
        assert result.final_amount.is_finite()
        assert result.total_interest.is_finite()
        assert result.effective_rate.is_finite()
        
        # Should be astronomically large but still calculable
        assert result.final_amount > parameters.principal