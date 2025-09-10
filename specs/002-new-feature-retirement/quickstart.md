# Retirement Calculator Quickstart Guide

**Feature**: Retirement Planning Calculator  
**Date**: 2025-09-10  
**Purpose**: Validate feature implementation through user scenarios

## Overview

This quickstart guide provides step-by-step validation scenarios to ensure the retirement calculator feature works correctly for end users. Each scenario corresponds to acceptance criteria from the feature specification.

## Prerequisites

- Python 3.11+ installed
- All project dependencies installed (`pip install -r requirements.txt`)
- Calculator application built and ready to run

## Scenario 1: Basic Retirement Calculation
**Goal**: 30-year-old with $25,000 wants to retire at 65 with $1M

### CLI Test
```bash
# Execute command
python -m src.lib.calculator_lib retirement \
  --current-age 30 \
  --retirement-age 65 \
  --current-savings 25000 \
  --target-income 80000 \
  --return-rate 7.0 \
  --inflation-rate 3.0

# Expected output (approximately):
# Monthly savings needed: $1,200-1,500
# Projected savings: $800,000-1,200,000
# Retirement gap: [calculated shortfall/surplus]
```

### GUI Test  
1. Launch application: `python src/main.py`
2. Click "Retirement" tab
3. Enter values:
   - Current Age: 30
   - Retirement Age: 65  
   - Current Savings: $25,000
   - Target Annual Income: $80,000
   - Return Rate: 7.0%
   - Inflation Rate: 3.0%
4. Click "Calculate"
5. Verify results match CLI output
6. Click "Export to Clipboard"
7. Verify clipboard contains formatted results

**Success Criteria**: 
- ✅ Calculation completes without errors
- ✅ Monthly savings amount is reasonable ($1,000-2,000 range)
- ✅ Results consistent between CLI and GUI
- ✅ Export functionality works

## Scenario 2: Employer 401(k) Match Calculation
**Goal**: Include employer match in retirement projections

### CLI Test
```bash
python -m src.lib.calculator_lib retirement \
  --current-age 35 \
  --retirement-age 65 \
  --current-savings 50000 \
  --target-income 100000 \
  --return-rate 8.0 \
  --employer-match 50 \
  --employer-match-limit 5000

# Expected output:
# Total employer match: [significant amount over 30 years]
# Monthly savings needed: [reduced due to employer match]
```

### GUI Test
1. Use GUI with same parameters
2. Verify employer match fields are available
3. Verify employer match amount is calculated and displayed
4. Verify required monthly savings is reduced compared to no match

**Success Criteria**:
- ✅ Employer match calculations reduce required personal savings
- ✅ Total employer match amount is reasonable
- ✅ GUI provides clear employer match input fields

## Scenario 3: Inflation Adjustment
**Goal**: Verify inflation properly adjusts future purchasing power

### Test with Different Inflation Rates
```bash
# Test 1: No inflation
python -m src.lib.calculator_lib retirement \
  --current-age 40 --retirement-age 65 --current-savings 100000 \
  --target-income 75000 --inflation-rate 0.0

# Test 2: High inflation  
python -m src.lib.calculator_lib retirement \
  --current-age 40 --retirement-age 65 --current-savings 100000 \
  --target-income 75000 --inflation-rate 5.0

# Expected: High inflation scenario requires much more savings
```

**Success Criteria**:
- ✅ Higher inflation rates increase required savings
- ✅ Inflation-adjusted target amount is displayed
- ✅ Real vs nominal values are clear to user

## Scenario 4: Social Security Integration
**Goal**: Verify Social Security estimates reduce retirement gap

### CLI Test
```bash
# With Social Security
python -m src.lib.calculator_lib retirement \
  --current-age 45 --retirement-age 67 --current-savings 200000 \
  --target-income 90000 --social-security

# Without Social Security (if flag supported)
python -m src.lib.calculator_lib retirement \
  --current-age 45 --retirement-age 67 --current-savings 200000 \
  --target-income 90000 --no-social-security

# Expected: Social Security reduces required personal savings
```

**Success Criteria**:
- ✅ Social Security estimate is reasonable ($1,000-3,000/month)
- ✅ Social Security reduces retirement gap
- ✅ Early retirement (before 67) shows reduced benefits

## Scenario 5: Multiple Output Formats
**Goal**: Verify all output formats work correctly

### CLI Format Tests
```bash
# Text format (default)
python -m src.lib.calculator_lib retirement \
  --current-age 30 --retirement-age 65 --current-savings 25000 \
  --target-income 80000 --format text

# JSON format  
python -m src.lib.calculator_lib retirement \
  --current-age 30 --retirement-age 65 --current-savings 25000 \
  --target-income 80000 --format json

# CSV format
python -m src.lib.calculator_lib retirement \
  --current-age 30 --retirement-age 65 --current-savings 25000 \
  --target-income 80000 --format csv
```

**Success Criteria**:
- ✅ Text format is human-readable
- ✅ JSON format is valid and parseable  
- ✅ CSV format has proper headers and is importable to Excel

## Scenario 6: Edge Cases and Error Handling
**Goal**: Verify system handles invalid inputs gracefully

### Invalid Input Tests
```bash
# Invalid age
python -m src.lib.calculator_lib retirement \
  --current-age 15 --retirement-age 65 --current-savings 0 --target-income 50000
# Expected: Error about minimum age

# Retirement age before current age
python -m src.lib.calculator_lib retirement \
  --current-age 65 --retirement-age 55 --current-savings 100000 --target-income 50000  
# Expected: Error about retirement age

# Negative savings
python -m src.lib.calculator_lib retirement \
  --current-age 30 --retirement-age 65 --current-savings -5000 --target-income 50000
# Expected: Error about negative savings

# Missing required argument
python -m src.lib.calculator_lib retirement --current-age 30
# Expected: Error about missing required arguments
```

**Success Criteria**:
- ✅ Clear error messages for invalid inputs
- ✅ Appropriate exit codes (1 for invalid arguments)
- ✅ No crashes or stack traces shown to user

## Scenario 7: GUI Integration
**Goal**: Verify retirement tab integrates properly with existing application

### GUI Integration Tests
1. Launch application: `python src/main.py`
2. Verify "Retirement" tab appears alongside Investment and Loan tabs
3. Switch between tabs - verify no data cross-contamination
4. Perform calculation in each tab - verify independent operation
5. Test Clear button in retirement tab
6. Test Export button in retirement tab
7. Check status bar updates during retirement calculations

**Success Criteria**:
- ✅ Retirement tab appears and functions correctly
- ✅ Tab switching works smoothly
- ✅ Clear button resets all retirement fields
- ✅ Export matches format of other calculators
- ✅ Status bar shows appropriate messages

## Performance Validation

### Response Time Tests
```bash
# Time complex calculations
time python -m src.lib.calculator_lib retirement \
  --current-age 25 --retirement-age 65 --current-savings 0 \
  --target-income 150000 --return-rate 12.0

# Expected: <1 second response time
```

**Success Criteria**:
- ✅ CLI calculations complete in <1 second
- ✅ GUI calculations show results in <100ms  
- ✅ No noticeable lag in GUI during input

## Integration Validation

### Compatibility with Existing Features
1. Run investment calculator after retirement calculator
2. Run loan calculator after retirement calculator  
3. Verify no interference between features
4. Test clipboard export from multiple calculators
5. Verify consistent number formatting across all calculators

**Success Criteria**:
- ✅ All existing features continue to work
- ✅ No memory leaks or resource issues
- ✅ Consistent user experience across features

## Final Validation Checklist

**Core Functionality**:
- [ ] Basic retirement calculations are accurate
- [ ] Employer match calculations work correctly
- [ ] Inflation adjustments are applied properly
- [ ] Social Security estimates are reasonable
- [ ] Multiple account type support (if implemented)

**User Interface**:
- [ ] CLI command works with all required arguments
- [ ] CLI supports all output formats (text, json, csv)
- [ ] GUI retirement tab functions properly
- [ ] Export to clipboard works from GUI
- [ ] Error messages are user-friendly

**Integration**:
- [ ] Feature integrates with existing application
- [ ] No regression in existing features
- [ ] Consistent styling and behavior
- [ ] Performance meets requirements

**Edge Cases**:
- [ ] Input validation prevents invalid calculations
- [ ] Error handling is robust and user-friendly
- [ ] Extreme values are handled gracefully
- [ ] Boundary conditions work correctly

---

## Troubleshooting Common Issues

**"Module not found" errors**: Ensure PYTHONPATH includes src directory
**Calculation seems wrong**: Verify Decimal precision is maintained throughout
**GUI not launching**: Check tkinter installation and display availability  
**CLI arguments not recognized**: Verify subcommand is properly registered

---

**Quickstart Status**: ✅ COMPLETE  
**Ready for Implementation Testing**: ✅