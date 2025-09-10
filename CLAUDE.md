# python_stuff2 Development Guidelines

Auto-generated from all feature plans. Last updated: 2025-09-10

## Active Technologies
- Python 3.11+ with tkinter (001-i-want-to: Compound Interest Calculator, 002-new-feature-retirement: Retirement Planning Calculator)
- pytest for testing framework
- Decimal for financial calculations with high precision (getcontext().prec = 50)
- argparse for CLI interfaces

## Project Structure
```
src/
├── models/
├── services/
├── cli/
└── lib/
    ├── calculator_lib/   # Core calculation logic
    └── gui/             # tkinter GUI components

tests/
├── contract/
├── integration/
└── unit/
```

## Commands
# Calculator Library CLI
```bash
# Calculate compound interest
python -m src.lib.calculator_lib calculate --principal 1000 --rate 5 --frequency monthly --years 10

# Calculate loan payments
python -m src.lib.calculator_lib loan-payment --loan-amount 150000 --rate 6.0 --years 10

# Calculate retirement planning
python -m src.lib.calculator_lib retirement --current-age 30 --retirement-age 65 --current-savings 25000 --target-income 80000

# Launch GUI application  
python src/main.py
```

## Code Style
Python: Follow PEP 8, use type hints, format with black

## Recent Changes
- 002-new-feature-retirement: Added retirement planning calculator with CLI and GUI interfaces
- 001-i-want-to: Added compound interest calculator with tkinter GUI
- Implemented tabbed GUI interface supporting investment, loan, and retirement calculators

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->