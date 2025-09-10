"""
Contract specification for RetirementCalculatorService

This file defines the expected interface and behavior for the retirement
calculation service. Used for contract testing.
"""
from decimal import Decimal
from datetime import datetime
from typing import List, Dict, Tuple
from abc import ABC, abstractmethod

# Contract Interfaces - Define expected behavior

class RetirementCalculatorServiceContract(ABC):
    """
    Contract for retirement calculation service
    
    This contract ensures the service provides all required
    retirement planning calculations with correct signatures.
    """
    
    @abstractmethod
    def calculate_retirement_projection(
        self, 
        parameters: 'RetirementParameters'
    ) -> 'RetirementResult':
        """
        Calculate retirement projection based on parameters.
        
        Args:
            parameters: RetirementParameters with all required fields
            
        Returns:
            RetirementResult with projected savings, gaps, and recommendations
            
        Raises:
            InvalidParametersError: If parameters fail validation
            CalculationError: If calculation cannot be completed
        """
        pass
    
    @abstractmethod
    def calculate_required_monthly_savings(
        self, 
        parameters: 'RetirementParameters',
        target_amount: Decimal
    ) -> Decimal:
        """
        Calculate monthly savings needed to reach target amount.
        
        Args:
            parameters: RetirementParameters with time horizon and return rate
            target_amount: Target retirement savings amount
            
        Returns:
            Required monthly savings amount
            
        Raises:
            InvalidParametersError: If parameters invalid
            ImpossibleTargetError: If target cannot be achieved
        """
        pass
    
    @abstractmethod
    def estimate_social_security_benefits(
        self,
        current_age: Decimal,
        retirement_age: Decimal, 
        estimated_annual_income: Decimal
    ) -> 'SocialSecurityEstimate':
        """
        Estimate Social Security benefits at retirement.
        
        Args:
            current_age: Current age in years
            retirement_age: Planned retirement age
            estimated_annual_income: Estimated average annual income
            
        Returns:
            SocialSecurityEstimate with monthly benefit projection
            
        Raises:
            InvalidAgeError: If ages are outside valid range
        """
        pass
    
    @abstractmethod
    def compare_account_tax_advantages(
        self,
        parameters: 'RetirementParameters',
        account_contributions: List['AccountContribution']
    ) -> 'TaxComparison':
        """
        Compare tax advantages of different account types.
        
        Args:
            parameters: RetirementParameters for calculation basis
            account_contributions: List of different account contribution scenarios
            
        Returns:
            TaxComparison showing net worth under different tax strategies
        """
        pass
    
    @abstractmethod
    def optimize_contribution_strategy(
        self,
        parameters: 'RetirementParameters',
        available_accounts: List['AccountContribution'],
        total_monthly_budget: Decimal
    ) -> List['AccountContribution']:
        """
        Optimize contribution allocation across available accounts.
        
        Args:
            parameters: RetirementParameters for optimization basis
            available_accounts: Available account types with limits
            total_monthly_budget: Total monthly amount available for retirement
            
        Returns:
            Optimized list of AccountContribution allocations
        """
        pass

# Expected Input/Output Schemas

class RetirementParametersSchema:
    """Expected structure for retirement parameters input"""
    
    required_fields = {
        'current_age': Decimal,
        'retirement_age': Decimal,
        'current_savings': Decimal,
        'target_annual_income': Decimal,
        'expected_return_rate': Decimal,
        'inflation_rate': Decimal
    }
    
    optional_fields = {
        'employer_match_rate': Decimal,
        'current_tax_rate': Decimal,
        'retirement_tax_rate': Decimal
    }
    
    validation_rules = {
        'current_age': 'range(18, 100)',
        'retirement_age': 'greater_than(current_age) and range(current_age, 100)',
        'current_savings': 'non_negative',
        'target_annual_income': 'positive',
        'expected_return_rate': 'range(0, 50)',
        'inflation_rate': 'range(0, 20)'
    }

class RetirementResultSchema:
    """Expected structure for retirement calculation results"""
    
    required_fields = {
        'projected_savings': Decimal,
        'monthly_savings_needed': Decimal,
        'total_contributions': Decimal,
        'total_employer_match': Decimal,
        'inflation_adjusted_target': Decimal,
        'retirement_gap': Decimal,
        'social_security_benefit': Decimal,
        'calculation_timestamp': datetime
    }
    
    derived_fields = {
        'gap_percentage': 'retirement_gap / target_annual_income * 100',
        'years_of_coverage': 'projected_savings / target_annual_income',
        'replacement_ratio': 'projected_income / current_income'
    }

# CLI Contract Specification

class RetirementCLIContract:
    """
    Contract for retirement calculator CLI interface
    
    Defines expected command structure and output formats
    """
    
    command_structure = {
        'name': 'retirement',
        'description': 'Calculate retirement planning projections',
        'required_args': [
            '--current-age',
            '--retirement-age', 
            '--current-savings',
            '--target-income'
        ],
        'optional_args': [
            '--return-rate',
            '--inflation-rate',
            '--employer-match',
            '--format',  # json, text, csv
            '--help',
            '--version'
        ]
    }
    
    output_formats = {
        'text': 'Human-readable summary with key metrics',
        'json': 'Complete RetirementResult as JSON',
        'csv': 'Key metrics in CSV format for spreadsheet import'
    }
    
    exit_codes = {
        0: 'Success',
        1: 'Invalid arguments',
        2: 'Calculation error',
        3: 'File I/O error'
    }

# Error Contracts

class ExpectedErrors:
    """Expected error conditions and their handling"""
    
    validation_errors = [
        'InvalidAgeError',
        'InvalidContributionError', 
        'AccountLimitExceededError',
        'InconsistentParametersError'
    ]
    
    calculation_errors = [
        'InsufficientDataError',
        'CalculationOverflowError',
        'NegativeResultError',
        'ImpossibleTargetError'
    ]
    
    error_response_format = {
        'error_type': str,
        'error_message': str,
        'error_details': dict,
        'timestamp': datetime
    }

# Integration Points Contract

class IntegrationContract:
    """Contract for integration with existing calculator system"""
    
    gui_integration = {
        'tab_name': 'Retirement',
        'input_panel_class': 'RetirementInputPanel',
        'results_panel_class': 'RetirementResultsPanel',
        'export_format': 'consistent with existing calculators'
    }
    
    service_integration = {
        'extends': 'CompoundInterestCalculator patterns',
        'precision': 'Decimal with getcontext().prec = 50',
        'result_formatting': 'consistent with existing CalculationResult'
    }
    
    cli_integration = {
        'subcommand': 'retirement',
        'parent_parser': 'main calculator CLI',
        'help_format': 'consistent with calculate and loan-payment commands'
    }