"""A* search: plan all remaining semesters in as few semesters as possible."""
import heapq
import math
from itertools import count

from csp import valid_sets
from rules import SEASONS, eligible


def heuristic(courses, passed, max_credits):
    """Never overestimates the number of semesters still needed."""
    left = [c for c in courses if c not in passed]
    if not left:
        return 0
    depth = {}

    def chain(code):
        if code not in depth:
            depth[code] = 1 + max(
                (chain(p) for p in courses[code]["prereq"] if p not in passed),
                default=0)
        return depth[code]

    by_credits = math.ceil(sum(courses[c]["credits"] for c in left) / max_credits)
    return max(by_credits, max(chain(c) for c in left))


def astar(courses, passed, max_credits, first="Fall"):
    """Return (list of semesters, states explored), or (None, explored)."""
    start = frozenset(passed)
    if any(courses[c]["credits"] > max_credits for c in courses if c not in start):
        return None, 0  # a course can never fit
    offset = SEASONS.index(first)
    order = count()  # tie-breaker: prefer deeper plans when f is equal
    queue = [(heuristic(courses, start, max_credits), 0, next(order), start, [])]
    best = {(start, offset): 0}
    explored = 0
    while queue:
        _, neg_g, _, done, plan = heapq.heappop(queue)
        g = -neg_g
        explored += 1
        if all(c in done for c in courses):
            return plan, explored
        season = SEASONS[(g + offset) % 2]
        options = eligible(courses, done, season)
        for term in valid_sets(courses, options, max_credits) or [[]]:
            new = done | set(term)
            key = (new, (g + 1 + offset) % 2)
            if g + 1 < best.get(key, math.inf):
                best[key] = g + 1
                f = g + 1 + heuristic(courses, new, max_credits)
                heapq.heappush(queue, (f, -(g + 1), next(order), new, plan + [term]))
    return None, explored