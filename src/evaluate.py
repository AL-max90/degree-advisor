"""Compare A* with the baseline on several student cases."""
import time

from baseline import greedy
from rules import load_courses
from search import astar

CASES = {
    "New student": set(),
    "Failed Programming": {"EN101", "MT101"},
    "Passed first year": {"EN101", "MT101", "CS101", "CS102"},
}

courses = load_courses()
print("| Case | Max credits | A* | Baseline | States | A* ms |")
print("|---|---|---|---|---|---|")
for name, passed in CASES.items():
    for limit in (6, 9):
        start = time.perf_counter()
        plan, explored = astar(courses, passed, limit)
        ms = (time.perf_counter() - start) * 1000
        base = greedy(courses, passed, limit)
        print(f"| {name} | {limit} | {len(plan)} | {len(base)} | {explored} | {ms:.1f} |")
