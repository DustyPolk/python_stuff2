# Tasks: Compounding Interest Calculator

**Input**: Design documents from `/specs/001-i-want-to/`
**Prerequisites**: plan.md (required), research.md, data-model.md, contracts/

## Execution Flow (main)
```
1. Load plan.md from feature directory
   → If not found: ERROR "No implementation plan found"
   → Extract: tech stack, libraries, structure
2. Load optional design documents:
   → data-model.md: Extract entities → model tasks
   → contracts/: Each file → contract test task
   → research.md: Extract decisions → setup tasks
3. Generate tasks by category:
   → Setup: project init, dependencies, linting
   → Tests: contract tests, integration tests
   → Core: models, services, CLI commands
   → Integration: DB, middleware, logging
   → Polish: unit tests, performance, docs
4. Apply task rules:
   → Different files = mark [P] for parallel
   → Same file = sequential (no [P])
   → Tests before implementation (TDD)
5. Number tasks sequentially (T001, T002...)
6. Generate dependency graph
7. Create parallel execution examples
8. Validate task completeness:
   → All contracts have tests?
   → All entities have models?
   → All endpoints implemented?
9. Return: SUCCESS (tasks ready for execution)
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Path Conventions
- **Single project**: `src/`, `tests/` at repository root
- Paths shown below follow Option 1 structure from plan.md

## Phase 3.1: Setup
- [ ] T001 Create project structure: src/{models,services,cli,lib}, tests/{contract,integration,unit}
- [ ] T002 Initialize Python project with requirements.txt (pytest, pytest-cov, black, mypy)
- [ ] T003 [P] Configure .gitignore for Python, __pycache__, .pytest_cache, .coverage
- [ ] T004 [P] Create setup.py for package installation with entry points

## Phase 3.2: Tests First (TDD) ⚠️ MUST COMPLETE BEFORE 3.3
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**

### Contract Tests (CLI)
- [ ] T005 [P] Contract test for calculate command in tests/contract/test_calculator_cli.py
- [ ] T006 [P] Contract test for validate command in tests/contract/test_validate_cli.py
- [ ] T007 [P] Contract test for --version and --help in tests/contract/test_cli_metadata.py

### Integration Tests (Core Scenarios)
- [ ] T008 [P] Integration test: Basic calculation scenario in tests/integration/test_basic_calculation.py
- [ ] T009 [P] Integration test: GUI calculation workflow in tests/integration/test_gui_calculation.py
- [ ] T010 [P] Integration test: Input validation errors in tests/integration/test_validation_errors.py
- [ ] T011 [P] Integration test: History feature (5 items max) in tests/integration/test_history.py
- [ ] T012 [P] Integration test: Clipboard export in tests/integration/test_clipboard_export.py
- [ ] T013 [P] Integration test: Edge cases (zero rate, max values) in tests/integration/test_edge_cases.py

## Phase 3.3: Core Implementation (ONLY after tests are failing)

### Data Models
- [ ] T014 [P] Create CompoundFrequency enum in src/models/frequency.py
- [ ] T015 [P] Create InvestmentParameters model in src/models/investment.py
- [ ] T016 [P] Create CalculationResult model in src/models/result.py
- [ ] T017 [P] Create CalculationHistory and HistoryEntry in src/models/history.py

### Core Calculator Service
- [ ] T018 Create calculator service with Decimal precision in src/services/calculator.py
- [ ] T019 Implement compound interest formula in src/services/calculator.py
- [ ] T020 Add input validation logic in src/services/validator.py
- [ ] T021 [P] Create formatted output generator in src/services/formatter.py

### CLI Implementation
- [ ] T022 Create main CLI entry point in src/cli/__main__.py
- [ ] T023 Implement calculate command in src/cli/commands/calculate.py
- [ ] T024 Implement validate command in src/cli/commands/validate.py
- [ ] T025 Add argument parsing with validation in src/cli/parser.py
- [ ] T026 [P] Create output formatters (json, human, csv) in src/cli/formatters.py

## Phase 3.4: GUI Implementation

### GUI Components
- [ ] T027 Create main application window in src/gui/app.py
- [ ] T028 Create input fields panel in src/gui/components/input_panel.py
- [ ] T029 Create results display panel in src/gui/components/results_panel.py
- [ ] T030 Create history panel (max 5 items) in src/gui/components/history_panel.py
- [ ] T031 Add dropdown for compound frequency in src/gui/components/frequency_selector.py
- [ ] T032 Implement real-time validation feedback in src/gui/validators.py
- [ ] T033 Add clipboard export button in src/gui/components/export_button.py

### GUI Integration
- [ ] T034 Connect GUI to calculator service in src/gui/controller.py
- [ ] T035 Implement error message display in src/gui/components/error_display.py
- [ ] T036 Add keyboard shortcuts (Enter=calculate, Esc=clear) in src/gui/app.py

## Phase 3.5: Integration & Polish

### Main Entry Point
- [ ] T037 Create src/main.py for GUI launch with logging setup
- [ ] T038 Add command-line arguments for debug mode in src/main.py

### Library Documentation
- [ ] T039 [P] Create llms.txt documentation for calculator_lib
- [ ] T040 [P] Add docstrings to all public methods

### Unit Tests
- [ ] T041 [P] Unit tests for calculator formula in tests/unit/test_calculator_formula.py
- [ ] T042 [P] Unit tests for input validation in tests/unit/test_input_validation.py
- [ ] T043 [P] Unit tests for formatters in tests/unit/test_formatters.py
- [ ] T044 [P] Unit tests for history management in tests/unit/test_history_management.py

### Performance & Quality
- [ ] T045 Performance test: Calculation < 100ms in tests/performance/test_calc_speed.py
- [ ] T046 Run black formatter on all Python files
- [ ] T047 Run mypy type checking and fix issues
- [ ] T048 Execute quickstart.md scenarios for manual verification

## Dependencies
- Setup (T001-T004) must complete first
- All tests (T005-T013) before ANY implementation
- Models (T014-T017) before services (T018-T021)
- Services before CLI (T022-T026)
- Core complete before GUI (T027-T036)
- Everything before polish phase (T037-T048)

## Parallel Execution Examples

### Example 1: Running all contract tests in parallel
```bash
# These can all run simultaneously as they test different commands
Task agent T005 & Task agent T006 & Task agent T007
```

### Example 2: Creating all models in parallel
```bash
# Each model is in a different file, so they can be created simultaneously
Task agent T014 & Task agent T015 & Task agent T016 & Task agent T017
```

### Example 3: Integration tests batch
```bash
# All integration tests can run in parallel after being written
Task agent T008 & Task agent T009 & Task agent T010 & Task agent T011 & Task agent T012 & Task agent T013
```

### Example 4: Final unit tests
```bash
# Unit tests for different components can run in parallel
Task agent T041 & Task agent T042 & Task agent T043 & Task agent T044
```

## Task Summary
- **Total Tasks**: 48
- **Setup Tasks**: 4 (8%)
- **Test Tasks (TDD)**: 9 (19%)
- **Core Implementation**: 13 (27%)
- **GUI Implementation**: 10 (21%)
- **Integration & Polish**: 12 (25%)

## Notes
- Follow TDD strictly: Tests MUST fail before implementation
- Use Decimal for all financial calculations
- Implement session-based history (no persistence)
- USD formatting with 2 decimal places
- Maximum 100 years for time period
- Reject negative principal values
- Support decimal years (e.g., 2.5)