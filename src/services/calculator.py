"""
T018: Create calculator service with Decimal precision
T019: Implement compound interest formula
Core compound interest calculation service.
"""
from decimal import Decimal, getcontext
from datetime import datetime
from typing import Tuple
from models.investment import InvestmentParameters
from models.result import CalculationResult


# Set high precision for financial calculations
getcontext().prec = 50


class CompoundInterestCalculator:
    """Service for calculating compound interest with high precision."""
    
    def __init__(self):
        """Initialize calculator with proper decimal precision."""
        # Ensure high precision for accurate financial calculations
        getcontext().prec = 50
    
    def calculate(self, parameters: InvestmentParameters) -> CalculationResult:
        """
        Calculate compound interest using the formula: A = P(1 + r/n)^(n*t)
        
        Where:
        A = Final amount
        P = Principal (initial investment)
        r = Annual interest rate (as decimal)
        n = Number of times interest is compounded per year
        t = Time in years
        
        Args:
            parameters: Investment parameters containing P, r, n, t
            
        Returns:
            CalculationResult with final amount, interest, and effective rate
        """
        # Extract values
        P = parameters.principal
        r = parameters.get_rate_as_decimal()  # Convert percentage to decimal
        n = Decimal(str(parameters.get_compounding_periods_per_year()))
        t = parameters.time_period
        
        # Calculate compound interest: A = P(1 + r/n)^(n*t)
        if r == Decimal('0'):
            # Special case: 0% interest rate
            final_amount = P
            effective_rate = Decimal('0')
        else:
            # Standard compound interest calculation
            rate_per_period = r / n  # r/n
            periods_total = n * t    # n*t
            
            # (1 + r/n)^(n*t)
            compound_factor = (Decimal('1') + rate_per_period) ** periods_total
            final_amount = P * compound_factor
            
            # Calculate effective annual rate: (1 + r/n)^n - 1
            effective_rate = ((Decimal('1') + rate_per_period) ** n - Decimal('1')) * Decimal('100')
        
        # Round results to appropriate precision for display
        final_amount = final_amount.quantize(Decimal('0.01'))
        effective_rate = effective_rate.quantize(Decimal('0.001'))
        
        return CalculationResult.create_from_calculation(
            principal=P,
            final_amount=final_amount,
            effective_rate=effective_rate,
            timestamp=datetime.now()
        )
    
    def calculate_loan_payment(self, parameters: InvestmentParameters) -> 'LoanPaymentResult':
        """
        Calculate monthly loan payment using the formula: PMT = P * [r(1+r)^n] / [(1+r)^n - 1]
        
        Where:
        PMT = Monthly payment
        P = Principal loan amount
        r = Monthly interest rate (annual rate / 12)
        n = Total number of payments (years * 12)
        
        Args:
            parameters: Loan parameters (principal=loan amount, rate=annual %, time=years)
            
        Returns:
            LoanPaymentResult with monthly payment, total interest, and payment breakdown
        """
        # Extract values
        P = parameters.principal  # Loan amount
        annual_rate = parameters.get_rate_as_decimal()  # Annual rate as decimal
        years = parameters.time_period
        
        # For loan payments, we typically use monthly compounding
        monthly_rate = annual_rate / Decimal('12')  # Monthly interest rate
        total_payments = years * Decimal('12')  # Total number of monthly payments
        
        if annual_rate == Decimal('0'):
            # Special case: 0% interest rate
            monthly_payment = P / total_payments
            total_amount_paid = P
            total_interest_paid = Decimal('0')
        else:
            # Calculate monthly payment: PMT = P * [r(1+r)^n] / [(1+r)^n - 1]
            factor = (Decimal('1') + monthly_rate) ** total_payments
            monthly_payment = P * (monthly_rate * factor) / (factor - Decimal('1'))
            
            # Calculate totals
            total_amount_paid = monthly_payment * total_payments
            total_interest_paid = total_amount_paid - P
        
        # Round to appropriate precision
        monthly_payment = monthly_payment.quantize(Decimal('0.01'))
        total_amount_paid = total_amount_paid.quantize(Decimal('0.01'))
        total_interest_paid = total_interest_paid.quantize(Decimal('0.01'))
        
        # Calculate effective annual rate (APR)
        effective_rate = ((Decimal('1') + monthly_rate) ** Decimal('12') - Decimal('1')) * Decimal('100')
        effective_rate = effective_rate.quantize(Decimal('0.001'))
        
        from models.result import LoanPaymentResult
        return LoanPaymentResult(
            loan_amount=P,
            monthly_payment=monthly_payment,
            total_amount_paid=total_amount_paid,
            total_interest_paid=total_interest_paid,
            effective_rate=effective_rate,
            number_of_payments=int(total_payments),
            calculation_timestamp=datetime.now()
        )
    
    def calculate_future_value_series(
        self, 
        parameters: InvestmentParameters, 
        num_points: int = 100
    ) -> list[Tuple[Decimal, Decimal]]:
        """
        Calculate compound growth over time for plotting/analysis.
        
        Args:
            parameters: Investment parameters
            num_points: Number of time points to calculate
            
        Returns:
            List of (time, amount) tuples
        """
        points = []
        time_increment = parameters.time_period / Decimal(str(num_points - 1))
        
        for i in range(num_points):
            time_point = time_increment * Decimal(str(i))
            
            # Create temporary parameters for this time point
            temp_params = InvestmentParameters(
                principal=parameters.principal,
                annual_rate=parameters.annual_rate,
                compound_frequency=parameters.compound_frequency,
                time_period=time_point
            )
            
            result = self.calculate(temp_params)
            points.append((time_point, result.final_amount))
        
        return points
    
    def compare_frequencies(
        self, 
        parameters: InvestmentParameters
    ) -> dict[str, CalculationResult]:
        """
        Compare results across all compounding frequencies.
        
        Args:
            parameters: Base investment parameters
            
        Returns:
            Dictionary mapping frequency names to calculation results
        """
        from models.frequency import CompoundFrequency
        
        results = {}
        
        for frequency in CompoundFrequency:
            temp_params = InvestmentParameters(
                principal=parameters.principal,
                annual_rate=parameters.annual_rate,
                compound_frequency=frequency,
                time_period=parameters.time_period
            )
            
            result = self.calculate(temp_params)
            results[frequency.to_display_string()] = result
        
        return results
    
    def calculate_required_rate(
        self,
        principal: Decimal,
        target_amount: Decimal,
        compound_frequency: 'CompoundFrequency',
        time_period: Decimal
    ) -> Decimal:
        """
        Calculate the required interest rate to reach a target amount.
        Uses the rearranged compound interest formula: r = n[(A/P)^(1/(n*t)) - 1]
        
        Args:
            principal: Initial investment
            target_amount: Desired final amount
            compound_frequency: How often interest compounds
            time_period: Investment duration in years
            
        Returns:
            Required annual interest rate as percentage
        """
        if target_amount <= principal:
            return Decimal('0')
        
        n = Decimal(str(compound_frequency.value))
        t = time_period
        
        # r = n[(A/P)^(1/(n*t)) - 1]
        ratio = target_amount / principal
        exponent = Decimal('1') / (n * t)
        
        # Calculate the nth root using decimal power
        base = ratio ** exponent
        rate_decimal = n * (base - Decimal('1'))
        
        # Convert to percentage
        rate_percentage = rate_decimal * Decimal('100')
        
        return rate_percentage.quantize(Decimal('0.0001'))
    
    def calculate_required_time(
        self,
        principal: Decimal,
        target_amount: Decimal,
        annual_rate: Decimal,
        compound_frequency: 'CompoundFrequency'
    ) -> Decimal:
        """
        Calculate the required time to reach a target amount.
        Uses: t = ln(A/P) / (n * ln(1 + r/n))
        
        Args:
            principal: Initial investment
            target_amount: Desired final amount
            annual_rate: Annual interest rate as percentage
            compound_frequency: How often interest compounds
            
        Returns:
            Required time in years
        """
        if target_amount <= principal or annual_rate <= 0:
            return Decimal('0')
        
        import math
        
        n = compound_frequency.value
        r = float(annual_rate) / 100.0  # Convert to decimal
        
        # t = ln(A/P) / (n * ln(1 + r/n))
        ratio = float(target_amount) / float(principal)
        numerator = math.log(ratio)
        denominator = n * math.log(1 + r/n)
        
        time_years = numerator / denominator
        
        return Decimal(str(time_years)).quantize(Decimal('0.01'))