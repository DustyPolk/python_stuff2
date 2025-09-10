"""
T017: RetirementParameters model with validation.

Main input parameters for retirement calculations.
"""
from dataclasses import dataclass, field
from decimal import Decimal
from typing import List, Optional
from datetime import datetime


class InvalidParametersError(ValueError):
    """Raised when retirement parameters are invalid."""
    pass


class CalculationOverflowError(Exception):
    """Raised when calculations would overflow precision limits."""
    pass


class ImpossibleTargetError(Exception):
    """Raised when target is mathematically impossible to achieve."""
    pass


@dataclass
class RetirementParameters:
    """Input parameters for retirement calculations."""
    
    current_age: Decimal
    retirement_age: Decimal
    current_savings: Decimal
    target_annual_income: Decimal
    expected_return_rate: Decimal
    inflation_rate: Decimal
    account_contributions: Optional[List['AccountContribution']] = field(default_factory=list)
    current_tax_rate: Optional[Decimal] = field(default=Decimal('25'))  # Default 25%
    retirement_tax_rate: Optional[Decimal] = field(default=Decimal('22'))  # Default 22%
    
    def __post_init__(self):
        """Validate parameters after initialization."""
        self.validate()
    
    @property
    def years_to_retirement(self) -> Decimal:
        """Calculate years remaining until retirement."""
        return self.retirement_age - self.current_age
    
    def validate(self) -> None:
        """
        Validate all parameters according to business rules.
        
        Raises:
            InvalidParametersError: If any parameter is invalid
        """
        # Age validation
        if self.current_age < 18 or self.current_age > 100:
            raise InvalidParametersError(f"Current age must be between 18 and 100, got {self.current_age}")
        
        if self.retirement_age < self.current_age:
            raise InvalidParametersError(f"Retirement age {self.retirement_age} must be greater than current age {self.current_age}")
        
        if self.retirement_age > 100:
            raise InvalidParametersError(f"Retirement age must be 100 or less, got {self.retirement_age}")
        
        # Financial validation  
        if self.current_savings < 0:
            raise InvalidParametersError(f"Current savings cannot be negative, got {self.current_savings}")
        
        if self.target_annual_income <= 0:
            raise InvalidParametersError(f"Target annual income must be positive, got {self.target_annual_income}")
        
        # Rate validation
        if self.expected_return_rate < 0 or self.expected_return_rate > 50:
            raise InvalidParametersError(f"Expected return rate must be between 0% and 50%, got {self.expected_return_rate}%")
        
        if self.inflation_rate < 0 or self.inflation_rate > 20:
            raise InvalidParametersError(f"Inflation rate must be between 0% and 20%, got {self.inflation_rate}%")
        
        # Tax rate validation
        if self.current_tax_rate is not None:
            if self.current_tax_rate < 0 or self.current_tax_rate > 50:
                raise InvalidParametersError(f"Current tax rate must be between 0% and 50%, got {self.current_tax_rate}%")
        
        if self.retirement_tax_rate is not None:
            if self.retirement_tax_rate < 0 or self.retirement_tax_rate > 50:
                raise InvalidParametersError(f"Retirement tax rate must be between 0% and 50%, got {self.retirement_tax_rate}%")
        
        # Time validation
        if self.years_to_retirement <= 0:
            raise InvalidParametersError(f"Must have positive years to retirement, got {self.years_to_retirement}")
        
        # Sanity checks for extreme values that could cause overflow
        if self.years_to_retirement > 80:
            raise InvalidParametersError(f"Years to retirement too large: {self.years_to_retirement}")
        
        if self.target_annual_income > Decimal('100000000'):  # $100M
            raise InvalidParametersError(f"Target income too large: {self.target_annual_income}")
        
        if self.current_savings > Decimal('1000000000'):  # $1B
            raise InvalidParametersError(f"Current savings too large: {self.current_savings}")
    
    def get_return_rate_as_decimal(self) -> Decimal:
        """Convert percentage return rate to decimal (7.0% -> 0.07)."""
        return self.expected_return_rate / Decimal('100')
    
    def get_inflation_rate_as_decimal(self) -> Decimal:
        """Convert percentage inflation rate to decimal (3.0% -> 0.03)."""
        return self.inflation_rate / Decimal('100')
    
    def get_current_tax_rate_as_decimal(self) -> Decimal:
        """Convert percentage tax rate to decimal (25% -> 0.25)."""
        if self.current_tax_rate is None:
            return Decimal('0.25')  # Default 25%
        return self.current_tax_rate / Decimal('100')
    
    def get_retirement_tax_rate_as_decimal(self) -> Decimal:
        """Convert percentage retirement tax rate to decimal (22% -> 0.22)."""
        if self.retirement_tax_rate is None:
            return Decimal('0.22')  # Default 22%
        return self.retirement_tax_rate / Decimal('100')
    
    def add_account_contribution(self, contribution: 'AccountContribution') -> None:
        """Add an account contribution to the parameters."""
        if self.account_contributions is None:
            self.account_contributions = []
        self.account_contributions.append(contribution)
    
    def get_total_monthly_contributions(self) -> Decimal:
        """Calculate total monthly contributions across all accounts."""
        if not self.account_contributions:
            return Decimal('0')
        
        return sum(contrib.monthly_contribution for contrib in self.account_contributions)
    
    def has_employer_match(self) -> bool:
        """Check if any account contributions have employer matching."""
        if not self.account_contributions:
            return False
        
        return any(contrib.employer_match_rate > 0 for contrib in self.account_contributions)
    
    def get_inflation_adjusted_target(self) -> Decimal:
        """Calculate target income adjusted for inflation over time."""
        inflation_factor = (Decimal('1') + self.get_inflation_rate_as_decimal()) ** self.years_to_retirement
        return self.target_annual_income * inflation_factor
    
    def to_dict(self) -> dict:
        """Convert parameters to dictionary for serialization."""
        return {
            'current_age': str(self.current_age),
            'retirement_age': str(self.retirement_age),
            'current_savings': str(self.current_savings),
            'target_annual_income': str(self.target_annual_income),
            'expected_return_rate': str(self.expected_return_rate),
            'inflation_rate': str(self.inflation_rate),
            'years_to_retirement': str(self.years_to_retirement),
            'current_tax_rate': str(self.current_tax_rate) if self.current_tax_rate else None,
            'retirement_tax_rate': str(self.retirement_tax_rate) if self.retirement_tax_rate else None,
            'has_employer_match': self.has_employer_match(),
            'total_monthly_contributions': str(self.get_total_monthly_contributions())
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'RetirementParameters':
        """Create RetirementParameters from dictionary."""
        return cls(
            current_age=Decimal(data['current_age']),
            retirement_age=Decimal(data['retirement_age']),
            current_savings=Decimal(data['current_savings']),
            target_annual_income=Decimal(data['target_annual_income']),
            expected_return_rate=Decimal(data['expected_return_rate']),
            inflation_rate=Decimal(data['inflation_rate']),
            current_tax_rate=Decimal(data['current_tax_rate']) if data.get('current_tax_rate') else None,
            retirement_tax_rate=Decimal(data['retirement_tax_rate']) if data.get('retirement_tax_rate') else None
        )