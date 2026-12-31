# Degree Advisor

## Problem
Students find it hard to plan courses around prerequisites, credit limits, class times and semester offerings. This tool plans the remaining semesters.

## Features
- Checks for unknown and circular prerequisites
- Handles Fall and Spring course offerings
- Limits credits and avoids time clashes
- Plans semesters with A* and compares with a greedy baseline

## AI topics
- Logic and rules: `src/rules.py`
- Constraint satisfaction: `src/csp.py`
- Informed search (A*): `src/search.py`

## Tech stack
Python, NetworkX, OR-Tools, pytest

## Install and run
```
python -m pip install -r requirements.txt
python src/main.py
python src/evaluate.py
python -m pytest
```

## Tools explored
- NetworkX: checks for circular prerequisites. Limitation: it does not plan semesters.
- OR-Tools: checks the best credit load for one semester. Limitation: it is not used for the full plan.