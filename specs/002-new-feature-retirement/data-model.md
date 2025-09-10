# Data Model: Retirement Planning Calculator

**Date**: 2025-09-10  
**Feature**: Retirement Planning Calculator  
**Phase**: Phase 1 Design

## Core Entities

### RetirementParameters
**Purpose**: Input parameters for retirement calculations

**Fields**:
- `current_age: Decimal` - User's current age in years
- `retirement_age: Decimal` - Target retirement age in years  
- `current_savings: Decimal` - Current retirement savings balance
- `target_annual_income: Decimal` - Desired annual income in retirement
- `expected_return_rate: Decimal` - Expected annual return rate (percentage)
- `inflation_rate: Decimal` - Expected annual inflation rate (percentage)
- `years_to_retirement: Decimal` - Calculated field (retirement_age - current_age)

**Validation Rules**:
- `current_age >= 18 and current_age <= 100`
- `retirement_age >= current_age and retirement_age <= 100`
- `current_savings >= 0`
- `target_annual_income > 0`
- `expected_return_rate >= 0 and expected_return_rate <= 50`
- `inflation_rate >= 0 and inflation_rate <= 20`

**Relationships**: Has multiple `AccountContribution` instances

### AccountContribution  
**Purpose**: Contribution details for different account types

**Fields**:
- `account_type: AccountType` - Type of retirement account
- `monthly_contribution: Decimal` - Planned monthly contribution
- `employer_match_rate: Decimal` - Employer match percentage (0-100)
- `employer_match_limit: Decimal` - Maximum employer match amount per year
- `contribution_limit: Decimal` - Annual contribution limit for account type
- `tax_treatment: TaxTreatment` - Pre-tax or post-tax treatment

**Validation Rules**:
- `monthly_contribution >= 0`
- `employer_match_rate >= 0 and employer_match_rate <= 100`
- `employer_match_limit >= 0`
- `contribution_limit > 0`

**Relationships**: Belongs to `RetirementParameters`

### AccountType (Enum)
**Purpose**: Different retirement account types

**Values**:
- `TRADITIONAL_401K` - Traditional 401(k) account
- `ROTH_401K` - Roth 401(k) account  
- `TRADITIONAL_IRA` - Traditional IRA account
- `ROTH_IRA` - Roth IRA account
- `REGULAR_SAVINGS` - Regular savings account (no tax advantages)

**Default Contribution Limits (2024)**:
- 401K: $23,000 ($30,500 if 50+)
- IRA: $7,000 ($8,000 if 50+)
- SAVINGS: No limit

### TaxTreatment (Enum)
**Purpose**: Tax treatment for contributions and withdrawals

**Values**:
- `PRE_TAX` - Contributions reduce current taxable income, withdrawals taxed
- `POST_TAX` - Contributions made with after-tax dollars, withdrawals tax-free
- `TAXABLE` - No tax advantages, all growth taxed

### SocialSecurityEstimate
**Purpose**: Estimated Social Security benefits

**Fields**:
- `monthly_benefit: Decimal` - Estimated monthly Social Security benefit
- `full_retirement_age: Decimal` - Full retirement age for maximum benefits
- `early_retirement_penalty: Decimal` - Reduction percentage for early retirement
- `delayed_retirement_credit: Decimal` - Increase percentage for delayed retirement
- `estimated_monthly_earnings: Decimal` - Average monthly earnings for calculation

**Validation Rules**:
- `monthly_benefit >= 0`
- `full_retirement_age >= 62 and full_retirement_age <= 70`
- `early_retirement_penalty >= 0 and early_retirement_penalty <= 50`
- `delayed_retirement_credit >= 0 and delayed_retirement_credit <= 50`

### RetirementResult
**Purpose**: Output of retirement calculation

**Fields**:
- `projected_savings: Decimal` - Total projected savings at retirement
- `monthly_savings_needed: Decimal` - Required monthly savings to reach target
- `total_contributions: Decimal` - Total personal contributions over time
- `total_employer_match: Decimal` - Total employer match contributions
- `inflation_adjusted_target: Decimal` - Target income adjusted for inflation
- `retirement_gap: Decimal` - Shortfall or surplus (negative = surplus)
- `social_security_benefit: Decimal` - Estimated monthly Social Security
- `calculation_timestamp: datetime` - When calculation was performed

**Derived Fields**:
- `gap_percentage: Decimal` - Gap as percentage of target income
- `replacement_ratio: Decimal` - Projected income / current income ratio
- `years_of_coverage: Decimal` - How many years projected savings will last

**Methods**:
- `has_shortfall() -> bool` - Whether there's a retirement gap
- `get_monthly_total_income() -> Decimal` - Projected + Social Security income
- `format_summary() -> str` - Human-readable summary

### TaxComparison
**Purpose**: Tax advantage comparison between account types

**Fields**:
- `traditional_net_worth: Decimal` - Net worth using traditional accounts
- `roth_net_worth: Decimal` - Net worth using Roth accounts  
- `tax_savings_traditional: Decimal` - Current tax savings from traditional
- `tax_cost_roth: Decimal` - Current tax cost for Roth contributions
- `retirement_tax_cost: Decimal` - Estimated taxes on traditional withdrawals
- `current_tax_rate: Decimal` - Current marginal tax rate assumption
- `retirement_tax_rate: Decimal` - Retirement tax rate assumption

**Methods**:
- `get_recommended_strategy() -> str` - Recommendation based on comparison
- `get_tax_advantage_summary() -> str` - Summary of tax implications

## State Transitions

### RetirementParameters Lifecycle
1. **Created** → Validation applied to all fields
2. **Validated** → Can be used for calculations  
3. **Modified** → Re-validation required

### Calculation Flow
1. `RetirementParameters` + `AccountContribution[]` → `RetirementCalculator.calculate()`
2. Intermediate calculations for each account type
3. Aggregate results into `RetirementResult`
4. Generate `SocialSecurityEstimate` if requested
5. Create `TaxComparison` if multiple account types present

## Data Validation

### Cross-field Validation
- Total monthly contributions cannot exceed reasonable percentage of implied income
- Employer match cannot exceed contribution amount
- Account contribution limits enforced by account type and age

### Business Rules
- Retirement age must be greater than current age
- Social Security benefits cannot start before age 62
- 401k contributions over limit trigger excess contribution warnings
- IRA income limits may restrict contribution eligibility (simplified for MVP)

## Error Handling

### Validation Errors
- `InvalidAgeError` - Age parameters outside valid range
- `InvalidContributionError` - Contribution amounts invalid
- `AccountLimitExceededError` - Contributions exceed account limits
- `InconsistentParametersError` - Related fields don't align

### Calculation Errors  
- `InsufficientDataError` - Missing required parameters
- `CalculationOverflowError` - Calculations exceed precision limits
- `NegativeResultError` - Impossible calculation results

---

**Phase 1 Data Model Status**: ✅ COMPLETE  
**Ready for Contracts Generation**: ✅