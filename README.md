# Degree Advisor
Students struggle to choose courses because of prerequisites, credit limits and clashes. This CLI lists eligible courses and plans the remaining semesters.

Stack: Python, NetworkX, OR-Tools, pytest.

## Setup (Windows)
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python src/main.py
    python -m pytest
    python src/evaluate.py

## Tools explored
- NetworkX: checks for circular prerequisites. Limitation: it does not plan semesters.
- OR-Tools: checks the best credit load for one semester. Limitation: it is not used for the full plan.