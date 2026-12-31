# Flow
1. `rules.py` loads `data/courses.csv` and checks prerequisites.
2. `main.py` takes the student's input.
3. `rules.py` finds eligible courses for the season.
4. `csp.py` builds valid course sets for one semester.
5. `search.py` uses A* to find the full plan.
6. `main.py` shows the plan.

`evaluate.py` compares A* with `baseline.py`.

## Agent description (PEAS)
- **Performance:** fewest semesters, with prerequisites, offerings, credit limit and class times respected.
- **Environment:** the courses in the CSV and the student's record. It is fully observable, deterministic, sequential, static, discrete and single-agent.
- **Actuators:** the text output showing the semester plan.
- **Sensors:** keyboard input (passed courses, credit limit, next season) and the CSV file.