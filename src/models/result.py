"""
T016: Create CalculationResult model
Defines the output from compound interest calculations.
"""
from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class CalculationResult:
    """Result of compound interest calculation."""
    
    final_amount: Decimal
    total_interest: Decimal
    effective_rate: Decimal  # Effective annual rate as percentage
    calculation_timestamp: datetime
    
    def __post_init__(self):
        """Validate result values after initialization."""
        # Ensure all numeric values are Decimal instances
        if not isinstance(self.final_amount, Decimal):
            self.final_amount = Decimal(str(self.final_amount))
        if not isinstance(self.total_interest, Decimal):
            self.total_interest = Decimal(str(self.total_interest))
        if not isinstance(self.effective_rate, Decimal):
            self.effective_rate = Decimal(str(self.effective_rate))
        
        # Validate relationships
        if self.final_amount < 0:
            raise ValueError("Final amount cannot be negative")
        if self.total_interest < 0:
            raise ValueError("Total interest cannot be negative")
        if self.effective_rate < 0:
            raise ValueError("Effective rate cannot be negative")
    
    def get_final_amount_formatted(self, include_currency: bool = True) -> str:
        """Get final amount formatted as currency string."""
        amount_str = f"{self.final_amount:,.2f}"
        return f"${amount_str}" if include_currency else amount_str
    
    def get_total_interest_formatted(self, include_currency: bool = True) -> str:
        """Get total interest formatted as currency string."""
        interest_str = f"{self.total_interest:,.2f}"
        return f"${interest_str}" if include_currency else interest_str
    
    def get_effective_rate_formatted(self, decimal_places: int = 2) -> str:
        """Get effective rate formatted as percentage string."""
        rate_rounded = self.effective_rate.quantize(Decimal('0.01'))
        return f"{rate_rounded:.{decimal_places}f}%"
    
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            'final_amount': float(self.final_amount),
            'interest_earned': float(self.total_interest),
            'effective_rate': float(self.effective_rate),
            'calculation_date': self.calculation_timestamp.isoformat()
        }
    
    @classmethod
    def create_from_calculation(
        cls,
        principal: Decimal,
        final_amount: Decimal,
        effective_rate: Decimal,
        timestamp: Optional[datetime] = None
    ) -> 'CalculationResult':
        """Create result from calculation components."""
        if timestamp is None:
            timestamp = datetime.now()
        
        total_interest = final_amount - principal
        
        return cls(
            final_amount=final_amount,
            total_interest=total_interest,
            effective_rate=effective_rate,
            calculation_timestamp=timestamp
        )


@dataclass
class LoanPaymentResult:
    """Result of loan payment calculation."""
    
    loan_amount: Decimal
    monthly_payment: Decimal
    total_amount_paid: Decimal
    total_interest_paid: Decimal
    effective_rate: Decimal  # APR as percentage
    number_of_payments: int
    calculation_timestamp: datetime
    
    def __post_init__(self):
        """Validate result values after initialization."""
        # Ensure all numeric values are Decimal instances
        if not isinstance(self.loan_amount, Decimal):
            self.loan_amount = Decimal(str(self.loan_amount))
        if not isinstance(self.monthly_payment, Decimal):
            self.monthly_payment = Decimal(str(self.monthly_payment))
        if not isinstance(self.total_amount_paid, Decimal):
            self.total_amount_paid = Decimal(str(self.total_amount_paid))
        if not isinstance(self.total_interest_paid, Decimal):
            self.total_interest_paid = Decimal(str(self.total_interest_paid))
        if not isinstance(self.effective_rate, Decimal):
            self.effective_rate = Decimal(str(self.effective_rate))
        
        # Validate relationships
        if self.loan_amount < 0:
            raise ValueError("Loan amount cannot be negative")
        if self.monthly_payment < 0:
            raise ValueError("Monthly payment cannot be negative")
        if self.total_interest_paid < 0:
            raise ValueError("Total interest paid cannot be negative")
    
    def get_loan_amount_formatted(self, include_currency: bool = True) -> str:
        """Get loan amount formatted as currency string."""
        amount_str = f"{self.loan_amount:,.2f}"
        return f"${amount_str}" if include_currency else amount_str
    
    def get_monthly_payment_formatted(self, include_currency: bool = True) -> str:
        """Get monthly payment formatted as currency string."""
        payment_str = f"{self.monthly_payment:,.2f}"
        return f"${payment_str}" if include_currency else payment_str
    
    def get_total_amount_paid_formatted(self, include_currency: bool = True) -> str:
        """Get total amount paid formatted as currency string."""
        total_str = f"{self.total_amount_paid:,.2f}"
        return f"${total_str}" if include_currency else total_str
    
    def get_total_interest_paid_formatted(self, include_currency: bool = True) -> str:
        """Get total interest paid formatted as currency string."""
        interest_str = f"{self.total_interest_paid:,.2f}"
        return f"${interest_str}" if include_currency else interest_str
    
    def get_effective_rate_formatted(self, decimal_places: int = 2) -> str:
        """Get effective rate formatted as percentage string."""
        rate_rounded = self.effective_rate.quantize(Decimal('0.01'))
        return f"{rate_rounded:.{decimal_places}f}%"
    
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            'loan_amount': float(self.loan_amount),
            'monthly_payment': float(self.monthly_payment),
            'total_amount_paid': float(self.total_amount_paid),
            'total_interest_paid': float(self.total_interest_paid),
            'effective_rate': float(self.effective_rate),
            'number_of_payments': self.number_of_payments,
            'calculation_date': self.calculation_timestamp.isoformat()
        }