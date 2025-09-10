import sys
sys.path.insert(0, 'src')

from services.calculator import CompoundInterestCalculator
from models.investment import InvestmentParameters
from models.frequency import CompoundFrequency
from decimal import Decimal

def test_calculation():
    calc = CompoundInterestCalculator()
    params = InvestmentParameters(
        principal=Decimal('1000'),
        annual_rate=Decimal('5.0'),
        compound_frequency=CompoundFrequency.MONTHLY,
        time_period=Decimal('10')
    )
    result = calc.calculate(params)
    print(f'Final Amount: ${result.final_amount}')
    print(f'Interest: ${result.total_interest}')
    print('Core calculation works!')

if __name__ == '__main__':
    test_calculation()