"""
T022-T025: RetirementCalculatorService with all calculation methods.

Core retirement calculation service implementing the business logic.
"""
from decimal import Decimal, getcontext
from datetime import datetime
from typing import List, Optional, Dict, Tuple

# Import models
from models.retirement.parameters import RetirementParameters, InvalidParametersError, CalculationOverflowError, ImpossibleTargetError
from models.retirement.result import RetirementResult
from models.retirement.account_contribution import AccountContribution
from models.retirement.social_security import SocialSecurityEstimate
from models.retirement.tax_comparison import TaxComparison
from models.retirement.account_type import AccountType
from models.retirement.tax_treatment import TaxTreatment

# Set high precision for financial calculations (consistent with existing calculator)
getcontext().prec = 50


class RetirementCalculatorService:
    """Service for calculating retirement planning with high precision."""
    
    def __init__(self):
        """Initialize calculator with proper decimal precision."""
        # Ensure high precision for accurate financial calculations
        getcontext().prec = 50
    
    def calculate_retirement_projection(self, parameters: RetirementParameters) -> RetirementResult:
        """
        Calculate comprehensive retirement projection.
        
        Args:
            parameters: RetirementParameters with all required fields
            
        Returns:
            RetirementResult with projected savings, gaps, and recommendations
            
        Raises:
            InvalidParametersError: If parameters fail validation
            CalculationError: If calculation cannot be completed
        """
        try:
            # Validate parameters
            parameters.validate()
            
            # Calculate inflation-adjusted target
            inflation_adjusted_target = parameters.get_inflation_adjusted_target()
            
            # Project current savings growth
            current_savings_growth = self._project_current_savings(parameters)
            
            # Calculate required additional savings
            required_additional_savings = inflation_adjusted_target - current_savings_growth
            
            # Calculate monthly savings needed
            monthly_savings_needed = self.calculate_required_monthly_savings(
                parameters, 
                required_additional_savings
            )
            
            # Calculate total contributions over time
            total_contributions = monthly_savings_needed * 12 * parameters.years_to_retirement
            
            # Calculate employer match
            total_employer_match = self._calculate_total_employer_match(parameters)
            
            # Calculate final projected savings
            projected_savings = current_savings_growth + total_contributions + total_employer_match
            
            # Estimate Social Security benefits
            social_security = self.estimate_social_security_benefits(
                parameters.current_age,
                parameters.retirement_age,
                parameters.target_annual_income  # Use as income estimate
            )
            
            # Create result
            result = RetirementResult.create_from_calculation(
                projected_savings=projected_savings,
                monthly_savings_needed=monthly_savings_needed,
                total_contributions=total_contributions,
                total_employer_match=total_employer_match,
                inflation_adjusted_target=inflation_adjusted_target,
                social_security_benefit=social_security.get_adjusted_monthly_benefit(parameters.retirement_age),
                current_savings=parameters.current_savings,
                target_annual_income=parameters.target_annual_income,
                years_to_retirement=parameters.years_to_retirement,
                timestamp=datetime.now()
            )
            
            return result
            
        except Exception as e:
            if isinstance(e, (InvalidParametersError, CalculationOverflowError, ImpossibleTargetError)):
                raise
            else:
                raise CalculationOverflowError(f"Calculation failed: {str(e)}")
    
    def calculate_required_monthly_savings(
        self, 
        parameters: RetirementParameters,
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
        if target_amount <= 0:
            return Decimal('0')  # No additional savings needed
        
        years = parameters.years_to_retirement
        annual_rate = parameters.get_return_rate_as_decimal()
        monthly_rate = annual_rate / 12
        total_months = years * 12
        
        try:
            if monthly_rate == 0:
                # No growth case
                monthly_savings = target_amount / total_months
            else:
                # Future value of annuity formula: FV = PMT * [((1 + r)^n - 1) / r]
                # Rearranged: PMT = FV * [r / ((1 + r)^n - 1)]
                growth_factor = (Decimal('1') + monthly_rate) ** total_months
                monthly_savings = target_amount * (monthly_rate / (growth_factor - Decimal('1')))
            
            # Check for impossible scenarios
            if monthly_savings > target_amount:  # Sanity check
                raise ImpossibleTargetError(f"Required monthly savings ${monthly_savings} exceeds target amount ${target_amount}")
            
            # Check for extremely high savings requirements
            max_reasonable_savings = parameters.target_annual_income * Decimal('10') / 12  # 10x annual income per month is unreasonable
            if monthly_savings > max_reasonable_savings:
                raise ImpossibleTargetError(f"Required monthly savings ${monthly_savings} is unreasonably high (>{max_reasonable_savings})")
            
            return monthly_savings.quantize(Decimal('0.01'))
            
        except (OverflowError, ValueError) as e:
            raise CalculationOverflowError(f"Monthly savings calculation overflow: {str(e)}")
    
    def estimate_social_security_benefits(
        self,
        current_age: Decimal,
        retirement_age: Decimal, 
        estimated_annual_income: Decimal
    ) -> SocialSecurityEstimate:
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
        if current_age < 18 or current_age > 100:
            raise InvalidParametersError(f"Current age must be 18-100: {current_age}")
        
        if retirement_age < 62 or retirement_age > 70:
            raise InvalidParametersError(f"Retirement age for Social Security must be 62-70: {retirement_age}")
        
        return SocialSecurityEstimate.create_estimate(
            estimated_annual_income,
            current_age,
            retirement_age
        )
    
    def compare_account_tax_advantages(
        self,
        parameters: RetirementParameters,
        account_contributions: List[AccountContribution]
    ) -> TaxComparison:
        """
        Compare tax advantages of different account types.
        
        Args:
            parameters: RetirementParameters for calculation basis
            account_contributions: List of different account contribution scenarios
            
        Returns:
            TaxComparison showing net worth under different tax strategies
        """
        if not account_contributions:
            # Create default comparison between Traditional and Roth
            annual_contribution = Decimal('6000')  # Default IRA contribution
        else:
            # Use first contribution amount for comparison
            annual_contribution = account_contributions[0].get_annual_contribution()
        
        return TaxComparison.create_comparison(
            contribution_amount=annual_contribution,
            years_to_retirement=parameters.years_to_retirement,
            current_tax_rate=parameters.current_tax_rate or Decimal('25'),
            retirement_tax_rate=parameters.retirement_tax_rate or Decimal('22'),
            annual_return_rate=parameters.expected_return_rate
        )
    
    def optimize_contribution_strategy(
        self,
        parameters: RetirementParameters,
        available_accounts: List[AccountContribution],
        total_monthly_budget: Decimal
    ) -> List[AccountContribution]:
        """
        Optimize contribution allocation across available accounts.
        
        Args:
            parameters: RetirementParameters for optimization basis
            available_accounts: Available account types with limits
            total_monthly_budget: Total monthly amount available for retirement
            
        Returns:
            Optimized list of AccountContribution allocations
        """
        if not available_accounts:
            return []
        
        optimized_contributions = []
        remaining_budget = total_monthly_budget
        
        # Sort accounts by priority: employer match first, then tax advantages
        prioritized_accounts = self._prioritize_accounts(available_accounts, parameters)
        
        for account in prioritized_accounts:
            if remaining_budget <= 0:
                break
            
            # Calculate optimal contribution for this account
            if account.account_type.supports_employer_match() and account.employer_match_rate > 0:
                # Contribute enough to get full employer match first
                max_match_contribution = account.employer_match_limit / account.employer_match_rate * 100 / 12
                contribution = min(remaining_budget, max_match_contribution, account.contribution_limit / 12)
            else:
                # Fill up to account limit or remaining budget
                contribution = min(remaining_budget, account.contribution_limit / 12)
            
            if contribution > 0:
                optimized_account = AccountContribution(
                    account_type=account.account_type,
                    monthly_contribution=contribution,
                    employer_match_rate=account.employer_match_rate,
                    employer_match_limit=account.employer_match_limit,
                    contribution_limit=account.contribution_limit,
                    tax_treatment=account.tax_treatment
                )
                optimized_contributions.append(optimized_account)
                remaining_budget -= contribution
        
        return optimized_contributions
    
    def calculate_monthly_employer_match(self, account_contribution: AccountContribution) -> Decimal:
        """
        Calculate monthly employer match for an account contribution.
        
        Args:
            account_contribution: Account contribution details
            
        Returns:
            Monthly employer match amount
        """
        return account_contribution.calculate_monthly_employer_match()
    
    # Private helper methods
    
    def _project_current_savings(self, parameters: RetirementParameters) -> Decimal:
        """Project growth of current savings to retirement."""
        if parameters.current_savings == 0:
            return Decimal('0')
        
        annual_rate = parameters.get_return_rate_as_decimal()
        years = parameters.years_to_retirement
        
        growth_factor = (Decimal('1') + annual_rate) ** years
        return parameters.current_savings * growth_factor
    
    def _calculate_total_employer_match(self, parameters: RetirementParameters) -> Decimal:
        """Calculate total employer match over time."""
        if not parameters.account_contributions:
            return Decimal('0')
        
        total_monthly_match = Decimal('0')
        for contribution in parameters.account_contributions:
            total_monthly_match += contribution.calculate_monthly_employer_match()
        
        # Project employer match growth over time
        if total_monthly_match == 0:
            return Decimal('0')
        
        annual_rate = parameters.get_return_rate_as_decimal()
        monthly_rate = annual_rate / 12
        total_months = parameters.years_to_retirement * 12
        
        if monthly_rate == 0:
            return total_monthly_match * total_months
        else:
            # Future value of annuity for employer match
            growth_factor = (Decimal('1') + monthly_rate) ** total_months
            return total_monthly_match * (growth_factor - Decimal('1')) / monthly_rate
    
    def _prioritize_accounts(
        self, 
        accounts: List[AccountContribution], 
        parameters: RetirementParameters
    ) -> List[AccountContribution]:
        """
        Prioritize accounts for optimal contribution strategy.
        
        Priority order:
        1. Accounts with employer match
        2. Tax-advantaged accounts (401k, IRA)
        3. Regular savings
        """
        def account_priority(account: AccountContribution) -> int:
            if account.account_type.supports_employer_match() and account.employer_match_rate > 0:
                return 1  # Highest priority - free money
            elif account.account_type.is_tax_advantaged():
                return 2  # Second priority - tax advantages
            else:
                return 3  # Lowest priority - regular savings
        
        return sorted(accounts, key=account_priority)
    
    def _validate_calculation_inputs(self, parameters: RetirementParameters) -> None:
        """Validate inputs won't cause calculation overflow."""
        # Check for potential overflow conditions
        if parameters.years_to_retirement > 80:
            raise CalculationOverflowError("Years to retirement too large for calculation")
        
        if parameters.expected_return_rate > 50:
            raise CalculationOverflowError("Return rate too high for reliable calculation")
        
        max_calculation_value = Decimal('10') ** 15  # 1 quadrillion limit
        if parameters.current_savings > max_calculation_value:
            raise CalculationOverflowError("Current savings too large for calculation")
        
        if parameters.target_annual_income > max_calculation_value:
            raise CalculationOverflowError("Target income too large for calculation")