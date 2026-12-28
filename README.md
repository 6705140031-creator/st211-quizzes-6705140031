# 192-211 Automated Software Testing

**Student:** Min Thu Kha  
**Student ID:** 6705140031  
**Institution:** Siam University  
**Course:** 192-211 Automated Software Testing

---

## Overview

This repository is a collection of Python exercises and test suites for the 192-211 Automated Software Testing course. It uses **pytest** to practise automated test discovery, assertions, test design, fixtures, parameterization, mocking, and code-coverage analysis.

The examples are organized by lab topic. Each lab folder includes a short README describing its purpose and how to run its exercises. The root-level test runner executes test folders in separate processes so that teaching examples that use common module names (such as `bank.py`) do not interfere with one another.

## Repository Structure

```text
st211-quizzes-6705140031-main/
├── First Homework/                         # Original Roman numeral homework; retained unchanged
│   ├── roman.py
│   └── test_roman.py
│
├── Lab01-TestingFundamentals/              # Lab 01: pytest basics and the first automated tests
│   ├── calculator/
│   │   ├── calculator.py
│   │   └── test_calculator.py
│   ├── test_first_lab.py
│   └── README.md
│
├── Lab02-EffectiveTestCases/               # Lab 02: focused tests, validation, and boundaries
│   ├── bank-and-boundary-values/
│   │   ├── bank.py
│   │   ├── grade.py
│   │   ├── test_bank.py
│   │   ├── test_bank_validation.py
│   │   └── test_grades.py
│   ├── positive-negative-testing/
│   │   ├── validators.py
│   │   ├── test_negativevalidators.py
│   │   └── test_positivevalidators.py
│   └── README.md
│
├── Lab03-Assertions-Organizations/          # Lab 03: assertions and pytest organization
│   ├── assertion-types/
│   │   ├── test_collections.py
│   │   └── test_floats.py
│   ├── custom-markers/
│   │   ├── pytest.ini
│   │   └── test_markers.py
│   ├── organizing-tests-in-classes/
│   │   ├── cart.py
│   │   └── test_cart.py
│   ├── skipping-and-expected-failures/
│   │   ├── test_skips.py
│   │   └── test_xfail.py
│   └── README.md
│
├── Lab04-FixturesAndTestDataManagement/    # Lab 04: fixtures and test resource management
│   ├── factory-fixtures/
│   │   ├── bank.py
│   │   └── test_factory.py
│   ├── fixture-scope/
│   │   └── test_scope.py
│   ├── fixtures/
│   │   ├── bank.py
│   │   └── test_bank.py
│   ├── setup-and-teardown/
│   │   └── test_resources.py
│   ├── sharing-fixtures/
│   │   ├── bank.py
│   │   ├── conftest.py
│   │   └── test_shared_fixture.py
│   └── README.md
│
├── Lab05-Parametrization/                  # Lab 05: parameterized and data-driven tests
│   ├── basic-parametrization/
│   │   ├── discount.py
│   │   ├── mathutils.py
│   │   ├── test_discount.py
│   │   ├── test_factorial.py
│   │   └── test_param.py
│   ├── data-driven-testing/
│   │   ├── logins.csv
│   │   ├── test_cases.json
│   │   ├── test_csv_driven.py
│   │   ├── test_data_driven.py
│   │   └── validate.py
│   ├── multiple-parameters/
│   │   └── test_multi.py
│   ├── parameter-ids-and-readability/
│   │   ├── discount.py
│   │   └── test_param_ids.py
│   ├── parametrized-fixtures/
│   │   └── test_param_fixture.py
│   └── README.md
│
├── Lab06-MockingAndTestDoubles/             # Lab 06: mocks, side effects, and dependency isolation
│   ├── documents/
│   │   ├── Lab_Mock_Objects_Min_Thu_Kha_6705140031.docx
│   │   └── README.md
│   ├── date_utils.py
│   ├── notifications.py
│   ├── payment.py
│   ├── test_date_utils.py
│   ├── test_exercise_01_basic_mock.py
│   ├── test_exercise_02_return_value.py
│   ├── test_exercise_03_side_effect_exception.py
│   ├── test_exercise_04_side_effect_list.py
│   ├── test_exercise_05_side_effect_function.py
│   ├── test_exercise_06_comparison.py
│   ├── test_notifications.py
│   ├── test_payment.py
│   ├── test_verify_calls.py
│   └── README.md
│
├── Code-Coverage/                          # Lab 07: statement and branch coverage
│   ├── .coveragerc
│   ├── access.py
│   ├── shipping.py
│   ├── test_access_complete.py
│   ├── test_access_weak.py
│   ├── test_shipping.py
│   ├── test_shipping_complete.py
│   └── README.md
│
├── quiz-01/                                # Grade-classification and boundary exercise
│   ├── solution.py
│   ├── test_solution.py
│   └── README.md
│
├── .github/workflows/tests.yml             # GitHub Actions test workflow
├── .gitignore
├── pytest.ini                              # Shared pytest settings and marker definitions
├── requirements-dev.txt                    # Development/test dependencies
├── run_labs.py                             # Runs each test folder in isolation
├── COMPARISON_REPORT.md                    # Comparison notes for the two provided ZIP files
└── RECONSTRUCTION_NOTES.md                  # Notes describing the reconstructed lab set
```

## Modules and Lab Summaries

| Module | Directory | Main topics | Lab guide |
|---|---|---|---|
| First Homework | `First Homework/` | Roman numeral conversion and its pytest test suite 
| Lab 01 — Testing Fundamentals | `Lab01-TestingFundamentals/` | pytest discovery, basic assertions, test output, calculator tests, Arrange–Act–Assert (AAA), and exception testing | [Lab 01 README](Lab01-TestingFundamentals/README.md) |
| Lab 02 — Effective Test Cases | `Lab02-EffectiveTestCases/` | Focused tests, test independence, positive and negative tests, descriptive test names, validation, and Boundary Value Analysis (BVA) | [Lab 02 README](Lab02-EffectiveTestCases/README.md) |
| Lab 03 — Assertions and Test Organization | `Lab03-Assertions-Organizations/` | Collection comparisons, `pytest.approx`, test classes, custom markers, selective execution, skip, xfail, and pytest configuration | [Lab 03 README](Lab03-Assertions-Organizations/README.md) |
| Lab 04 — Fixtures and Test Data | `Lab04-FixturesAndTestDataManagement/` | Fixtures, dependency injection, setup and teardown with `yield`, fixture scopes, shared fixtures through `conftest.py`, and factory fixtures | [Lab 04 README](Lab04-FixturesAndTestDataManagement/README.md) |
| Lab 05 — Parametrization | `Lab05-Parametrization/` | `pytest.mark.parametrize`, multiple parameters, custom test IDs, parametrized fixtures, and external CSV/JSON data | [Lab 05 README](Lab05-Parametrization/README.md) |
| Lab 06 — Mocking and Test Doubles | `Lab06-MockingAndTestDoubles/` | `Mock`, `return_value`, `side_effect`, call assertions, dependency injection, and patching external dependencies | [Lab 06 README](Lab06-MockingAndTestDoubles/README.md) |
| Code Coverage | `Code-Coverage/` | Statement coverage, branch coverage, missing-line reports, weak versus complete tests, and coverage configuration | [Coverage README](Code-Coverage/README.md) |
| Quiz 01 | `quiz-01/` | Grade classification and boundary-value test cases | [Quiz 01 README](quiz-01/README.md) |

## Testing Principles Practised

1. **Arrange–Act–Assert (AAA):** prepare the test data, perform one action, and verify the result.
2. **Test independence:** give each test its own state so it can run alone and in any order.
3. **Readable test names:** describe the action, condition, and expected result in the test name.
4. **Positive and negative testing:** check valid inputs as well as invalid inputs and expected exceptions.
5. **Boundary Value Analysis:** test values at, just below, and just above important limits.
6. **Appropriate assertions:** compare collections directly and use `pytest.approx()` for floating-point results.
7. **Fixtures and cleanup:** centralize reusable setup and use teardown to release temporary resources.
8. **Parameterized testing:** reuse test logic across multiple input values and external datasets.
9. **Mocking and test doubles:** replace external or unpredictable dependencies with controlled test objects.
10. **Coverage analysis:** use statement and branch reports to identify untested paths, while remembering that coverage does not prove assertions are correct.

## Requirements and Installation

- Python 3.10 or newer is recommended.
- pytest and coverage dependencies are listed in `requirements-dev.txt`.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

## How to Run the Tests

Run commands from the repository root.

### List all discovered test suites

```bash
python run_labs.py --list
```

### Run all test suites

```bash
python run_labs.py
```

For shorter output:

```bash
python run_labs.py -q
```

The runner starts a separate pytest process for each test directory. This avoids import conflicts between different lab examples that use the same module filename.

### Run one selected exercise folder

Some labs contain several examples that reuse module filenames. Run one exercise folder at a time, or use `run_labs.py` to execute every suite safely.

```bash
python -m pytest "First Homework" -v
python -m pytest Lab01-TestingFundamentals/calculator -v
python -m pytest Lab02-EffectiveTestCases/bank-and-boundary-values -v
python -m pytest Lab03-Assertions-Organizations/assertion-types -v
python -m pytest Lab04-FixturesAndTestDataManagement/fixtures -v
python -m pytest Lab05-Parametrization/basic-parametrization -v
python -m pytest Lab06-MockingAndTestDoubles -v
python -m pytest Code-Coverage -v
python -m pytest quiz-01 -v
```

## Code Coverage

The coverage examples are in `Code-Coverage/`. Run the following commands from that folder:

```bash
python -m coverage run --branch --source=access,shipping -m pytest -q
python -m coverage report -m
python -m coverage html
```

After generating the HTML report, open `htmlcov/index.html` in a browser. The exercises compare tests that execute only part of a decision's behavior with tests that cover the relevant branches. A high coverage percentage is useful, but it does not by itself guarantee that the expected results are checked correctly.

## Continuous Integration

The workflow at `.github/workflows/tests.yml` runs the isolated pytest suites on pushes and pull requests. It also runs the code-coverage checks for the `access` and `shipping` modules.

NOTE: I forgot to upload regularly and I have to research and ask around to recreate most of them. Therefore, I determine these uploads as backup general and only check when I didn't upload directly at teacher asked places in the Line group. Thank you and have a nice day and also sorry for your inconvenient.
