"""
Integration test for employer 401k match calculation (Quickstart Scenario 2).

This test verifies employer match contributions are properly calculated.
This test MUST FAIL initially as no implementation exists yet.
"""
import pytest
import subprocess
import json
from decimal import Decimal


class TestEmployerMatchCalculation:
    """Integration test for Quickstart Scenario 2: Employer 401k match."""
    
    @pytest.fixture
    def employer_match_scenario(self):
        """Parameters for Scenario 2 from quickstart guide."""
        return {
            'current_age': 35,
            'retirement_age': 65,
            'current_savings': 50000,
            'target_income': 100000,
            'return_rate': 8.0,
            'employer_match': 50,  # 50% match
            'employer_match_limit': 5000  # Max $5000/year
        }
    
    def test_cli_employer_match_calculation(self, employer_match_scenario):
        """
        T009: Test CLI includes employer match in calculations.
        
        This test MUST FAIL initially - CLI employer match args don't exist yet.
        """
        # Execute CLI with employer match parameters
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement',
            '--current-age', str(employer_match_scenario['current_age']),
            '--retirement-age', str(employer_match_scenario['retirement_age']),
            '--current-savings', str(employer_match_scenario['current_savings']),
            '--target-income', str(employer_match_scenario['target_income']),
            '--return-rate', str(employer_match_scenario['return_rate']),
            '--employer-match', str(employer_match_scenario['employer_match']),
            '--employer-match-limit', str(employer_match_scenario['employer_match_limit'])
        ], capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        # Verify employer match is mentioned in output
        output = result.stdout.lower()
        assert 'employer match' in output or 'employer' in output
        assert 'total employer match' in output or 'match' in output
        
        # Verify JSON output includes employer match
        json_result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement',
            '--current-age', str(employer_match_scenario['current_age']),
            '--retirement-age', str(employer_match_scenario['retirement_age']),
            '--current-savings', str(employer_match_scenario['current_savings']),
            '--target-income', str(employer_match_scenario['target_income']),
            '--return-rate', str(employer_match_scenario['return_rate']),
            '--employer-match', str(employer_match_scenario['employer_match']),
            '--employer-match-limit', str(employer_match_scenario['employer_match_limit']),
            '--format', 'json'
        ], capture_output=True, text=True)
        
        assert json_result.returncode == 0
        data = json.loads(json_result.stdout)
        assert 'total_employer_match' in data
        assert float(data['total_employer_match']) > 0
    
    def test_employer_match_reduces_required_savings(self, employer_match_scenario):
        """
        Test that employer match reduces required personal monthly savings.
        
        This test MUST FAIL initially - calculation logic doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.parameters import RetirementParameters
        from src.models.retirement.account_contribution import AccountContribution
        from src.models.retirement.account_type import AccountType
        
        calculator = RetirementCalculatorService()
        
        # Calculate without employer match
        params_no_match = RetirementParameters(
            current_age=Decimal(str(employer_match_scenario['current_age'])),
            retirement_age=Decimal(str(employer_match_scenario['retirement_age'])),
            current_savings=Decimal(str(employer_match_scenario['current_savings'])),
            target_annual_income=Decimal(str(employer_match_scenario['target_income'])),
            expected_return_rate=Decimal(str(employer_match_scenario['return_rate'])),
            inflation_rate=Decimal('3.0')
        )
        
        result_no_match = calculator.calculate_retirement_projection(params_no_match)
        
        # Calculate with employer match
        account_contribution = AccountContribution(
            account_type=AccountType.TRADITIONAL_401K,
            monthly_contribution=Decimal('1000'),  # Example contribution
            employer_match_rate=Decimal(str(employer_match_scenario['employer_match'])),
            employer_match_limit=Decimal(str(employer_match_scenario['employer_match_limit'])),
            contribution_limit=Decimal('23000'),  # 2024 401k limit
            tax_treatment=None  # Will be set by account type
        )
        
        params_with_match = RetirementParameters(
            current_age=Decimal(str(employer_match_scenario['current_age'])),
            retirement_age=Decimal(str(employer_match_scenario['retirement_age'])),
            current_savings=Decimal(str(employer_match_scenario['current_savings'])),
            target_annual_income=Decimal(str(employer_match_scenario['target_income'])),
            expected_return_rate=Decimal(str(employer_match_scenario['return_rate'])),
            inflation_rate=Decimal('3.0')
        )
        params_with_match.account_contributions = [account_contribution]
        
        result_with_match = calculator.calculate_retirement_projection(params_with_match)
        
        # Verify employer match reduces required personal savings
        assert result_with_match.monthly_savings_needed < result_no_match.monthly_savings_needed
        assert result_with_match.total_employer_match > 0
        
        # Verify total employer match is reasonable over 30 years
        years_to_retirement = 30
        max_annual_match = Decimal(str(employer_match_scenario['employer_match_limit']))
        expected_max_total_match = max_annual_match * years_to_retirement
        assert result_with_match.total_employer_match <= expected_max_total_match
    
    def test_employer_match_calculation_accuracy(self, employer_match_scenario):
        """
        Test accurate calculation of employer match amounts.
        
        This test MUST FAIL initially - match calculation logic doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.account_contribution import AccountContribution
        from src.models.retirement.account_type import AccountType
        
        calculator = RetirementCalculatorService()
        
        # Test match calculation for different contribution levels
        test_cases = [
            {'monthly_contribution': 500, 'expected_monthly_match': 250},   # Below limit
            {'monthly_contribution': 1000, 'expected_monthly_match': 417},  # At limit ($5000/12)
            {'monthly_contribution': 2000, 'expected_monthly_match': 417},  # Above limit
        ]
        
        for case in test_cases:
            account_contribution = AccountContribution(
                account_type=AccountType.TRADITIONAL_401K,
                monthly_contribution=Decimal(str(case['monthly_contribution'])),
                employer_match_rate=Decimal(str(employer_match_scenario['employer_match'])),
                employer_match_limit=Decimal(str(employer_match_scenario['employer_match_limit'])),
                contribution_limit=Decimal('23000'),
                tax_treatment=None
            )
            
            monthly_match = calculator.calculate_monthly_employer_match(account_contribution)
            expected_match = Decimal(str(case['expected_monthly_match']))
            
            # Allow small rounding differences
            assert abs(monthly_match - expected_match) < Decimal('1.00')
    
    def test_gui_employer_match_fields(self, employer_match_scenario):
        """
        Test that GUI provides employer match input fields.
        
        This test MUST FAIL initially - GUI employer match fields don't exist yet.
        """
        from src.gui.app import CalculatorApp
        import tkinter as tk
        
        root = tk.Tk()
        app = CalculatorApp(root)
        
        # Switch to retirement tab
        retirement_tab_index = None
        for i in range(app.notebook.index('end')):
            if 'retirement' in app.notebook.tab(i, 'text').lower():
                retirement_tab_index = i
                break
        
        assert retirement_tab_index is not None
        app.notebook.select(retirement_tab_index)
        
        # Verify employer match input fields exist
        assert hasattr(app, 'employer_match_rate_var')
        assert hasattr(app, 'employer_match_limit_var')
        assert hasattr(app, 'employer_match_rate_entry')
        assert hasattr(app, 'employer_match_limit_entry')
        
        # Test setting employer match values
        app.employer_match_rate_var.set(str(employer_match_scenario['employer_match']))
        app.employer_match_limit_var.set(str(employer_match_scenario['employer_match_limit']))
        
        # Verify values are set correctly
        assert app.employer_match_rate_var.get() == str(employer_match_scenario['employer_match'])
        assert app.employer_match_limit_var.get() == str(employer_match_scenario['employer_match_limit'])
        
        root.destroy()
    
    def test_multiple_account_types_with_match(self, employer_match_scenario):
        """
        Test employer match with different account types.
        
        This test MUST FAIL initially - account type handling doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.account_contribution import AccountContribution
        from src.models.retirement.account_type import AccountType
        from src.models.retirement.tax_treatment import TaxTreatment
        
        calculator = RetirementCalculatorService()
        
        # Test Traditional 401k with match
        traditional_401k = AccountContribution(
            account_type=AccountType.TRADITIONAL_401K,
            monthly_contribution=Decimal('1000'),
            employer_match_rate=Decimal(str(employer_match_scenario['employer_match'])),
            employer_match_limit=Decimal(str(employer_match_scenario['employer_match_limit'])),
            contribution_limit=Decimal('23000'),
            tax_treatment=TaxTreatment.PRE_TAX
        )
        
        # Test Roth 401k with match
        roth_401k = AccountContribution(
            account_type=AccountType.ROTH_401K,
            monthly_contribution=Decimal('1000'),
            employer_match_rate=Decimal(str(employer_match_scenario['employer_match'])),
            employer_match_limit=Decimal(str(employer_match_scenario['employer_match_limit'])),
            contribution_limit=Decimal('23000'),
            tax_treatment=TaxTreatment.POST_TAX
        )
        
        # Both should get same employer match (match is always pre-tax)
        traditional_match = calculator.calculate_monthly_employer_match(traditional_401k)
        roth_match = calculator.calculate_monthly_employer_match(roth_401k)
        
        assert traditional_match == roth_match
        assert traditional_match > 0
    
    def test_employer_match_edge_cases(self, employer_match_scenario):
        """
        Test edge cases for employer match calculations.
        
        This test MUST FAIL initially - edge case handling doesn't exist yet.
        """
        from src.services.retirement.calculator import RetirementCalculatorService
        from src.models.retirement.account_contribution import AccountContribution
        from src.models.retirement.account_type import AccountType
        
        calculator = RetirementCalculatorService()
        
        # Test zero match rate
        zero_match = AccountContribution(
            account_type=AccountType.TRADITIONAL_401K,
            monthly_contribution=Decimal('1000'),
            employer_match_rate=Decimal('0'),
            employer_match_limit=Decimal('0'),
            contribution_limit=Decimal('23000'),
            tax_treatment=None
        )
        
        match_amount = calculator.calculate_monthly_employer_match(zero_match)
        assert match_amount == Decimal('0')
        
        # Test 100% match rate
        full_match = AccountContribution(
            account_type=AccountType.TRADITIONAL_401K,
            monthly_contribution=Decimal('500'),
            employer_match_rate=Decimal('100'),
            employer_match_limit=Decimal('6000'),  # $500/month = $6000/year
            contribution_limit=Decimal('23000'),
            tax_treatment=None
        )
        
        match_amount = calculator.calculate_monthly_employer_match(full_match)
        assert match_amount == Decimal('500')  # Should match full contribution