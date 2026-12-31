import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from baseline import greedy
from csp import valid_sets
from rules import check_courses, eligible, load_courses
from search import astar
from solver_check import best_credits

C = load_courses()


def test_new_student_rules():
    assert eligible(C, set()) == ["EN101", "MT101", "CS101"]


def test_no_clash_and_limit():
    for term in valid_sets(C, eligible(C, set()), 6):
        assert not {"EN101", "CS101"} <= set(term)
        assert sum(C[c]["credits"] for c in term) <= 6


def test_astar_beats_baseline():
    assert len(astar(C, set(), 6)[0]) == 5
    assert len(greedy(C, set(), 6)) == 6


def test_limit_too_small():
    assert astar(C, set(), 2)[0] is None
    assert greedy(C, set(), 2) is None


def test_ortools_agrees_with_backtracking():
    options = eligible(C, set())
    mine = max(sum(C[c]["credits"] for c in t) for t in valid_sets(C, options, 9))
    assert best_credits(C, options, 9) == mine


def test_cycle_rejected():
    with pytest.raises(ValueError):
        check_courses({"A": {"prereq": ["B"]}, "B": {"prereq": ["A"]}})
