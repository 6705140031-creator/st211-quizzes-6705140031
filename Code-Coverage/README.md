# Lab 07 — Code Coverage and Quality Metrics

**Student:** Min Thu Kha  
**Student ID:** 6705140031

Measure statement and branch coverage, inspect missed lines, and compare a weak test set with complete tests. Remember that coverage measures execution, not the quality of assertions.

Run tests: `python -m pytest -q`  
Measure branch coverage: `python -m coverage run --branch --source=access,shipping -m pytest -q` followed by `python -m coverage report -m`.
