"""Baseline: each semester, take eligible courses in the listed order."""
from csp import fits
from rules import SEASONS, eligible


def greedy(courses, passed, max_credits, first="Fall"):
    done, plan = set(passed), []
    if any(courses[c]["credits"] > max_credits for c in courses if c not in done):
        return None
    while any(c not in done for c in courses):
        season = SEASONS[(len(plan) + SEASONS.index(first)) % 2]
        term = []
        for code in eligible(courses, done, season):
            if fits(courses, term, code, max_credits):
                term.append(code)
        plan.append(term)
        done |= set(term)
    return plan