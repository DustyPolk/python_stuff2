# Research Document: Compounding Interest Calculator

## Overview
This document consolidates research findings and decisions for the compounding interest calculator feature, resolving all NEEDS CLARIFICATION items from the specification.

## Clarification Resolutions

### 1. Negative Principal Values
**Question**: Should negative values for principal amount be rejected or treated as debts?
**Decision**: Reject negative values
**Rationale**: 
- Compound interest calculators typically focus on investment growth (positive values)
- Debt calculations have different contexts (loan calculators)
- Simplifies validation and user experience
**Alternatives considered**: 
- Treating as debt - rejected for scope creep
- Separate debt mode - rejected for simplicity

### 2. Time Period Input Format
**Question**: Should time period be in years only, or years and months?
**Decision**: Years with decimal support (e.g., 2.5 years)
**Rationale**:
- Decimal years provide flexibility (2.5 = 2 years 6 months)
- Simpler UI with single input field
- Common approach in financial calculators
**Alternatives considered**:
- Separate year/month fields - rejected for UI complexity
- Years only - rejected as too limiting

### 3. Currency Format
**Question**: Which currency/locale to use for formatting?
**Decision**: USD format with configurable decimal places
**Rationale**:
- USD is widely understood format ($1,234.56)
- Allow 0-2 decimal places for flexibility
- No currency conversion needed (pure calculation tool)
**Alternatives considered**:
- Locale detection - rejected for complexity
- Multiple currency support - rejected as scope creep

### 4. Calculation History
**Question**: Should calculation history be saved or displayed?
**Decision**: Display last 5 calculations in session (no persistence)
**Rationale**:
- Useful for comparison without complexity
- No file I/O or database needed
- Clears on app restart (privacy benefit)
**Alternatives considered**:
- File persistence - rejected for simplicity
- No history - rejected as less useful

### 5. Export Functionality
**Question**: Should results be exportable or printable?
**Decision**: Copy-to-clipboard functionality only
**Rationale**:
- Simple to implement
- Covers most use cases (paste to documents/spreadsheets)
- No file format decisions needed
**Alternatives considered**:
- PDF export - rejected for complexity
- CSV export - rejected as overkill for single calculations

### 6. Maximum Time Period
**Question**: Should there be a limit on years?
**Decision**: Maximum 100 years
**Rationale**:
- Prevents overflow issues
- Covers all realistic investment scenarios
- Clear validation boundary
**Alternatives considered**:
- No limit - rejected for potential overflow
- 50 years - rejected as potentially limiting

## Technical Decisions

### GUI Framework Details
**Decision**: tkinter with ttk themed widgets
**Rationale**:
- ttk provides modern, native-looking widgets
- Better cross-platform appearance
- Built into Python (no extra dependencies)

### Input Validation Strategy
**Decision**: Real-time validation with visual feedback
**Rationale**:
- Immediate user feedback
- Prevents invalid calculations
- Better UX than error dialogs

### Calculation Precision
**Decision**: Use Python Decimal for calculations
**Rationale**:
- Avoids floating-point precision issues
- Important for financial calculations
- Built into Python standard library

### Error Handling Approach
**Decision**: Inline error messages below input fields
**Rationale**:
- Context-aware error display
- Non-intrusive (no popup dialogs)
- Clear association with problematic input

## Best Practices Research

### Python GUI Testing
- Use `pytest` with `pytest-qt` or similar for GUI testing
- Mock tkinter components for unit tests
- Integration tests with actual GUI creation

### tkinter Application Structure
- Separate business logic from GUI code
- Use MVC pattern (Model-View-Controller)
- Create custom widgets for reusability

### Financial Calculations
- Always use Decimal for money calculations
- Round at display time, not during calculations
- Validate ranges to prevent overflow

## Dependencies Analysis

### Required Python Packages
- **Standard Library Only**:
  - `tkinter` - GUI framework
  - `decimal` - Precise calculations
  - `datetime` - Time period handling
  - `logging` - Structured logging

### Development Dependencies
- `pytest` - Testing framework
- `pytest-cov` - Coverage reporting
- `black` - Code formatting
- `mypy` - Type checking

## Summary
All NEEDS CLARIFICATION items have been resolved with decisions favoring simplicity and user experience. The application will be a straightforward desktop calculator with session-based history, USD formatting, and clipboard export functionality. Implementation will use Python standard library components to minimize dependencies.