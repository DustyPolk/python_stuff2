# Data Model: Compounding Interest Calculator

## Core Entities

### 1. InvestmentParameters
**Purpose**: Input parameters for compound interest calculation
**Fields**:
- `principal`: Decimal (required, positive, max: 1,000,000,000)
- `annual_rate`: Decimal (required, 0-100, represents percentage)
- `compound_frequency`: Enum (required)
  - Values: ANNUALLY, SEMI_ANNUALLY, QUARTERLY, MONTHLY, DAILY
  - Numeric mapping: 1, 2, 4, 12, 365
- `time_period`: Decimal (required, positive, max: 100, in years)

**Validation Rules**:
- principal > 0 and principal <= 1,000,000,000
- annual_rate >= 0 and annual_rate <= 100
- time_period > 0 and time_period <= 100
- All numeric fields support up to 2 decimal places

### 2. CalculationResult
**Purpose**: Output from compound interest calculation
**Fields**:
- `final_amount`: Decimal (calculated)
- `total_interest`: Decimal (calculated)
- `effective_rate`: Decimal (calculated, annual)
- `calculation_timestamp`: DateTime (auto-generated)

**Derived Values**:
- final_amount = principal * (1 + rate/n)^(n*t)
- total_interest = final_amount - principal
- effective_rate = (1 + rate/n)^n - 1

### 3. CalculationHistory
**Purpose**: Session-based history of calculations
**Fields**:
- `entries`: List[HistoryEntry] (max 5 items)
- `session_start`: DateTime

### 4. HistoryEntry
**Purpose**: Single calculation record in history
**Fields**:
- `parameters`: InvestmentParameters
- `result`: CalculationResult
- `entry_id`: Integer (auto-increment within session)

## State Transitions

### Calculator States
```
IDLE → INPUT_ACTIVE → CALCULATING → RESULT_DISPLAYED → IDLE
         ↓                              ↓
     VALIDATION_ERROR              HISTORY_UPDATED
```

### State Descriptions
- **IDLE**: Initial state, all fields empty
- **INPUT_ACTIVE**: User entering values
- **VALIDATION_ERROR**: Invalid input detected
- **CALCULATING**: Processing calculation
- **RESULT_DISPLAYED**: Showing results
- **HISTORY_UPDATED**: Result added to history

## Data Constraints

### Input Constraints
- All monetary values use 2 decimal places
- Rates support up to 4 decimal places (e.g., 5.125%)
- Time periods support 2 decimal places (e.g., 2.5 years)

### Output Constraints
- Results rounded to 2 decimal places for display
- Internal calculations use full precision
- History limited to 5 most recent calculations

## Relationships

```
InvestmentParameters --calculates--> CalculationResult
           |                              |
           └──────────stored in──────────┘
                        ↓
                  HistoryEntry
                        ↓
                 CalculationHistory
```

## Serialization Formats

### CLI Input Format
```json
{
  "principal": 1000.00,
  "rate": 5.0,
  "frequency": "monthly",
  "years": 10
}
```

### CLI Output Format
```json
{
  "final_amount": 1647.01,
  "interest_earned": 647.01,
  "effective_rate": 5.116,
  "calculation_date": "2025-09-10T10:30:00Z"
}
```

### Clipboard Export Format
```
Compound Interest Calculation
=============================
Principal: $1,000.00
Annual Rate: 5.00%
Compounding: Monthly
Time Period: 10 years

Results:
Final Amount: $1,647.01
Interest Earned: $647.01
Effective Annual Rate: 5.12%
```

## Validation Messages

### Field-Specific Errors
- `principal`: "Amount must be positive and less than $1 billion"
- `annual_rate`: "Rate must be between 0% and 100%"
- `compound_frequency`: "Please select a compounding frequency"
- `time_period`: "Time period must be between 0 and 100 years"

### Format Errors
- "Please enter a valid number"
- "Value cannot have more than 2 decimal places"

## Type Definitions (Python)

```python
from decimal import Decimal
from enum import Enum
from datetime import datetime
from typing import List, Optional
from dataclasses import dataclass

class CompoundFrequency(Enum):
    ANNUALLY = 1
    SEMI_ANNUALLY = 2
    QUARTERLY = 4
    MONTHLY = 12
    DAILY = 365

@dataclass
class InvestmentParameters:
    principal: Decimal
    annual_rate: Decimal
    compound_frequency: CompoundFrequency
    time_period: Decimal

@dataclass
class CalculationResult:
    final_amount: Decimal
    total_interest: Decimal
    effective_rate: Decimal
    calculation_timestamp: datetime

@dataclass
class HistoryEntry:
    parameters: InvestmentParameters
    result: CalculationResult
    entry_id: int

@dataclass
class CalculationHistory:
    entries: List[HistoryEntry]
    session_start: datetime
    
    def add_entry(self, entry: HistoryEntry) -> None:
        """Add entry and maintain max 5 items"""
        self.entries.append(entry)
        if len(self.entries) > 5:
            self.entries.pop(0)
```