"""
T016: TaxTreatment enum for tax handling of contributions and withdrawals.

Defines how different account types are treated for tax purposes.
"""
from enum import Enum


class TaxTreatment(Enum):
    """Tax treatment for contributions and withdrawals."""
    
    PRE_TAX = "pre_tax"      # Contributions reduce current taxable income, withdrawals taxed
    POST_TAX = "post_tax"    # Contributions made with after-tax dollars, withdrawals tax-free  
    TAXABLE = "taxable"      # No tax advantages, all growth taxed
    
    def to_display_string(self) -> str:
        """Get human-readable description of tax treatment."""
        display_names = {
            TaxTreatment.PRE_TAX: "Pre-tax (Traditional)",
            TaxTreatment.POST_TAX: "Post-tax (Roth)",
            TaxTreatment.TAXABLE: "Taxable (Regular)"
        }
        return display_names[self]
    
    @classmethod
    def from_account_type(cls, account_type: 'AccountType') -> 'TaxTreatment':
        """Get appropriate tax treatment for an account type."""
        from .account_type import AccountType
        
        treatment_map = {
            AccountType.TRADITIONAL_401K: cls.PRE_TAX,
            AccountType.ROTH_401K: cls.POST_TAX,
            AccountType.TRADITIONAL_IRA: cls.PRE_TAX,
            AccountType.ROTH_IRA: cls.POST_TAX,
            AccountType.REGULAR_SAVINGS: cls.TAXABLE
        }
        
        return treatment_map[account_type]
    
    def reduces_current_taxes(self) -> bool:
        """Check if this treatment reduces current year taxes."""
        return self == TaxTreatment.PRE_TAX
    
    def withdrawals_taxed(self) -> bool:
        """Check if withdrawals from this treatment are taxed."""
        return self in [TaxTreatment.PRE_TAX, TaxTreatment.TAXABLE]
    
    def growth_taxed(self) -> bool:
        """Check if growth in this treatment is taxed annually."""
        return self == TaxTreatment.TAXABLE
    
    @classmethod
    def from_string(cls, value: str) -> 'TaxTreatment':
        """Create TaxTreatment from string value."""
        value_map = {
            "pre_tax": cls.PRE_TAX,
            "post_tax": cls.POST_TAX,
            "taxable": cls.TAXABLE,
            "traditional": cls.PRE_TAX,
            "roth": cls.POST_TAX,
            "regular": cls.TAXABLE
        }
        
        normalized = value.lower().strip()
        if normalized in value_map:
            return value_map[normalized]
        
        raise ValueError(f"Unknown tax treatment: {value}")