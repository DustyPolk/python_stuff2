"""
T015: Create InvestmentParameters model
Defines the input parameters for compound interest calculations.
"""
from dataclasses import dataclass
from decimal import Decimal
from .frequency import CompoundFrequency


@dataclass
class InvestmentParameters:
    """Parameters for compound interest calculation."""
    
    principal: Decimal
    annual_rate: Decimal  # Stored as percentage (e.g., 5.0 for 5%)
    compound_frequency: CompoundFrequency
    time_period: Decimal  # In years, supports decimals
    
    def __post_init__(self):
        """Normalize parameter values after initialization."""
        # Ensure all numeric values are Decimal instances
        if not isinstance(self.principal, Decimal):
            self.principal = Decimal(str(self.principal))
        if not isinstance(self.annual_rate, Decimal):
            self.annual_rate = Decimal(str(self.annual_rate))
        if not isinstance(self.time_period, Decimal):
            self.time_period = Decimal(str(self.time_period))
    
    def get_rate_as_decimal(self) -> Decimal:
        """Get annual rate as decimal (e.g., 5.0% becomes 0.05)."""
        return self.annual_rate / Decimal('100')
    
    def get_compounding_periods_per_year(self) -> int:
        """Get number of compounding periods per year."""
        return self.compound_frequency.value
    
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            'principal': float(self.principal),
            'rate': float(self.annual_rate),
            'frequency': self.compound_frequency.to_cli_string(),
            'years': float(self.time_period)
        }