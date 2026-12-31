"""OR-Tools CP-SAT: independent check of one semester's best credit load."""
from itertools import combinations

from ortools.sat.python import cp_model

from csp import clash


def best_credits(courses, options, max_credits):
    model = cp_model.CpModel()
    take = {c: model.new_bool_var(c) for c in options}
    total = sum(courses[c]["credits"] * take[c] for c in options)
    model.add(total <= max_credits)
    for a, b in combinations(options, 2):
        if clash(courses[a], courses[b]):
            model.add(take[a] + take[b] <= 1)
    model.maximize(total)
    solver = cp_model.CpSolver()
    solver.solve(model)
    return int(solver.objective_value)
