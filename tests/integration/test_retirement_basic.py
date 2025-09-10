"""
Integration test for basic retirement calculation (Quickstart Scenario 1).

Goal: 30-year-old with $25,000 wants to retire at 65 with $1M target
This test MUST FAIL initially as no implementation exists yet.
"""
import pytest
import subprocess
import json
from decimal import Decimal


class TestBasicRetirementCalculation:
    """Integration test for Quickstart Scenario 1: Basic retirement calculation."""
    
    @pytest.fixture
    def scenario_parameters(self):
        """Parameters for Scenario 1 from quickstart guide."""
        return {
            'current_age': 30,
            'retirement_age': 65,
            'current_savings': 25000,
            'target_income': 80000,
            'return_rate': 7.0,
            'inflation_rate': 3.0
        }
    
    def test_cli_basic_calculation(self, scenario_parameters):
        """
        T008: Test CLI performs basic retirement calculation correctly.
        
        This test MUST FAIL initially - CLI command doesn't exist yet.
        """
        # Execute CLI command from Scenario 1
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement',
            '--current-age', str(scenario_parameters['current_age']),
            '--retirement-age', str(scenario_parameters['retirement_age']),
            '--current-savings', str(scenario_parameters['current_savings']),
            '--target-income', str(scenario_parameters['target_income']),
            '--return-rate', str(scenario_parameters['return_rate']),
            '--inflation-rate', str(scenario_parameters['inflation_rate'])
        ], capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        # Verify output contains expected elements
        output = result.stdout
        assert 'Monthly savings needed' in output or 'monthly savings needed' in output
        assert 'Projected savings' in output or 'projected savings' in output
        assert '$' in output  # Should have currency formatting
        
        # Verify reasonable calculation results (from quickstart expectations)
        # Monthly savings should be in $1,000-2,000 range for these parameters
        assert any(char.isdigit() for char in output), "Output should contain numbers"
    
    def test_gui_basic_calculation(self, scenario_parameters):
        """
        Test GUI performs basic retirement calculation correctly.
        
        This test MUST FAIL initially - GUI retirement tab doesn't exist yet.
        """
        # Import GUI components - will fail until implemented
        from src.gui.app import CalculatorApp
        import tkinter as tk
        
        # Create test GUI instance
        root = tk.Tk()
        app = CalculatorApp(root)
        
        # Verify retirement tab exists
        assert hasattr(app, 'retirement_tab') or 'Retirement' in str(app.notebook.tabs())
        
        # Test basic GUI interaction
        # Switch to retirement tab
        retirement_tab_index = None
        for i in range(app.notebook.index('end')):
            if 'retirement' in app.notebook.tab(i, 'text').lower():
                retirement_tab_index = i
                break
        
        assert retirement_tab_index is not None, "Retirement tab not found"
        app.notebook.select(retirement_tab_index)
        
        # Fill in scenario parameters
        # Note: This will fail until GUI components exist
        app.current_age_var.set(str(scenario_parameters['current_age']))
        app.retirement_age_var.set(str(scenario_parameters['retirement_age']))
        app.current_savings_var.set(str(scenario_parameters['current_savings']))
        app.target_income_var.set(str(scenario_parameters['target_income']))
        app.return_rate_var.set(str(scenario_parameters['return_rate']))
        app.inflation_rate_var.set(str(scenario_parameters['inflation_rate']))
        
        # Trigger calculation
        app._on_calculate_retirement()
        
        # Verify results are displayed
        # This will fail until results display is implemented
        assert app.monthly_savings_result.get() != ""
        assert app.projected_savings_result.get() != ""
        
        root.destroy()
    
    def test_calculation_accuracy(self, scenario_parameters):
        """
        Test that calculation results are mathematically reasonable.
        
        This test MUST FAIL initially - calculation service doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.parameters import RetirementParameters
        
        # Create service instance
        calculator = RetirementCalculatorService()
        
        # Create parameters
        params = RetirementParameters(
            current_age=Decimal(str(scenario_parameters['current_age'])),
            retirement_age=Decimal(str(scenario_parameters['retirement_age'])),
            current_savings=Decimal(str(scenario_parameters['current_savings'])),
            target_annual_income=Decimal(str(scenario_parameters['target_income'])),
            expected_return_rate=Decimal(str(scenario_parameters['return_rate'])),
            inflation_rate=Decimal(str(scenario_parameters['inflation_rate']))
        )
        
        # Perform calculation
        result = calculator.calculate_retirement_projection(params)
        
        # Verify reasonable results based on quickstart expectations
        years_to_retirement = 35  # 65 - 30
        
        # Monthly savings should be positive and reasonable
        assert result.monthly_savings_needed > 0
        assert result.monthly_savings_needed < Decimal('10000')  # Sanity check
        
        # Projected savings should be substantial after 35 years
        assert result.projected_savings > Decimal('100000')
        
        # With compound growth, projected should be much larger than total contributions
        expected_total_contributions = result.monthly_savings_needed * 12 * years_to_retirement
        assert result.projected_savings > expected_total_contributions
        
        # Verify inflation adjustment
        assert result.inflation_adjusted_target > Decimal(str(scenario_parameters['target_income']))
    
    def test_export_functionality(self, scenario_parameters):
        """
        Test that calculation results can be exported to clipboard.
        
        This test MUST FAIL initially - export functionality doesn't exist yet.
        """
        from src.gui.app import CalculatorApp
        import tkinter as tk
        
        # Set up GUI and perform calculation
        root = tk.Tk()
        app = CalculatorApp(root)
        
        # Switch to retirement tab and calculate
        # (Implementation details will fail until GUI exists)
        retirement_tab_index = 0  # Placeholder
        app.notebook.select(retirement_tab_index)
        
        # Set parameters and calculate
        # This will fail until GUI components exist
        app._perform_retirement_calculation(scenario_parameters)
        
        # Test export to clipboard
        app._on_export_retirement_to_clipboard()
        
        # Verify clipboard contains results
        clipboard_content = root.clipboard_get()
        assert 'Retirement Planning Calculation' in clipboard_content
        assert 'Monthly savings needed' in clipboard_content
        assert '$' in clipboard_content
        
        root.destroy()
    
    def test_error_handling(self):
        """
        Test error handling for invalid inputs in basic calculation.
        
        This test MUST FAIL initially - error handling doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.parameters import RetirementParameters, InvalidParametersError
        
        calculator = RetirementCalculatorService()
        
        # Test invalid age parameters
        with pytest.raises(InvalidParametersError):
            params = RetirementParameters(
                current_age=Decimal('15'),  # Too young
                retirement_age=Decimal('65'),
                current_savings=Decimal('25000'),
                target_annual_income=Decimal('80000'),
                expected_return_rate=Decimal('7.0'),
                inflation_rate=Decimal('3.0')
            )
            calculator.calculate_retirement_projection(params)
        
        # Test retirement age before current age
        with pytest.raises(InvalidParametersError):
            params = RetirementParameters(
                current_age=Decimal('65'),
                retirement_age=Decimal('55'),  # Invalid: before current age
                current_savings=Decimal('25000'),
                target_annual_income=Decimal('80000'),
                expected_return_rate=Decimal('7.0'),
                inflation_rate=Decimal('3.0')
            )
            calculator.calculate_retirement_projection(params)
    
    def test_precision_maintenance(self, scenario_parameters):
        """
        Test that Decimal precision is maintained throughout calculation.
        
        This test MUST FAIL initially - calculation service doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.parameters import RetirementParameters
        
        calculator = RetirementCalculatorService()
        
        params = RetirementParameters(
            current_age=Decimal(str(scenario_parameters['current_age'])),
            retirement_age=Decimal(str(scenario_parameters['retirement_age'])),
            current_savings=Decimal(str(scenario_parameters['current_savings'])),
            target_annual_income=Decimal(str(scenario_parameters['target_income'])),
            expected_return_rate=Decimal(str(scenario_parameters['return_rate'])),
            inflation_rate=Decimal(str(scenario_parameters['inflation_rate']))
        )
        
        result = calculator.calculate_retirement_projection(params)
        
        # Verify all results are Decimal type (not float)
        assert isinstance(result.projected_savings, Decimal)
        assert isinstance(result.monthly_savings_needed, Decimal)
        assert isinstance(result.total_contributions, Decimal)
        assert isinstance(result.inflation_adjusted_target, Decimal)
        assert isinstance(result.retirement_gap, Decimal)
        
        # Verify appropriate precision (financial calculations need cent precision)
        assert result.projected_savings.as_tuple().exponent >= -2
        assert result.monthly_savings_needed.as_tuple().exponent >= -2