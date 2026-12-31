"""Compare A* with the baseline on several student cases."""
import time

from baseline import greedy
from rules import load_courses
from search import astar

FIRST_YEAR = {"EN101", "MT101", "CS101", "PH101", "IS101", "PK101",
              "CS102", "MT102", "MT103", "EN102", "EE101"}
CASES = {
    "New student": set(),
    "Failed Programming": {"EN101", "MT101", "PH101", "IS101", "PK101"},
    "Passed first year": FIRST_YEAR,
}

courses = load_courses()
print("| Case | Start | Max credits | A* | Baseline | States | A* ms |")
print("|---|---|---|---|---|---|---|")
for name, passed in CASES.items():
    for season in ("Fall", "Spring"):
        for limit in (9, 12, 15):
            start = time.perf_counter()
            plan, explored = astar(courses, passed, limit, season)
            ms = (time.perf_counter() - start) * 1000
            base = greedy(courses, passed, limit, season)
            print(f"| {name} | {season} | {limit} | {len(plan)} | {len(base)} | {explored} | {ms:.1f} |")