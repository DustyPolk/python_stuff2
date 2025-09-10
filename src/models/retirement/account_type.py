"""
T015: AccountType enum for retirement account types.

Defines the different types of retirement accounts with their characteristics.
"""
from enum import Enum
from decimal import Decimal
from typing import Dict, Tuple


class AccountType(Enum):
    """Different retirement account types with their contribution limits."""
    
    TRADITIONAL_401K = "traditional_401k"
    ROTH_401K = "roth_401k"
    TRADITIONAL_IRA = "traditional_ira"
    ROTH_IRA = "roth_ira"
    REGULAR_SAVINGS = "regular_savings"
    
    def get_contribution_limits(self, age: Decimal) -> Tuple[Decimal, Decimal]:
        """
        Get contribution limits for this account type.
        
        Args:
            age: Current age for catch-up contribution eligibility
            
        Returns:
            Tuple of (regular_limit, catch_up_limit) if age >= 50
        """
        # 2024 contribution limits
        limits = {
            AccountType.TRADITIONAL_401K: (Decimal('23000'), Decimal('30500')),
            AccountType.ROTH_401K: (Decimal('23000'), Decimal('30500')),
            AccountType.TRADITIONAL_IRA: (Decimal('7000'), Decimal('8000')),
            AccountType.ROTH_IRA: (Decimal('7000'), Decimal('8000')),
            AccountType.REGULAR_SAVINGS: (Decimal('999999999'), Decimal('999999999'))  # No limit
        }
        
        regular_limit, catch_up_limit = limits[self]
        
        if age >= 50:
            return regular_limit, catch_up_limit
        else:
            return regular_limit, regular_limit
    
    def get_annual_limit(self, age: Decimal) -> Decimal:
        """Get the effective annual contribution limit for given age."""
        regular_limit, catch_up_limit = self.get_contribution_limits(age)
        return catch_up_limit if age >= 50 else regular_limit
    
    def supports_employer_match(self) -> bool:
        """Check if this account type supports employer matching."""
        return self in [AccountType.TRADITIONAL_401K, AccountType.ROTH_401K]
    
    def to_display_string(self) -> str:
        """Get human-readable name for this account type."""
        display_names = {
            AccountType.TRADITIONAL_401K: "Traditional 401(k)",
            AccountType.ROTH_401K: "Roth 401(k)",
            AccountType.TRADITIONAL_IRA: "Traditional IRA",
            AccountType.ROTH_IRA: "Roth IRA",
            AccountType.REGULAR_SAVINGS: "Regular Savings"
        }
        return display_names[self]
    
    @classmethod
    def from_string(cls, value: str) -> 'AccountType':
        """Create AccountType from string value."""
        value_map = {
            "traditional_401k": cls.TRADITIONAL_401K,
            "roth_401k": cls.ROTH_401K,
            "traditional_ira": cls.TRADITIONAL_IRA,
            "roth_ira": cls.ROTH_IRA,
            "regular_savings": cls.REGULAR_SAVINGS,
            "401k": cls.TRADITIONAL_401K,  # Default 401k to traditional
            "ira": cls.TRADITIONAL_IRA     # Default IRA to traditional
        }
        
        normalized = value.lower().strip()
        if normalized in value_map:
            return value_map[normalized]
        
        raise ValueError(f"Unknown account type: {value}")
    
    def is_tax_advantaged(self) -> bool:
        """Check if this account type has tax advantages."""
        return self != AccountType.REGULAR_SAVINGS
    
    def is_retirement_account(self) -> bool:
        """Check if this is a qualified retirement account."""
        return self != AccountType.REGULAR_SAVINGS