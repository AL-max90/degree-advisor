"""Baseline: each semester, take eligible courses in the listed order."""
from csp import fits
from rules import eligible


def greedy(courses, passed, max_credits):
    done, plan = set(passed), []
    while any(c not in done for c in courses):
        term = []
        for code in eligible(courses, done):
            if fits(courses, term, code, max_credits):
                term.append(code)
        if not term:
            return None
        plan.append(term)
        done |= set(term)
    return plan
