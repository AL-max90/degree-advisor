"""Degree Advisor agent: perceive (input), decide (rules, CSP, A*), act (advise)."""
from baseline import greedy
from rules import SEASONS, eligible, load_courses, missing
from search import astar
from solver_check import best_credits


def show(courses, plan):
    if plan is None:
        print("  No plan possible with this credit limit.")
        return
    for i, term in enumerate(plan, 1):
        names = ", ".join(f"{c} {courses[c]['name']}" for c in term) or "no course offered"
        print(f"  Semester {i}: {names}")


def main():
    courses = load_courses()
    for code, c in courses.items():
        print(f"{code}  {c['name']} ({c['day']} {c['time']})")
    text = input("\nPassed course codes (comma separated, or Enter for none): ")
    passed = {p.strip().upper() for p in text.split(",") if p.strip()}
    if passed - set(courses):
        print("Unknown codes:", ", ".join(sorted(passed - set(courses))))
        return
    for p in sorted(passed):
        if missing(courses, p, passed):
            print(f"Warning: {p} is passed but its prerequisite is not listed.")
    try:
        limit = int(input("Maximum credits per semester: "))
    except ValueError:
        print("Please enter a number.")
        return

    season = input("Next semester (Fall/Spring): ").strip().title()
    if season not in SEASONS:
        print("Please type Fall or Spring.")
        return

    now = eligible(courses, passed, season)
    print("\nEligible now:", ", ".join(now) or "none")
    for c in courses:
        if c not in passed and missing(courses, c, passed):
            print(f"  {c} blocked: needs {', '.join(missing(courses, c, passed))}")
    print("Best possible credits this semester (OR-Tools):",
          best_credits(courses, now, limit))

    plan, explored = astar(courses, passed, limit, season)
    base = greedy(courses, passed, limit, season)
    print(f"\nA* plan ({explored} states explored):")
    show(courses, plan)
    print("\nBaseline plan:")
    show(courses, base)
    if plan is not None and base is not None:
        print(f"\nSemesters: A* = {len(plan)}, baseline = {len(base)}")


if __name__ == "__main__":
    main()