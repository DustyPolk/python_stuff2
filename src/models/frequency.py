"""
T014: Create CompoundFrequency enum
Defines the compound frequency options for interest calculations.
"""
from enum import Enum


class CompoundFrequency(Enum):
    """Enumeration of compound frequency options with their numeric values."""
    
    ANNUALLY = 1
    SEMI_ANNUALLY = 2
    QUARTERLY = 4
    MONTHLY = 12
    DAILY = 365
    
    @classmethod
    def from_string(cls, frequency_str: str) -> 'CompoundFrequency':
        """Convert string representation to CompoundFrequency enum."""
        frequency_map = {
            'annually': cls.ANNUALLY,
            'semi-annually': cls.SEMI_ANNUALLY,
            'quarterly': cls.QUARTERLY,
            'monthly': cls.MONTHLY,
            'daily': cls.DAILY
        }
        
        frequency_lower = frequency_str.lower().strip()
        if frequency_lower not in frequency_map:
            valid_options = ', '.join(frequency_map.keys())
            raise ValueError(f"Invalid compounding frequency. Use: {valid_options}")
        
        return frequency_map[frequency_lower]
    
    def to_display_string(self) -> str:
        """Convert enum to human-readable display string."""
        display_map = {
            self.ANNUALLY: "Annually",
            self.SEMI_ANNUALLY: "Semi-Annually", 
            self.QUARTERLY: "Quarterly",
            self.MONTHLY: "Monthly",
            self.DAILY: "Daily"
        }
        return display_map[self]
    
    def to_cli_string(self) -> str:
        """Convert enum to CLI argument string."""
        cli_map = {
            self.ANNUALLY: "annually",
            self.SEMI_ANNUALLY: "semi-annually",
            self.QUARTERLY: "quarterly", 
            self.MONTHLY: "monthly",
            self.DAILY: "daily"
        }
        return cli_map[self]