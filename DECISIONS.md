# Decisions
| Decision | Why | Alternative / trade-off |
|---|---|---|
| CLI | Simple to demo | GUI: more work |
| CSV data | Easy to edit | Database: unnecessary at this size |
| Own backtracking CSP | Explainable | OR-Tools only used as a cross-check |
| A* with admissible heuristic | Fewest semesters | Greedy: simpler but can be longer |
| Only maximal course sets | Smaller search; taking more never delays graduation here | Does not balance workload |
