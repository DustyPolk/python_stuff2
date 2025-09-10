"""
T020: RetirementResult model with formatting methods.

Output of retirement calculations with display formatting.
"""
from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class RetirementResult:
    """Result of retirement calculation with all key metrics."""
    
    projected_savings: Decimal
    monthly_savings_needed: Decimal
    total_contributions: Decimal
    total_employer_match: Decimal
    inflation_adjusted_target: Decimal
    retirement_gap: Decimal  # Negative = surplus, Positive = shortfall
    social_security_benefit: Decimal
    calculation_timestamp: datetime
    
    # Additional analysis fields
    years_to_retirement: Optional[Decimal] = None
    current_savings: Optional[Decimal] = None
    target_annual_income: Optional[Decimal] = None
    effective_return_rate: Optional[Decimal] = None
    
    def __post_init__(self):
        """Calculate derived fields after initialization."""
        # Round all monetary values to cents
        self.projected_savings = self.projected_savings.quantize(Decimal('0.01'))
        self.monthly_savings_needed = self.monthly_savings_needed.quantize(Decimal('0.01'))
        self.total_contributions = self.total_contributions.quantize(Decimal('0.01'))
        self.total_employer_match = self.total_employer_match.quantize(Decimal('0.01'))
        self.inflation_adjusted_target = self.inflation_adjusted_target.quantize(Decimal('0.01'))
        self.retirement_gap = self.retirement_gap.quantize(Decimal('0.01'))
        self.social_security_benefit = self.social_security_benefit.quantize(Decimal('0.01'))
    
    def has_shortfall(self) -> bool:
        """Check if there's a retirement shortfall."""
        return self.retirement_gap > 0
    
    def has_surplus(self) -> bool:
        """Check if there's a retirement surplus."""
        return self.retirement_gap < 0
    
    def get_gap_percentage(self) -> Decimal:
        """Get retirement gap as percentage of target income."""
        if self.target_annual_income and self.target_annual_income > 0:
            return (self.retirement_gap / self.target_annual_income * 100).quantize(Decimal('0.1'))
        return Decimal('0')
    
    def get_years_of_coverage(self) -> Decimal:
        """Calculate how many years the projected savings will last."""
        if self.inflation_adjusted_target > 0:
            return (self.projected_savings / self.inflation_adjusted_target).quantize(Decimal('0.1'))
        return Decimal('999')  # Effectively infinite
    
    def get_monthly_total_income(self) -> Decimal:
        """Get total projected monthly income including Social Security."""
        monthly_from_savings = self.inflation_adjusted_target / 12
        return monthly_from_savings + self.social_security_benefit
    
    def get_replacement_ratio(self) -> Decimal:
        """
        Get income replacement ratio (projected income / current target).
        
        Returns percentage that projected income represents of target income.
        """
        if self.target_annual_income and self.target_annual_income > 0:
            projected_annual = self.inflation_adjusted_target + (self.social_security_benefit * 12)
            return (projected_annual / self.target_annual_income * 100).quantize(Decimal('0.1'))
        return Decimal('100')
    
    # Formatting methods for display
    
    def get_projected_savings_formatted(self) -> str:
        """Format projected savings as currency."""
        return f"${self.projected_savings:,}"
    
    def get_monthly_savings_needed_formatted(self) -> str:
        """Format monthly savings needed as currency."""
        return f"${self.monthly_savings_needed:,}"
    
    def get_total_contributions_formatted(self) -> str:
        """Format total contributions as currency."""
        return f"${self.total_contributions:,}"
    
    def get_total_employer_match_formatted(self) -> str:
        """Format total employer match as currency."""
        return f"${self.total_employer_match:,}"
    
    def get_inflation_adjusted_target_formatted(self) -> str:
        """Format inflation-adjusted target as currency."""
        return f"${self.inflation_adjusted_target:,}"
    
    def get_retirement_gap_formatted(self) -> str:
        """Format retirement gap as currency with +/- indicator."""
        if self.retirement_gap > 0:
            return f"${self.retirement_gap:,} shortfall"
        elif self.retirement_gap < 0:
            return f"${abs(self.retirement_gap):,} surplus"
        else:
            return "Break-even"
    
    def get_social_security_benefit_formatted(self) -> str:
        """Format Social Security benefit as currency."""
        return f"${self.social_security_benefit:,}/month"
    
    def get_gap_percentage_formatted(self) -> str:
        """Format gap percentage with sign."""
        gap_pct = self.get_gap_percentage()
        if gap_pct > 0:
            return f"{gap_pct}% shortfall"
        elif gap_pct < 0:
            return f"{abs(gap_pct)}% surplus"
        else:
            return "0% (break-even)"
    
    def get_years_of_coverage_formatted(self) -> str:
        """Format years of coverage."""
        years = self.get_years_of_coverage()
        if years > 100:
            return "100+ years"
        return f"{years} years"
    
    def get_replacement_ratio_formatted(self) -> str:
        """Format replacement ratio as percentage."""
        return f"{self.get_replacement_ratio()}%"
    
    def format_summary(self) -> str:
        """Generate a human-readable summary of results."""
        lines = [
            "Retirement Planning Summary",
            "=" * 30,
            f"Projected savings at retirement: {self.get_projected_savings_formatted()}",
            f"Monthly savings needed: {self.get_monthly_savings_needed_formatted()}",
            f"Total personal contributions: {self.get_total_contributions_formatted()}",
            f"Total employer match: {self.get_total_employer_match_formatted()}",
            f"Inflation-adjusted target: {self.get_inflation_adjusted_target_formatted()}",
            f"Social Security (monthly): {self.get_social_security_benefit_formatted()}",
            "",
            f"Retirement gap: {self.get_retirement_gap_formatted()}",
            f"Years of coverage: {self.get_years_of_coverage_formatted()}",
            f"Income replacement ratio: {self.get_replacement_ratio_formatted()}",
        ]
        
        # Add recommendation
        if self.has_shortfall():
            lines.append("")
            lines.append("Recommendation: Increase monthly savings or extend retirement age")
        elif self.has_surplus():
            lines.append("")
            lines.append("Recommendation: On track to exceed retirement goals")
        else:
            lines.append("")
            lines.append("Recommendation: On track to meet retirement goals")
        
        return "\n".join(lines)
    
    def get_recommendation(self) -> str:
        """Get a specific recommendation based on results."""
        if self.retirement_gap > self.inflation_adjusted_target * Decimal('0.1'):  # >10% shortfall
            return "Consider significantly increasing monthly savings or extending retirement age"
        elif self.retirement_gap > 0:  # Small shortfall
            return "Consider slightly increasing monthly savings or working 1-2 additional years"
        elif self.retirement_gap < -self.inflation_adjusted_target * Decimal('0.2'):  # >20% surplus
            return "You may be able to retire earlier or reduce monthly savings"
        elif self.retirement_gap < 0:  # Small surplus
            return "On track to exceed retirement goals - consider early retirement options"
        else:  # Break-even
            return "On track to meet retirement goals exactly"
    
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            'projected_savings': str(self.projected_savings),
            'monthly_savings_needed': str(self.monthly_savings_needed),
            'total_contributions': str(self.total_contributions),
            'total_employer_match': str(self.total_employer_match),
            'inflation_adjusted_target': str(self.inflation_adjusted_target),
            'retirement_gap': str(self.retirement_gap),
            'social_security_benefit': str(self.social_security_benefit),
            'calculation_timestamp': self.calculation_timestamp.isoformat(),
            'years_to_retirement': str(self.years_to_retirement) if self.years_to_retirement else None,
            'current_savings': str(self.current_savings) if self.current_savings else None,
            'target_annual_income': str(self.target_annual_income) if self.target_annual_income else None,
            'gap_percentage': str(self.get_gap_percentage()),
            'years_of_coverage': str(self.get_years_of_coverage()),
            'replacement_ratio': str(self.get_replacement_ratio()),
            'has_shortfall': self.has_shortfall(),
            'has_surplus': self.has_surplus(),
            'recommendation': self.get_recommendation()
        }
    
    @classmethod
    def create_from_calculation(
        cls,
        projected_savings: Decimal,
        monthly_savings_needed: Decimal,
        total_contributions: Decimal,
        total_employer_match: Decimal,
        inflation_adjusted_target: Decimal,
        social_security_benefit: Decimal,
        current_savings: Decimal,
        target_annual_income: Decimal,
        years_to_retirement: Decimal,
        timestamp: datetime = None
    ) -> 'RetirementResult':
        """
        Create RetirementResult from calculation components.
        
        This is the primary factory method for creating results.
        """
        if timestamp is None:
            timestamp = datetime.now()
        
        retirement_gap = inflation_adjusted_target - projected_savings
        
        return cls(
            projected_savings=projected_savings,
            monthly_savings_needed=monthly_savings_needed,
            total_contributions=total_contributions,
            total_employer_match=total_employer_match,
            inflation_adjusted_target=inflation_adjusted_target,
            retirement_gap=retirement_gap,
            social_security_benefit=social_security_benefit,
            calculation_timestamp=timestamp,
            years_to_retirement=years_to_retirement,
            current_savings=current_savings,
            target_annual_income=target_annual_income
        )