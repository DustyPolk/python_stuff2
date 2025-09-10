"""
T019: SocialSecurityEstimate model for Social Security benefits.

Estimated Social Security benefits calculation results.
"""
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional


@dataclass
class SocialSecurityEstimate:
    """Estimated Social Security benefits."""
    
    monthly_benefit: Decimal
    full_retirement_age: Decimal
    early_retirement_penalty: Decimal  # Percentage reduction for early retirement
    delayed_retirement_credit: Decimal  # Percentage increase for delayed retirement
    estimated_monthly_earnings: Decimal  # Used for calculation
    retirement_age: Optional[Decimal] = None  # Actual planned retirement age
    
    def __post_init__(self):
        """Validate and round values after initialization."""
        self.validate()
        
        # Round monetary values to cents
        self.monthly_benefit = self.monthly_benefit.quantize(Decimal('0.01'))
        self.estimated_monthly_earnings = self.estimated_monthly_earnings.quantize(Decimal('0.01'))
        
        # Round percentages to 0.1%
        self.early_retirement_penalty = self.early_retirement_penalty.quantize(Decimal('0.1'))
        self.delayed_retirement_credit = self.delayed_retirement_credit.quantize(Decimal('0.1'))
    
    def validate(self) -> None:
        """Validate Social Security parameters."""
        if self.monthly_benefit < 0:
            raise ValueError(f"Monthly benefit cannot be negative: {self.monthly_benefit}")
        
        if self.full_retirement_age < 62 or self.full_retirement_age > 70:
            raise ValueError(f"Full retirement age must be between 62 and 70: {self.full_retirement_age}")
        
        if self.early_retirement_penalty < 0 or self.early_retirement_penalty > 50:
            raise ValueError(f"Early retirement penalty must be 0-50%: {self.early_retirement_penalty}")
        
        if self.delayed_retirement_credit < 0 or self.delayed_retirement_credit > 50:
            raise ValueError(f"Delayed retirement credit must be 0-50%: {self.delayed_retirement_credit}")
        
        if self.estimated_monthly_earnings < 0:
            raise ValueError(f"Estimated monthly earnings cannot be negative: {self.estimated_monthly_earnings}")
    
    def get_adjusted_monthly_benefit(self, retirement_age: Decimal = None) -> Decimal:
        """
        Calculate adjusted monthly benefit based on actual retirement age.
        
        Args:
            retirement_age: Age when benefits will be claimed (uses self.retirement_age if None)
            
        Returns:
            Adjusted monthly benefit amount
        """
        if retirement_age is None:
            retirement_age = self.retirement_age or self.full_retirement_age
        
        base_benefit = self.monthly_benefit
        
        if retirement_age < self.full_retirement_age:
            # Early retirement - apply penalty
            penalty_factor = Decimal('1') - (self.early_retirement_penalty / Decimal('100'))
            return (base_benefit * penalty_factor).quantize(Decimal('0.01'))
        
        elif retirement_age > self.full_retirement_age:
            # Delayed retirement - apply credit
            # Typically 8% per year delayed up to age 70
            years_delayed = min(retirement_age - self.full_retirement_age, Decimal('3'))  # Max 3 years (age 70)
            credit_factor = Decimal('1') + (years_delayed * self.delayed_retirement_credit / Decimal('100'))
            return (base_benefit * credit_factor).quantize(Decimal('0.01'))
        
        else:
            # Retire at full retirement age - no adjustment
            return base_benefit
    
    def get_annual_benefit(self, retirement_age: Decimal = None) -> Decimal:
        """Get annual Social Security benefit."""
        return self.get_adjusted_monthly_benefit(retirement_age) * 12
    
    def get_lifetime_benefits(self, retirement_age: Decimal = None, life_expectancy: Decimal = Decimal('85')) -> Decimal:
        """
        Estimate lifetime Social Security benefits.
        
        Args:
            retirement_age: When to start claiming benefits
            life_expectancy: Expected life expectancy
            
        Returns:
            Total estimated lifetime benefits
        """
        if retirement_age is None:
            retirement_age = self.retirement_age or self.full_retirement_age
        
        years_of_benefits = life_expectancy - retirement_age
        if years_of_benefits <= 0:
            return Decimal('0')
        
        annual_benefit = self.get_annual_benefit(retirement_age)
        return (annual_benefit * years_of_benefits).quantize(Decimal('0.01'))
    
    def should_delay_retirement(self, life_expectancy: Decimal = Decimal('85')) -> bool:
        """
        Determine if delaying retirement would result in higher lifetime benefits.
        
        This is a simplified analysis - real decisions should consider many factors.
        """
        # Compare lifetime benefits at full retirement age vs delayed
        benefits_at_fra = self.get_lifetime_benefits(self.full_retirement_age, life_expectancy)
        benefits_delayed = self.get_lifetime_benefits(Decimal('70'), life_expectancy)  # Max delay to 70
        
        return benefits_delayed > benefits_at_fra
    
    def get_breakeven_age(self, early_retirement_age: Decimal = Decimal('62')) -> Decimal:
        """
        Calculate breakeven age where cumulative benefits equal full retirement age benefits.
        
        Args:
            early_retirement_age: Age to start early benefits (typically 62)
            
        Returns:
            Age where cumulative benefits break even
        """
        early_monthly = self.get_adjusted_monthly_benefit(early_retirement_age)
        full_monthly = self.get_adjusted_monthly_benefit(self.full_retirement_age)
        
        if early_monthly >= full_monthly:
            return early_retirement_age  # No penalty, so early is always better
        
        # Calculate when cumulative benefits equal out
        years_of_early_benefits = self.full_retirement_age - early_retirement_age
        cumulative_early = early_monthly * years_of_early_benefits * 12
        
        monthly_difference = full_monthly - early_monthly
        months_to_break_even = cumulative_early / monthly_difference
        
        breakeven_age = self.full_retirement_age + (months_to_break_even / 12)
        return breakeven_age.quantize(Decimal('0.1'))
    
    # Formatting methods
    
    def get_monthly_benefit_formatted(self) -> str:
        """Format monthly benefit as currency."""
        return f"${self.monthly_benefit:,}"
    
    def get_adjusted_monthly_benefit_formatted(self, retirement_age: Decimal = None) -> str:
        """Format adjusted monthly benefit as currency."""
        benefit = self.get_adjusted_monthly_benefit(retirement_age)
        return f"${benefit:,}"
    
    def get_annual_benefit_formatted(self, retirement_age: Decimal = None) -> str:
        """Format annual benefit as currency."""
        benefit = self.get_annual_benefit(retirement_age)
        return f"${benefit:,}"
    
    def get_full_retirement_age_formatted(self) -> str:
        """Format full retirement age."""
        age_years = int(self.full_retirement_age)
        age_months = int((self.full_retirement_age - age_years) * 12)
        
        if age_months == 0:
            return f"{age_years}"
        else:
            return f"{age_years} years, {age_months} months"
    
    def format_summary(self) -> str:
        """Generate human-readable summary of Social Security estimate."""
        lines = [
            "Social Security Estimate",
            "=" * 25,
            f"Full retirement age: {self.get_full_retirement_age_formatted()}",
            f"Monthly benefit at FRA: {self.get_monthly_benefit_formatted()}",
            f"Annual benefit at FRA: {self.get_annual_benefit_formatted()}",
        ]
        
        if self.retirement_age and self.retirement_age != self.full_retirement_age:
            lines.extend([
                "",
                f"Planned retirement age: {self.retirement_age}",
                f"Adjusted monthly benefit: {self.get_adjusted_monthly_benefit_formatted()}",
                f"Adjusted annual benefit: {self.get_annual_benefit_formatted()}",
            ])
        
        lines.extend([
            "",
            f"Early retirement penalty: {self.early_retirement_penalty}% reduction",
            f"Delayed retirement credit: {self.delayed_retirement_credit}% increase per year",
        ])
        
        return "\n".join(lines)
    
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            'monthly_benefit': str(self.monthly_benefit),
            'full_retirement_age': str(self.full_retirement_age),
            'early_retirement_penalty': str(self.early_retirement_penalty),
            'delayed_retirement_credit': str(self.delayed_retirement_credit),
            'estimated_monthly_earnings': str(self.estimated_monthly_earnings),
            'retirement_age': str(self.retirement_age) if self.retirement_age else None,
            'adjusted_monthly_benefit': str(self.get_adjusted_monthly_benefit()),
            'annual_benefit': str(self.get_annual_benefit()),
            'should_delay_retirement': self.should_delay_retirement()
        }
    
    @classmethod
    def create_estimate(
        cls,
        annual_income: Decimal,
        current_age: Decimal,
        retirement_age: Decimal
    ) -> 'SocialSecurityEstimate':
        """
        Create a simplified Social Security estimate based on income.
        
        This is a rough approximation for planning purposes.
        Real estimates should use official SSA tools.
        """
        # Simplified calculation based on average monthly earnings
        # Real SSA calculation is much more complex
        monthly_earnings = annual_income / 12
        
        # Simplified PIA calculation (very rough approximation)
        # Real calculation uses bend points and indexed earnings
        if monthly_earnings <= Decimal('1000'):
            monthly_benefit = monthly_earnings * Decimal('0.90')
        elif monthly_earnings <= Decimal('5000'):
            monthly_benefit = Decimal('900') + (monthly_earnings - Decimal('1000')) * Decimal('0.32')
        else:
            monthly_benefit = Decimal('2180') + (monthly_earnings - Decimal('5000')) * Decimal('0.15')
        
        # Cap at maximum benefit (approximate)
        monthly_benefit = min(monthly_benefit, Decimal('4500'))
        
        # Determine full retirement age (simplified - born after 1960)
        full_retirement_age = Decimal('67')
        
        return cls(
            monthly_benefit=monthly_benefit,
            full_retirement_age=full_retirement_age,
            early_retirement_penalty=Decimal('25'),  # Approximate for retiring at 62
            delayed_retirement_credit=Decimal('8'),   # 8% per year up to age 70
            estimated_monthly_earnings=monthly_earnings,
            retirement_age=retirement_age
        )