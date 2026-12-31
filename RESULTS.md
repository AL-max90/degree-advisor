# Evaluation
Made-up data, 7 courses. Times vary by machine.

| Case | Max credits | A* | Baseline | States | A* ms |
|---|---|---|---|---|---|
| New student | 6 | 5 | 6 | 6 | 0.2 |
| New student | 9 | 5 | 6 | 6 | 0.1 |
| Failed Programming | 6 | 5 | 5 | 6 | 0.1 |
| Failed Programming | 9 | 5 | 5 | 6 | 0.1 |
| Passed first year | 6 | 3 | 3 | 4 | 0.0 |
| Passed first year | 9 | 3 | 3 | 4 | 0.0 |

## Sample: new student, limit 6
```
EN101  English (Mon 09:00)
MT101  Calculus (Tue 09:00)
CS101  Programming (Mon 09:00)
CS102  OOP (Tue 09:00)
CS201  Data Structures (Mon 11:00)
CS301  Algorithms (Wed 09:00)
CS401  Artificial Intelligence (Thu 09:00)

Passed course codes (comma separated, or Enter for none): Maximum credits per semester: 
Eligible now: EN101, MT101, CS101
  CS102 blocked: needs CS101
  CS201 blocked: needs CS102
  CS301 blocked: needs CS201, MT101
  CS401 blocked: needs CS301
Best possible credits this semester (OR-Tools): 6

A* plan (6 states explored):
  Semester 1: MT101 Calculus, CS101 Programming
  Semester 2: EN101 English, CS102 OOP
  Semester 3: CS201 Data Structures
  Semester 4: CS301 Algorithms
  Semester 5: CS401 Artificial Intelligence

Baseline plan:
  Semester 1: EN101 English, MT101 Calculus
  Semester 2: CS101 Programming
  Semester 3: CS102 OOP
  Semester 4: CS201 Data Structures
  Semester 5: CS301 Algorithms
  Semester 6: CS401 Artificial Intelligence

Semesters: A* = 5, baseline = 6
```
