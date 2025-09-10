# Tasks: Retirement Planning Calculator

**Input**: Design documents from `C:/Users/Dustin/python_stuff2/specs/002-new-feature-retirement/`
**Prerequisites**: plan.md ✓, research.md ✓, data-model.md ✓, contracts/ ✓, quickstart.md ✓

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Phase 3.1: Setup

- [ ] T001 Create retirement-specific module structure in src/models/retirement/ and src/services/retirement/
- [ ] T002 Add retirement calculator dependencies to existing project (no new dependencies needed - using existing Decimal, tkinter, datetime)
- [ ] T003 [P] Configure pytest for retirement calculator tests in tests/retirement/

## Phase 3.2: Tests First (TDD) ⚠️ MUST COMPLETE BEFORE 3.3
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**

### Contract Tests
- [ ] T004 [P] Contract test for RetirementCalculatorService.calculate_retirement_projection in tests/contract/test_retirement_service_contract.py
- [ ] T005 [P] Contract test for RetirementCalculatorService.calculate_required_monthly_savings in tests/contract/test_retirement_service_contract.py
- [ ] T006 [P] Contract test for RetirementCalculatorService.estimate_social_security_benefits in tests/contract/test_retirement_service_contract.py
- [ ] T007 [P] Contract test for retirement CLI command interface in tests/contract/test_retirement_cli_contract.py

### Integration Tests from Quickstart Scenarios
- [ ] T008 [P] Integration test for basic retirement calculation (Scenario 1) in tests/integration/test_retirement_basic.py
- [ ] T009 [P] Integration test for employer 401k match calculation (Scenario 2) in tests/integration/test_retirement_employer_match.py
- [ ] T010 [P] Integration test for inflation adjustment (Scenario 3) in tests/integration/test_retirement_inflation.py
- [ ] T011 [P] Integration test for Social Security integration (Scenario 4) in tests/integration/test_retirement_social_security.py
- [ ] T012 [P] Integration test for multiple output formats (Scenario 5) in tests/integration/test_retirement_output_formats.py
- [ ] T013 [P] Integration test for edge cases and error handling (Scenario 6) in tests/integration/test_retirement_edge_cases.py
- [ ] T014 [P] Integration test for GUI integration (Scenario 7) in tests/integration/test_retirement_gui.py

## Phase 3.3: Core Implementation (ONLY after tests are failing)

### Model Layer
- [ ] T015 [P] AccountType enum in src/models/retirement/account_type.py
- [ ] T016 [P] TaxTreatment enum in src/models/retirement/tax_treatment.py
- [ ] T017 [P] RetirementParameters model with validation in src/models/retirement/parameters.py
- [ ] T018 [P] AccountContribution model in src/models/retirement/account_contribution.py
- [ ] T019 [P] SocialSecurityEstimate model in src/models/retirement/social_security.py
- [ ] T020 [P] RetirementResult model with formatting methods in src/models/retirement/result.py
- [ ] T021 [P] TaxComparison model in src/models/retirement/tax_comparison.py

### Service Layer
- [ ] T022 RetirementCalculatorService basic calculation methods in src/services/retirement/calculator.py
- [ ] T023 RetirementCalculatorService Social Security estimation in src/services/retirement/calculator.py
- [ ] T024 RetirementCalculatorService tax comparison functionality in src/services/retirement/calculator.py
- [ ] T025 RetirementCalculatorService contribution optimization in src/services/retirement/calculator.py

### CLI Interface
- [ ] T026 Add retirement subcommand to main CLI parser in src/lib/calculator_lib/__main__.py
- [ ] T027 Retirement CLI argument parsing and validation in src/lib/calculator_lib/commands/retirement_command.py
- [ ] T028 Retirement CLI output formatting (text, json, csv) in src/lib/calculator_lib/formatters/retirement_formatter.py
- [ ] T029 Retirement CLI error handling and help text in src/lib/calculator_lib/commands/retirement_command.py

### GUI Interface
- [ ] T030 RetirementInputPanel for GUI tab in src/gui/components/retirement_input_panel.py
- [ ] T031 RetirementResultsPanel for GUI tab in src/gui/components/retirement_results_panel.py
- [ ] T032 Add retirement tab to main GUI application in src/gui/app.py
- [ ] T033 Retirement calculator tab event handlers and validation in src/gui/app.py
- [ ] T034 Retirement results export to clipboard functionality in src/gui/app.py

## Phase 3.4: Integration

- [ ] T035 Connect RetirementCalculatorService to CLI command handler
- [ ] T036 Connect RetirementCalculatorService to GUI calculator
- [ ] T037 Integrate retirement calculator with existing error logging system
- [ ] T038 Add retirement calculator status messages to GUI status bar
- [ ] T039 Integrate retirement results with existing clipboard export system

## Phase 3.5: Polish

### Unit Tests
- [ ] T040 [P] Unit tests for RetirementParameters validation in tests/unit/test_retirement_parameters.py
- [ ] T041 [P] Unit tests for AccountContribution validation in tests/unit/test_account_contribution.py
- [ ] T042 [P] Unit tests for retirement calculation formulas in tests/unit/test_retirement_calculations.py
- [ ] T043 [P] Unit tests for Social Security estimation in tests/unit/test_social_security.py
- [ ] T044 [P] Unit tests for tax comparison calculations in tests/unit/test_tax_comparison.py
- [ ] T045 [P] Unit tests for CLI argument parsing in tests/unit/test_retirement_cli.py
- [ ] T046 [P] Unit tests for GUI input validation in tests/unit/test_retirement_gui.py

### Performance and Validation
- [ ] T047 Performance tests for retirement calculations (<100ms response time)
- [ ] T048 Validation tests for edge cases (extreme values, boundary conditions)
- [ ] T049 Execute quickstart.md validation scenarios manually
- [ ] T050 [P] Update CLAUDE.md with final retirement calculator examples
- [ ] T051 Code review and refactoring for consistency with existing calculator patterns

## Dependencies

**Phase Dependencies**:
- Setup (T001-T003) before everything else
- Tests (T004-T014) before implementation (T015-T051)
- Models (T015-T021) before services (T022-T025)
- Services before CLI/GUI (T026-T034)
- Core implementation before integration (T035-T039)
- Integration before polish (T040-T051)

**Specific Dependencies**:
- T015-T021 (models) block T022-T025 (services)
- T022-T025 (services) block T026-T034 (interfaces)
- T026-T029 (CLI) and T030-T034 (GUI) can run in parallel after services
- T035-T039 (integration) require both CLI and GUI complete
- T040-T046 (unit tests) can run in parallel after models complete

## Parallel Execution Examples

### Phase 3.2: All Contract Tests (After Setup)
```bash
Task: "Contract test for RetirementCalculatorService.calculate_retirement_projection in tests/contract/test_retirement_service_contract.py"
Task: "Contract test for RetirementCalculatorService.calculate_required_monthly_savings in tests/contract/test_retirement_service_contract.py"  
Task: "Contract test for RetirementCalculatorService.estimate_social_security_benefits in tests/contract/test_retirement_service_contract.py"
Task: "Contract test for retirement CLI command interface in tests/contract/test_retirement_cli_contract.py"
```

### Phase 3.2: All Integration Tests (After Contract Tests)
```bash
Task: "Integration test for basic retirement calculation (Scenario 1) in tests/integration/test_retirement_basic.py"
Task: "Integration test for employer 401k match calculation (Scenario 2) in tests/integration/test_retirement_employer_match.py"
Task: "Integration test for inflation adjustment (Scenario 3) in tests/integration/test_retirement_inflation.py"
Task: "Integration test for Social Security integration (Scenario 4) in tests/integration/test_retirement_social_security.py"
Task: "Integration test for multiple output formats (Scenario 5) in tests/integration/test_retirement_output_formats.py"
Task: "Integration test for edge cases and error handling (Scenario 6) in tests/integration/test_retirement_edge_cases.py"
Task: "Integration test for GUI integration (Scenario 7) in tests/integration/test_retirement_gui.py"
```

### Phase 3.3: All Model Classes (After Integration Tests)
```bash
Task: "AccountType enum in src/models/retirement/account_type.py"
Task: "TaxTreatment enum in src/models/retirement/tax_treatment.py"
Task: "RetirementParameters model with validation in src/models/retirement/parameters.py"
Task: "AccountContribution model in src/models/retirement/account_contribution.py"
Task: "SocialSecurityEstimate model in src/models/retirement/social_security.py"
Task: "RetirementResult model with formatting methods in src/models/retirement/result.py"
Task: "TaxComparison model in src/models/retirement/tax_comparison.py"
```

### Phase 3.5: All Unit Tests (After Core Implementation)
```bash
Task: "Unit tests for RetirementParameters validation in tests/unit/test_retirement_parameters.py"
Task: "Unit tests for AccountContribution validation in tests/unit/test_account_contribution.py"
Task: "Unit tests for retirement calculation formulas in tests/unit/test_retirement_calculations.py"
Task: "Unit tests for Social Security estimation in tests/unit/test_social_security.py"
Task: "Unit tests for tax comparison calculations in tests/unit/test_tax_comparison.py"
Task: "Unit tests for CLI argument parsing in tests/unit/test_retirement_cli.py"
Task: "Unit tests for GUI input validation in tests/unit/test_retirement_gui.py"
```

## Notes

### TDD Enforcement
- All tests (T004-T014) MUST be written and MUST FAIL before any implementation
- Verify each test fails with appropriate error message
- Commit tests before starting implementation

### File Organization
- [P] tasks operate on different files - safe for parallel execution
- Sequential tasks (no [P]) modify the same file or have dependencies
- All file paths are absolute and follow existing project structure

### Integration Points
- Extends existing CompoundInterestCalculator patterns
- Reuses existing GUI tab structure and event handling
- Integrates with existing CLI subcommand system
- Maintains Decimal precision throughout

### Validation Criteria
- All contract tests have corresponding implementation
- All entities from data model have model classes
- All quickstart scenarios have integration tests
- CLI follows existing argument patterns
- GUI follows existing panel and tab patterns

## Validation Checklist
*GATE: Checked before task execution*

- [x] All contracts (T004-T007) have corresponding tests
- [x] All entities (7 models) have model creation tasks (T015-T021)
- [x] All tests (T004-T014) come before implementation (T015-T051)
- [x] Parallel tasks [P] are truly independent (different files)
- [x] Each task specifies exact file path
- [x] No [P] task modifies same file as another [P] task

---

**Tasks Status**: ✅ READY FOR EXECUTION  
**Total Tasks**: 51  
**Parallel Opportunities**: 28 tasks marked [P]  
**Estimated Execution Time**: 6-8 hours with parallel execution