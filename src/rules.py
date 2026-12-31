"""Logic rules: which courses may a student take?"""
import csv
from pathlib import Path

import networkx as nx

DATA = Path(__file__).resolve().parent.parent / "data" / "courses.csv"
SEASONS = ("Fall", "Spring")


def load_courses(path=DATA):
    courses = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row["credits"] = int(row["credits"])
            row["prereq"] = [p for p in row["prereq"].split(";") if p]
            courses[row["code"]] = row
    check_courses(courses)
    return courses


def prereq_graph(courses):
    graph = nx.DiGraph()
    graph.add_nodes_from(courses)
    for code, course in courses.items():
        for p in course["prereq"]:
            graph.add_edge(p, code)
    return graph


def check_courses(courses):
    """Consistency check: no unknown or circular prerequisites."""
    for course in courses.values():
        for p in course["prereq"]:
            if p not in courses:
                raise ValueError(f"Unknown prerequisite: {p}")
    if not nx.is_directed_acyclic_graph(prereq_graph(courses)):
        raise ValueError("Circular prerequisites found")


def missing(courses, code, passed):
    return [p for p in courses[code]["prereq"] if p not in passed]


def eligible(courses, passed, season=None):
    """RULE: not passed, prerequisites passed, and offered this season."""
    return [c for c in courses
            if c not in passed and not missing(courses, c, passed)
            and (season is None or courses[c].get("offered") in (None, "", season))]