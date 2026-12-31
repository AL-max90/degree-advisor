# AI Usage
## Tools
Claude, for code, debugging and documentation. (Add any other AI tool you used.)

## Representative prompts
- "tell me what's next after test_advisor.py"
- "when I run python -m pytest, it gives me an error" (shared the output)
- "In FLOW.md, I have to write what are actuators and environment"
- - I used Claude for guidance and to generate the first version of the code, tests and documents. I am studying, testing and improving it.


## Challenge
Tests failed with `ValueError: invalid literal for int()` because `courses.csv` had a repeated header line. Replacing the file contents fixed it.

## Validation
Ran `python -m pytest`, `src/main.py` and `src/evaluate.py`, and checked the outputs.

