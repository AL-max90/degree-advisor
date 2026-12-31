# Flow and architecture
```mermaid
flowchart TD
  A[courses.csv] --> B[rules.py: load, check, eligibility]
  U[Student input] --> M[main.py: agent]
  B --> M
  M --> S[search.py: A*] --> C[csp.py: valid semesters]
  M --> G[baseline.py] --> C
  M --> O[solver_check.py: OR-Tools]
  M --> R[Plans and explanations]
```
## Course concept map
| Concept | File |
|---|---|
| Agents / PEAS | main.py |
| Logic and rules | rules.py |
| CSP | csp.py |
| Informed search (A*) | search.py |

## PEAS
- Performance: fewest semesters, no clashes, limits respected.
- Environment: course list and student record (static, fully observed, deterministic).
- Actuators: printed advice and plan.
- Sensors: typed passed courses and credit limit.
