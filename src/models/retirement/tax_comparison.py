"""
T021: TaxComparison model for comparing tax advantages.

Tax advantage comparison between different account types.
"""
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional, Dict


@dataclass
class TaxComparison:
    """Tax advantage comparison between account types."""
    
    traditional_net_worth: Decimal
    roth_net_worth: Decimal
    tax_savings_traditional: Decimal  # Current year tax savings
    tax_cost_roth: Decimal  # Current year tax cost
    retirement_tax_cost: Decimal  # Estimated taxes on traditional withdrawals
    current_tax_rate: Decimal  # Current marginal tax rate
    retirement_tax_rate: Decimal  # Retirement tax rate assumption
    
    # Additional analysis fields
    contribution_amount: Optional[Decimal] = None
    years_to_retirement: Optional[Decimal] = None
    
    def __post_init__(self):
        """Round values after initialization."""
        # Round monetary values to cents
        self.traditional_net_worth = self.traditional_net_worth.quantize(Decimal('0.01'))
        self.roth_net_worth = self.roth_net_worth.quantize(Decimal('0.01'))
        self.tax_savings_traditional = self.tax_savings_traditional.quantize(Decimal('0.01'))
        self.tax_cost_roth = self.tax_cost_roth.quantize(Decimal('0.01'))
        self.retirement_tax_cost = self.retirement_tax_cost.quantize(Decimal('0.01'))
        
        # Round percentages to 0.1%
        self.current_tax_rate = self.current_tax_rate.quantize(Decimal('0.1'))
        self.retirement_tax_rate = self.retirement_tax_rate.quantize(Decimal('0.1'))
    
    def get_net_worth_difference(self) -> Decimal:
        """Calculate difference in net worth (Roth - Traditional)."""
        return self.roth_net_worth - self.traditional_net_worth
    
    def get_tax_advantage_amount(self) -> Decimal:
        """Get the dollar advantage of the better strategy."""
        return abs(self.get_net_worth_difference())
    
    def get_better_strategy(self) -> str:
        """Determine which strategy provides better net worth."""
        if self.roth_net_worth > self.traditional_net_worth:
            return "Roth"
        elif self.traditional_net_worth > self.roth_net_worth:
            return "Traditional"
        else:
            return "Equal"
    
    def get_current_tax_impact(self) -> Decimal:
        """Get current year tax impact (negative = savings, positive = cost)."""
        return self.tax_cost_roth - self.tax_savings_traditional
    
    def get_retirement_tax_impact(self) -> Decimal:
        """Get retirement tax impact for traditional accounts."""
        return self.retirement_tax_cost
    
    def get_effective_tax_rate_traditional(self) -> Decimal:
        """Calculate effective tax rate for traditional strategy."""
        if self.traditional_net_worth > 0:
            return (self.retirement_tax_cost / self.traditional_net_worth * 100).quantize(Decimal('0.1'))
        return Decimal('0')
    
    def get_break_even_tax_rate(self) -> Decimal:
        """
        Calculate the retirement tax rate where both strategies are equal.
        
        Returns the tax rate at retirement where traditional and Roth have equal value.
        """
        if self.contribution_amount and self.contribution_amount > 0:
            # For equal net worth, traditional after-tax value should equal Roth value
            # Traditional_after_tax = Traditional_gross * (1 - retirement_tax_rate)
            # Roth_value = Contribution * (1 - current_tax_rate) * growth_factor
            
            current_tax_factor = Decimal('1') - (self.current_tax_rate / 100)
            if self.traditional_net_worth > 0:
                break_even_rate = (1 - (self.roth_net_worth / self.traditional_net_worth)) * 100
                return max(Decimal('0'), min(break_even_rate, Decimal('100'))).quantize(Decimal('0.1'))
        
        return self.current_tax_rate  # Default to current rate if can't calculate
    
    def is_traditional_better(self) -> bool:
        """Check if traditional strategy is better."""
        return self.traditional_net_worth > self.roth_net_worth
    
    def is_roth_better(self) -> bool:
        """Check if Roth strategy is better."""
        return self.roth_net_worth > self.traditional_net_worth
    
    def get_percentage_advantage(self) -> Decimal:
        """Get percentage advantage of better strategy."""
        if self.traditional_net_worth == 0 and self.roth_net_worth == 0:
            return Decimal('0')
        
        max_worth = max(self.traditional_net_worth, self.roth_net_worth)
        min_worth = min(self.traditional_net_worth, self.roth_net_worth)
        
        if min_worth > 0:
            return ((max_worth - min_worth) / min_worth * 100).quantize(Decimal('0.1'))
        else:
            return Decimal('100')  # 100% advantage if other is zero
    
    def get_recommended_strategy(self) -> str:
        """Get detailed recommendation based on comparison."""
        better = self.get_better_strategy()
        advantage = self.get_percentage_advantage()
        
        if better == "Equal":
            return "Both strategies provide equal value - choose based on personal preference"
        elif advantage < Decimal('5'):
            return f"{better} strategy is slightly better ({advantage}% advantage) - either choice is reasonable"
        elif advantage < Decimal('15'):
            return f"{better} strategy is moderately better ({advantage}% advantage) - recommended choice"
        else:
            return f"{better} strategy is significantly better ({advantage}% advantage) - strongly recommended"
    
    def get_tax_scenario_analysis(self) -> Dict[str, str]:
        """Analyze different tax scenarios."""
        scenarios = {}
        
        # Current tax vs retirement tax analysis
        if self.current_tax_rate > self.retirement_tax_rate:
            scenarios['tax_rate_trend'] = "Tax rates expected to decrease in retirement - favors Traditional"
        elif self.current_tax_rate < self.retirement_tax_rate:
            scenarios['tax_rate_trend'] = "Tax rates expected to increase in retirement - favors Roth"
        else:
            scenarios['tax_rate_trend'] = "Tax rates expected to remain the same - minimal difference"
        
        # Break-even analysis
        break_even = self.get_break_even_tax_rate()
        scenarios['break_even'] = f"Break-even retirement tax rate: {break_even}%"
        
        # Current impact
        current_impact = self.get_current_tax_impact()
        if current_impact > 0:
            scenarios['current_impact'] = f"Choosing Roth costs ${current_impact:,} more in current taxes"
        else:
            scenarios['current_impact'] = f"Choosing Traditional saves ${abs(current_impact):,} in current taxes"
        
        return scenarios
    
    # Formatting methods
    
    def get_traditional_net_worth_formatted(self) -> str:
        """Format traditional net worth as currency."""
        return f"${self.traditional_net_worth:,}"
    
    def get_roth_net_worth_formatted(self) -> str:
        """Format Roth net worth as currency."""
        return f"${self.roth_net_worth:,}"
    
    def get_net_worth_difference_formatted(self) -> str:
        """Format net worth difference with advantage indicator."""
        diff = self.get_net_worth_difference()
        if diff > 0:
            return f"${diff:,} advantage to Roth"
        elif diff < 0:
            return f"${abs(diff):,} advantage to Traditional"
        else:
            return "$0 (equal value)"
    
    def get_tax_savings_traditional_formatted(self) -> str:
        """Format traditional tax savings as currency."""
        return f"${self.tax_savings_traditional:,}"
    
    def get_tax_cost_roth_formatted(self) -> str:
        """Format Roth tax cost as currency."""
        return f"${self.tax_cost_roth:,}"
    
    def get_retirement_tax_cost_formatted(self) -> str:
        """Format retirement tax cost as currency."""
        return f"${self.retirement_tax_cost:,}"
    
    def format_summary(self) -> str:
        """Generate human-readable summary of tax comparison."""
        lines = [
            "Tax Strategy Comparison",
            "=" * 25,
            f"Traditional 401(k)/IRA net worth: {self.get_traditional_net_worth_formatted()}",
            f"Roth 401(k)/IRA net worth: {self.get_roth_net_worth_formatted()}",
            f"Net worth difference: {self.get_net_worth_difference_formatted()}",
            "",
            "Current Year Impact:",
            f"Traditional tax savings: {self.get_tax_savings_traditional_formatted()}",
            f"Roth tax cost: {self.get_tax_cost_roth_formatted()}",
            "",
            "Retirement Impact:",
            f"Traditional withdrawal taxes: {self.get_retirement_tax_cost_formatted()}",
            f"Roth withdrawal taxes: $0",
            "",
            f"Better strategy: {self.get_better_strategy()}",
            f"Advantage: {self.get_percentage_advantage()}%",
            "",
            f"Recommendation: {self.get_recommended_strategy()}"
        ]
        
        # Add scenario analysis
        scenarios = self.get_tax_scenario_analysis()
        if scenarios:
            lines.append("")
            lines.append("Analysis:")
            for key, value in scenarios.items():
                lines.append(f"- {value}")
        
        return "\n".join(lines)
    
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            'traditional_net_worth': str(self.traditional_net_worth),
            'roth_net_worth': str(self.roth_net_worth),
            'tax_savings_traditional': str(self.tax_savings_traditional),
            'tax_cost_roth': str(self.tax_cost_roth),
            'retirement_tax_cost': str(self.retirement_tax_cost),
            'current_tax_rate': str(self.current_tax_rate),
            'retirement_tax_rate': str(self.retirement_tax_rate),
            'net_worth_difference': str(self.get_net_worth_difference()),
            'better_strategy': self.get_better_strategy(),
            'percentage_advantage': str(self.get_percentage_advantage()),
            'break_even_tax_rate': str(self.get_break_even_tax_rate()),
            'recommended_strategy': self.get_recommended_strategy(),
            'tax_scenario_analysis': self.get_tax_scenario_analysis()
        }
    
    @classmethod
    def create_comparison(
        cls,
        contribution_amount: Decimal,
        years_to_retirement: Decimal,
        current_tax_rate: Decimal,
        retirement_tax_rate: Decimal,
        annual_return_rate: Decimal
    ) -> 'TaxComparison':
        """
        Create tax comparison from basic parameters.
        
        Args:
            contribution_amount: Annual contribution amount
            years_to_retirement: Years until retirement
            current_tax_rate: Current marginal tax rate (percentage)
            retirement_tax_rate: Expected retirement tax rate (percentage)
            annual_return_rate: Expected annual return rate (percentage)
        """
        # Convert percentages to decimals
        current_rate_decimal = current_tax_rate / 100
        retirement_rate_decimal = retirement_tax_rate / 100
        return_rate_decimal = annual_return_rate / 100
        
        # Calculate growth factor
        growth_factor = (Decimal('1') + return_rate_decimal) ** years_to_retirement
        
        # Traditional: Full contribution grows, then taxed at withdrawal
        traditional_gross = contribution_amount * growth_factor
        traditional_tax = traditional_gross * retirement_rate_decimal
        traditional_net = traditional_gross - traditional_tax
        
        # Roth: After-tax contribution grows tax-free
        roth_contribution = contribution_amount * (Decimal('1') - current_rate_decimal)
        roth_net = roth_contribution * growth_factor
        
        # Tax impacts
        traditional_tax_savings = contribution_amount * current_rate_decimal
        roth_tax_cost = contribution_amount * current_rate_decimal
        
        return cls(
            traditional_net_worth=traditional_net,
            roth_net_worth=roth_net,
            tax_savings_traditional=traditional_tax_savings,
            tax_cost_roth=roth_tax_cost,
            retirement_tax_cost=traditional_tax,
            current_tax_rate=current_tax_rate,
            retirement_tax_rate=retirement_tax_rate,
            contribution_amount=contribution_amount,
            years_to_retirement=years_to_retirement
        )