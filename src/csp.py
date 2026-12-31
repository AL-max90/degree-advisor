"""CSP: choose courses with no time clash and within the credit limit."""


def clash(a, b):
    return (a["day"], a["time"]) == (b["day"], b["time"])


def fits(courses, chosen, code, max_credits):
    total = sum(courses[c]["credits"] for c in chosen) + courses[code]["credits"]
    return total <= max_credits and not any(
        clash(courses[code], courses[c]) for c in chosen)


def valid_sets(courses, options, max_credits):
    """Backtracking: return every valid set that cannot take one more course."""
    results = []

    def backtrack(start, chosen):
        for i in range(start, len(options)):
            if fits(courses, chosen, options[i], max_credits):
                backtrack(i + 1, chosen + [options[i]])
        if chosen and not any(
                c not in chosen and fits(courses, chosen, c, max_credits)
                for c in options):
            results.append(chosen)

    backtrack(0, [])
    return results
