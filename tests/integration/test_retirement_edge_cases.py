"""
Integration test for edge cases and error handling (Quickstart Scenario 6).

This test verifies the system handles invalid inputs gracefully.
This test MUST FAIL initially as no error handling exists yet.
"""
import pytest
import subprocess
from decimal import Decimal


class TestRetirementEdgeCases:
    """Integration test for Quickstart Scenario 6: Edge cases and error handling."""
    
    def test_cli_invalid_age_handling(self):
        """
        T013: Test CLI handles invalid age inputs gracefully.
        
        This test MUST FAIL initially - age validation doesn't exist yet.
        """
        # Test age too young (under 18)
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement',
            '--current-age', '15',  # Invalid
            '--retirement-age', '65',
            '--current-savings', '0',
            '--target-income', '50000'
        ], capture_output=True, text=True)
        
        assert result.returncode == 1, "Should fail with invalid age"
        error_output = (result.stderr + result.stdout).lower()
        assert 'age' in error_output, "Error should mention age"
        
        # Test age too old (over 100)
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement',
            '--current-age', '105',  # Invalid
            '--retirement-age', '110',
            '--current-savings', '0',
            '--target-income', '50000'
        ], capture_output=True, text=True)
        
        assert result.returncode == 1, "Should fail with invalid age"
    
    def test_cli_retirement_before_current_age(self):
        """
        Test CLI handles retirement age before current age.
        
        This test MUST FAIL initially - age logic validation doesn't exist yet.
        """
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement',
            '--current-age', '65',
            '--retirement-age', '55',  # Invalid: before current age
            '--current-savings', '100000',
            '--target-income', '50000'
        ], capture_output=True, text=True)
        
        assert result.returncode == 1, "Should fail when retirement age < current age"
        error_output = (result.stderr + result.stdout).lower()
        assert 'retirement age' in error_output or 'age' in error_output
    
    def test_cli_negative_savings(self):
        """
        Test CLI handles negative savings input.
        
        This test MUST FAIL initially - savings validation doesn't exist yet.
        """
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement',
            '--current-age', '30',
            '--retirement-age', '65',
            '--current-savings', '-5000',  # Invalid: negative
            '--target-income', '50000'
        ], capture_output=True, text=True)
        
        assert result.returncode == 1, "Should fail with negative savings"
        error_output = (result.stderr + result.stdout).lower()
        assert 'savings' in error_output or 'negative' in error_output
    
    def test_cli_missing_required_arguments(self):
        """
        Test CLI handles missing required arguments.
        
        This test MUST FAIL initially - argument validation doesn't exist yet.
        """
        # Test completely missing arguments
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement'
        ], capture_output=True, text=True)
        
        assert result.returncode != 0, "Should fail with missing arguments"
        
        # Test partially missing arguments
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement',
            '--current-age', '30'
            # Missing other required args
        ], capture_output=True, text=True)
        
        assert result.returncode != 0, "Should fail with incomplete arguments"
        error_output = (result.stderr + result.stdout).lower()
        assert 'required' in error_output
    
    def test_service_layer_edge_cases(self):
        """
        Test service layer handles edge cases properly.
        
        This test MUST FAIL initially - service layer doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.parameters import RetirementParameters, InvalidParametersError
        
        calculator = RetirementCalculatorService()
        
        # Test zero years to retirement
        with pytest.raises(InvalidParametersError):
            params = RetirementParameters(
                current_age=Decimal('65'),
                retirement_age=Decimal('65'),  # Same as current age
                current_savings=Decimal('100000'),
                target_annual_income=Decimal('50000'),
                expected_return_rate=Decimal('7.0'),
                inflation_rate=Decimal('3.0')
            )
            calculator.calculate_retirement_projection(params)
        
        # Test extreme return rates
        with pytest.raises(InvalidParametersError):
            params = RetirementParameters(
                current_age=Decimal('30'),
                retirement_age=Decimal('65'),
                current_savings=Decimal('25000'),
                target_annual_income=Decimal('80000'),
                expected_return_rate=Decimal('100'),  # 100% return - unrealistic
                inflation_rate=Decimal('3.0')
            )
            calculator.calculate_retirement_projection(params)
        
        # Test negative return rates
        with pytest.raises(InvalidParametersError):
            params = RetirementParameters(
                current_age=Decimal('30'),
                retirement_age=Decimal('65'),
                current_savings=Decimal('25000'),
                target_annual_income=Decimal('80000'),
                expected_return_rate=Decimal('-5'),  # Negative return
                inflation_rate=Decimal('3.0')
            )
            calculator.calculate_retirement_projection(params)
    
    def test_extreme_calculation_values(self):
        """
        Test system handles extreme but valid calculation values.
        
        This test MUST FAIL initially - calculation logic doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.parameters import RetirementParameters
        
        calculator = RetirementCalculatorService()
        
        # Test very large target income
        params = RetirementParameters(
            current_age=Decimal('25'),
            retirement_age=Decimal('65'),
            current_savings=Decimal('0'),
            target_annual_income=Decimal('1000000'),  # $1M annual income
            expected_return_rate=Decimal('7.0'),
            inflation_rate=Decimal('3.0')
        )
        
        result = calculator.calculate_retirement_projection(params)
        
        # Should handle extreme values without crashing
        assert result is not None
        assert result.monthly_savings_needed > 0
        assert isinstance(result.projected_savings, Decimal)
        
        # Test very small target income
        params_small = RetirementParameters(
            current_age=Decimal('30'),
            retirement_age=Decimal('65'),
            current_savings=Decimal('500000'),  # Already have enough
            target_annual_income=Decimal('20000'),  # Small target
            expected_return_rate=Decimal('7.0'),
            inflation_rate=Decimal('3.0')
        )
        
        result_small = calculator.calculate_retirement_projection(params_small)
        
        # Should show surplus (negative gap)
        assert result_small.retirement_gap <= 0  # Surplus or break-even
        assert result_small.monthly_savings_needed >= 0  # Could be zero
    
    def test_zero_values_handling(self):
        """
        Test system handles zero values appropriately.
        
        This test MUST FAIL initially - zero value logic doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.parameters import RetirementParameters
        
        calculator = RetirementCalculatorService()
        
        # Test zero current savings
        params = RetirementParameters(
            current_age=Decimal('30'),
            retirement_age=Decimal('65'),
            current_savings=Decimal('0'),  # Starting from zero
            target_annual_income=Decimal('50000'),
            expected_return_rate=Decimal('7.0'),
            inflation_rate=Decimal('3.0')
        )
        
        result = calculator.calculate_retirement_projection(params)
        assert result.monthly_savings_needed > 0
        assert result.total_contributions > 0
        
        # Test zero inflation rate
        params_no_inflation = RetirementParameters(
            current_age=Decimal('30'),
            retirement_age=Decimal('65'),
            current_savings=Decimal('25000'),
            target_annual_income=Decimal('50000'),
            expected_return_rate=Decimal('7.0'),
            inflation_rate=Decimal('0')  # No inflation
        )
        
        result_no_inflation = calculator.calculate_retirement_projection(params_no_inflation)
        # With no inflation, target should equal input
        assert result_no_inflation.inflation_adjusted_target == Decimal('50000')
        
        # Test zero return rate
        params_no_return = RetirementParameters(
            current_age=Decimal('30'),
            retirement_age=Decimal('65'),
            current_savings=Decimal('25000'),
            target_annual_income=Decimal('50000'),
            expected_return_rate=Decimal('0'),  # No growth
            inflation_rate=Decimal('3.0')
        )
        
        result_no_return = calculator.calculate_retirement_projection(params_no_return)
        # With no return, savings needed will be much higher
        assert result_no_return.monthly_savings_needed > result.monthly_savings_needed
    
    def test_gui_error_handling(self):
        """
        Test GUI handles invalid inputs gracefully.
        
        This test MUST FAIL initially - GUI error handling doesn't exist yet.
        """
        from src.gui.app import CalculatorApp
        import tkinter as tk
        
        root = tk.Tk()
        app = CalculatorApp(root)
        
        # Switch to retirement tab
        retirement_tab_index = 0  # Will be set properly when tabs exist
        app.notebook.select(retirement_tab_index)
        
        # Test invalid text input in numeric fields
        app.current_age_var.set("not a number")
        app.retirement_age_var.set("65")
        app.current_savings_var.set("25000")
        app.target_income_var.set("80000")
        
        # Attempt calculation - should handle gracefully
        try:
            app._on_calculate_retirement()
            # Should show error message, not crash
            assert app.status_var.get().lower().find('error') != -1
        except Exception as e:
            # Should not crash with unhandled exception
            pytest.fail(f"GUI crashed with unhandled exception: {e}")
        
        # Test empty required fields
        app.current_age_var.set("")
        app.retirement_age_var.set("")
        app.current_savings_var.set("")
        app.target_income_var.set("")
        
        try:
            app._on_calculate_retirement()
            # Should show validation error
            assert app.status_var.get().lower().find('required') != -1 or \
                   app.status_var.get().lower().find('error') != -1
        except Exception as e:
            pytest.fail(f"GUI crashed with empty fields: {e}")
        
        root.destroy()
    
    def test_calculation_overflow_protection(self):
        """
        Test system protects against calculation overflow.
        
        This test MUST FAIL initially - overflow protection doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.parameters import RetirementParameters, CalculationOverflowError
        
        calculator = RetirementCalculatorService()
        
        # Test parameters that could cause overflow
        with pytest.raises(CalculationOverflowError):
            params = RetirementParameters(
                current_age=Decimal('18'),
                retirement_age=Decimal('100'),  # 82 years
                current_savings=Decimal('0'),
                target_annual_income=Decimal('10000000'),  # $10M annual
                expected_return_rate=Decimal('50'),  # 50% annual return
                inflation_rate=Decimal('20')  # 20% inflation
            )
            calculator.calculate_retirement_projection(params)
    
    def test_impossible_target_detection(self):
        """
        Test system detects when target is mathematically impossible.
        
        This test MUST FAIL initially - impossibility detection doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.parameters import RetirementParameters, ImpossibleTargetError
        
        calculator = RetirementCalculatorService()
        
        # Test impossible scenario: need $10M annual but only 1 year to save
        # and negative real return (return < inflation)
        with pytest.raises(ImpossibleTargetError):
            params = RetirementParameters(
                current_age=Decimal('64'),
                retirement_age=Decimal('65'),  # Only 1 year
                current_savings=Decimal('1000'),
                target_annual_income=Decimal('10000000'),  # $10M needed
                expected_return_rate=Decimal('2'),  # Low return
                inflation_rate=Decimal('10')  # High inflation
            )
            calculator.calculate_retirement_projection(params)