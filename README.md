# Erdős #177: exact small bounds for signs on arithmetic progressions

Problem 177 asks how small h(d) can be, for a function f: N -> {-1, +1} whose sum over every finite arithmetic progression of difference d is at most h(d) in absolute value, for all d >= 1 at once.

This repository settles small finite cases, looking only at differences d <= m:

| bound C for all d <= m | largest m for which an infinite sequence exists |
|---|---|
| 2 | 3 |
| 3 | 4 |
| 4 | 7 |
| 5 | at least 10 |

So every admissible h has max(h(1..4)) >= 3, max(h(1..5)) >= 4 and max(h(1..8)) >= 5. We also list all attainable (h(1), h(2), h(3), h(4)) with entries from 2 to 7.

Partial result. It says nothing about the growth of h(d) for large d. See `RESEARCH.md`.

- `check_periodic.py`, `periodic.json`: the sequences and a short checker (plain Python)
- `exhaustive.c`: exhaustive search without SAT, for the impossibility part
- `sat_finite.py`, `sat_periodic.py`, `classify.py`: SAT search (needs python-sat)
- `second_exhaustive.js`, `second_check.py`: independent checks by a separate model run
- `log_*.txt`: outputs

Author handle: backlands420.
