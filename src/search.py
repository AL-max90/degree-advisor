"""A* search: plan all remaining semesters in as few semesters as possible."""
import heapq
import math
from itertools import count

from csp import valid_sets
from rules import eligible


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


def astar(courses, passed, max_credits):
    """Return (list of semesters, states explored), or (None, explored)."""
    start = frozenset(passed)
    order = count()  # tie-breaker for the priority queue
    queue = [(heuristic(courses, start, max_credits), next(order), 0, start, [])]
    best = {start: 0}
    explored = 0
    while queue:
        _, _, g, done, plan = heapq.heappop(queue)
        explored += 1
        if all(c in done for c in courses):
            return plan, explored
        for term in valid_sets(courses, eligible(courses, done), max_credits):
            new = done | set(term)
            if g + 1 < best.get(new, math.inf):
                best[new] = g + 1
                f = g + 1 + heuristic(courses, new, max_credits)
                heapq.heappush(queue, (f, next(order), g + 1, new, plan + [term]))
    return None, explored
