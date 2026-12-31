# Decisions
- **A* search:** plans in as few semesters as possible. Alternative: greedy, which is simpler but may need more semesters. Trade-off: A* explores more states.
- **Heuristic:** the larger of the credit bound and the longest prerequisite chain. Neither overestimates.
- **CSP rules:** each semester must meet the credit limit and have no time clash.
- **CSV data:** easy to edit, but less robust than a database.
- **NetworkX:** used to detect circular prerequisites.
- **OR-Tools:** used to cross-check the one-semester credit load.