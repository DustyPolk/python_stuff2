"""
T018: AccountContribution model for contribution details.

Represents contribution details for different account types.
"""
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional
from .account_type import AccountType
from .tax_treatment import TaxTreatment


class InvalidContributionError(ValueError):
    """Raised when account contribution parameters are invalid."""
    pass


class AccountLimitExceededError(ValueError):
    """Raised when contributions exceed account limits."""
    pass


@dataclass
class AccountContribution:
    """Contribution details for a specific account type."""
    
    account_type: AccountType
    monthly_contribution: Decimal
    employer_match_rate: Optional[Decimal] = Decimal('0')  # Percentage (0-100)
    employer_match_limit: Optional[Decimal] = Decimal('0')  # Annual dollar limit
    contribution_limit: Optional[Decimal] = None  # Annual limit (auto-set if None)
    tax_treatment: Optional[TaxTreatment] = None  # Auto-set from account type if None
    
    def __post_init__(self):
        """Set defaults and validate after initialization."""
        # Set tax treatment from account type if not specified
        if self.tax_treatment is None:
            self.tax_treatment = TaxTreatment.from_account_type(self.account_type)
        
        # Set contribution limit from account type if not specified
        # Note: This will be set properly when we have user age
        if self.contribution_limit is None:
            # Use age 40 as default for limit calculation
            default_age = Decimal('40')
            self.contribution_limit = self.account_type.get_annual_limit(default_age)
        
        self.validate()
    
    def validate(self) -> None:
        """
        Validate contribution parameters.
        
        Raises:
            InvalidContributionError: If parameters are invalid
            AccountLimitExceededError: If contributions exceed limits
        """
        # Basic validation
        if self.monthly_contribution < 0:
            raise InvalidContributionError(f"Monthly contribution cannot be negative: {self.monthly_contribution}")
        
        if self.employer_match_rate < 0 or self.employer_match_rate > 100:
            raise InvalidContributionError(f"Employer match rate must be 0-100%: {self.employer_match_rate}")
        
        if self.employer_match_limit < 0:
            raise InvalidContributionError(f"Employer match limit cannot be negative: {self.employer_match_limit}")
        
        if self.contribution_limit <= 0:
            raise InvalidContributionError(f"Contribution limit must be positive: {self.contribution_limit}")
        
        # Employer match validation
        if not self.account_type.supports_employer_match() and self.employer_match_rate > 0:
            raise InvalidContributionError(f"Account type {self.account_type.to_display_string()} does not support employer matching")
        
        # Annual contribution limit check
        annual_contribution = self.monthly_contribution * 12
        if annual_contribution > self.contribution_limit:
            raise AccountLimitExceededError(
                f"Annual contribution ${annual_contribution} exceeds limit ${self.contribution_limit} for {self.account_type.to_display_string()}"
            )
    
    def get_annual_contribution(self) -> Decimal:
        """Get annual contribution amount."""
        return self.monthly_contribution * 12
    
    def calculate_monthly_employer_match(self) -> Decimal:
        """
        Calculate monthly employer match amount.
        
        Returns:
            Monthly employer match amount
        """
        if self.employer_match_rate == 0 or not self.account_type.supports_employer_match():
            return Decimal('0')
        
        # Calculate match based on contribution
        match_rate_decimal = self.employer_match_rate / Decimal('100')
        monthly_match = self.monthly_contribution * match_rate_decimal
        
        # Apply annual limit
        max_monthly_match = self.employer_match_limit / 12
        return min(monthly_match, max_monthly_match)
    
    def calculate_annual_employer_match(self) -> Decimal:
        """Calculate annual employer match amount."""
        return self.calculate_monthly_employer_match() * 12
    
    def get_total_monthly_contribution(self) -> Decimal:
        """Get total monthly contribution including employer match."""
        return self.monthly_contribution + self.calculate_monthly_employer_match()
    
    def update_contribution_limit_for_age(self, age: Decimal) -> None:
        """Update contribution limit based on actual age (for catch-up contributions)."""
        self.contribution_limit = self.account_type.get_annual_limit(age)
        self.validate()  # Re-validate with new limit
    
    def is_maxed_out(self) -> bool:
        """Check if contribution is at the maximum limit."""
        return self.get_annual_contribution() >= self.contribution_limit
    
    def get_remaining_contribution_space(self) -> Decimal:
        """Get remaining annual contribution space."""
        return max(Decimal('0'), self.contribution_limit - self.get_annual_contribution())
    
    def calculate_tax_savings(self, tax_rate: Decimal) -> Decimal:
        """
        Calculate annual tax savings from contributions.
        
        Args:
            tax_rate: Current marginal tax rate as decimal (e.g., 0.25 for 25%)
            
        Returns:
            Annual tax savings amount
        """
        if self.tax_treatment == TaxTreatment.PRE_TAX:
            return self.get_annual_contribution() * tax_rate
        else:
            return Decimal('0')  # No current tax savings for Roth or regular accounts
    
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            'account_type': self.account_type.value,
            'monthly_contribution': str(self.monthly_contribution),
            'employer_match_rate': str(self.employer_match_rate),
            'employer_match_limit': str(self.employer_match_limit),
            'contribution_limit': str(self.contribution_limit),
            'tax_treatment': self.tax_treatment.value,
            'annual_contribution': str(self.get_annual_contribution()),
            'monthly_employer_match': str(self.calculate_monthly_employer_match()),
            'annual_employer_match': str(self.calculate_annual_employer_match()),
            'total_monthly_contribution': str(self.get_total_monthly_contribution())
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'AccountContribution':
        """Create AccountContribution from dictionary."""
        return cls(
            account_type=AccountType.from_string(data['account_type']),
            monthly_contribution=Decimal(data['monthly_contribution']),
            employer_match_rate=Decimal(data['employer_match_rate']) if data.get('employer_match_rate') else Decimal('0'),
            employer_match_limit=Decimal(data['employer_match_limit']) if data.get('employer_match_limit') else Decimal('0'),
            contribution_limit=Decimal(data['contribution_limit']) if data.get('contribution_limit') else None,
            tax_treatment=TaxTreatment.from_string(data['tax_treatment']) if data.get('tax_treatment') else None
        )
    
    def __str__(self) -> str:
        """Human-readable string representation."""
        return f"{self.account_type.to_display_string()}: ${self.monthly_contribution}/month"