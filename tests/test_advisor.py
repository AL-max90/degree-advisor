import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from baseline import greedy
from csp import clash, valid_sets
from rules import SEASONS, check_courses, eligible, load_courses, missing
from search import astar
from solver_check import best_credits

C = load_courses()


def test_new_student_rules():
    assert eligible(C, set(), "Fall") == [
        "EN101", "MT101", "CS101", "PH101", "IS101", "PK101"]


def test_offering_rule():
    passed = {"MT101", "MT103"}
    assert "CS305" in eligible(C, passed, "Spring")
    assert "CS305" not in eligible(C, passed, "Fall")


def test_plan_is_valid():
    plan, _ = astar(C, set(), 15, "Fall")
    done = set()
    for i, term in enumerate(plan):
        assert sum(C[c]["credits"] for c in term) <= 15
        for c in term:
            assert not missing(C, c, done)
            assert C[c]["offered"] in ("", SEASONS[i % 2])
            assert not any(clash(C[c], C[d]) for d in term if d != c)
        done |= set(term)
    assert done == set(C)


def test_astar_not_worse_than_baseline():
    for limit in (12, 15, 18):
        assert len(astar(C, set(), limit)[0]) <= len(greedy(C, set(), limit))


def test_limit_too_small():
    assert astar(C, set(), 2)[0] is None
    assert greedy(C, set(), 2) is None


def test_ortools_agrees_with_backtracking():
    options = eligible(C, set(), "Fall")
    mine = max(sum(C[c]["credits"] for c in t) for t in valid_sets(C, options, 9))
    assert best_credits(C, options, 9) == mine


def test_cycle_rejected():
    with pytest.raises(ValueError):
        check_courses({"A": {"prereq": ["B"]}, "B": {"prereq": ["A"]}})