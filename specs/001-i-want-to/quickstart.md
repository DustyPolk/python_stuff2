# Quickstart Guide: Compound Interest Calculator

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## Installation

### 1. Clone the repository
```bash
git clone <repository-url>
cd compound-interest-calculator
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run tests to verify installation
```bash
pytest tests/
```

## Quick Test Scenarios

### Scenario 1: Basic GUI Launch
```bash
python src/main.py
```
**Expected**: GUI window opens with input fields for principal, rate, frequency dropdown, and years.

### Scenario 2: Command Line Calculation
```bash
python -m calculator_lib calculate --principal 1000 --rate 5 --frequency monthly --years 10
```
**Expected Output**:
```
Compound Interest Calculation Results
=====================================
Principal Amount: $1,000.00
Annual Rate: 5.0%
Compounding: monthly
Time Period: 10 years

Final Amount: $1,647.01
Interest Earned: $647.01
Effective Annual Rate: 5.116%
```

### Scenario 3: GUI Calculation Test
1. Launch the application: `python src/main.py`
2. Enter the following values:
   - Principal: 5000
   - Annual Rate: 7.5
   - Frequency: Select "Quarterly"
   - Years: 15
3. Click "Calculate"
4. **Expected**: Results display showing:
   - Final Amount: $15,156.81
   - Interest Earned: $10,156.81

### Scenario 4: Input Validation Test
1. Launch the application
2. Try entering negative principal: -1000
3. **Expected**: Error message "Amount must be positive and less than $1 billion"
4. Try entering rate > 100: 150
5. **Expected**: Error message "Rate must be between 0% and 100%"

### Scenario 5: History Feature Test
1. Launch the application
2. Perform calculation #1:
   - Principal: 1000, Rate: 5, Frequency: Monthly, Years: 1
   - Click "Calculate"
3. Perform calculation #2:
   - Principal: 2000, Rate: 6, Frequency: Quarterly, Years: 2
   - Click "Calculate"
4. **Expected**: History panel shows both calculations
5. Perform 4 more calculations
6. **Expected**: History shows only the 5 most recent calculations

### Scenario 6: Clipboard Export Test
1. Launch the application
2. Perform any calculation
3. Click "Copy to Clipboard" button
4. Paste into a text editor
5. **Expected**: Formatted calculation results appear

## Verification Checklist

### Core Functionality
- [ ] GUI launches without errors
- [ ] CLI calculator works with all frequencies
- [ ] Calculations match expected formula: A = P(1 + r/n)^(nt)
- [ ] All input fields validate correctly
- [ ] Error messages display for invalid inputs

### User Experience
- [ ] Tab order is logical (Principal → Rate → Frequency → Years)
- [ ] Enter key triggers calculation
- [ ] Clear button resets all fields
- [ ] Results format with proper currency symbols
- [ ] Decimal places display correctly (2 for money, up to 4 for rates)

### Edge Cases
- [ ] Zero interest rate calculates correctly (returns principal)
- [ ] Maximum values (100 years, $1B principal) work
- [ ] Decimal years (e.g., 2.5) calculate correctly
- [ ] Very small principals (e.g., $0.01) work

### Performance
- [ ] Calculation completes in < 100ms
- [ ] GUI remains responsive during calculation
- [ ] History updates don't cause lag

## Common Issues

### Issue: tkinter not found
**Solution**: Reinstall Python with tkinter support
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# macOS (tkinter included by default)
# Windows (tkinter included by default)
```

### Issue: Import errors
**Solution**: Ensure you're in the project root directory
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### Issue: Tests failing
**Solution**: Check Python version
```bash
python --version  # Should be 3.8+
```

## Development Commands

### Run with logging
```bash
python src/main.py --log-level DEBUG
```

### Run tests with coverage
```bash
pytest tests/ --cov=src --cov-report=html
```

### Format code
```bash
black src/ tests/
```

### Type checking
```bash
mypy src/
```

## Support
For issues or questions, please refer to the documentation in `/docs` or create an issue in the repository.