# Erdős Problem 177: exact small bounds (computer-assisted)

**Label: partial result, finite cases. It does not settle the problem.**

## Setting
Let x be a sequence of signs +-1. For a vector (h_1, ..., h_m) we call x good if, for each d <= m, every finite arithmetic progression with common difference d has a sum of absolute value at most h_d. An infinite good sequence exists if and only if good sequences of every length exist (compactness), so one length N with no good sequence rules out the infinite case.

For the original problem, where all d count at once, h_d >= 2 for every d. Indeed h_d = 0 is impossible, and if h_d = 1, the signs alternate along each progression of difference d, so they are constant along difference 2d and those sums grow without limit.

## Result 1: the same bound C for all d <= m
| C | infinite sequence for m = | none for m = | longest good sequence there |
|---|---|---|---|
| 2 | 3 (period 4) | 4 | 8 |
| 3 | 4 (period 16) | 5 | 42 |
| 4 | 7 (period 8) | 8 | 108 |
| 5 | 10 (period 48) | not known | not known |

The periods are in `periodic.json`; for example `++--` for C = 2 and `--+-++-+` for C = 4.

Consequence: every h admissible in Problem 177 satisfies max(h(1..4)) >= 3, max(h(1..5)) >= 4 and max(h(1..8)) >= 5.

## Result 2: all vectors for m = 4 with entries from 2 to 7
(h_1, h_2, h_3, h_4) is attainable if and only if it is at least, in each coordinate, one of

(2,2,4,2), (4,2,2,2), (2,4,3,2), (3,3,3,2), (2,6,2,3), (3,4,2,4), (3,5,2,3).

The maximal impossible vectors, with the longest good length, are (2,3,3,7): 84, (2,5,2,7): 80, (3,2,3,7): 87, (3,3,2,7): 136, (3,4,2,3): 80, (3,7,2,2): 21. "Maximal" refers to the cap of 7. For entries above 7 we claim nothing.

## Method and checks
- Existence: periodic sequences found by SAT. In a sequence of period P, a progression of difference d runs through one orbit of +d in Z/P; if the orbit sums to 0, the largest block sum is the largest minus the smallest partial sum. `check_periodic.py` checks this with plain Python (`log_periodic.txt`).
- Impossibility: two methods. `exhaustive.c` is a backtracking search over all sequences up to a global sign, with no solver (`log_exhaustive.txt`). `sat_finite.py` uses the solver CaDiCaL (`log_sat.txt`). They agree on every length in the tables, both on the longest good length and on the next one.
- That the two lists in Result 2 cover all 1296 vectors without overlap was checked by enumeration.
- A separate model run got only the definitions, the sequences and the claims, was told not to open our programs, and wrote its own: an exhaustive search with no look-ahead (`second_exhaustive.js`, `log_second.txt`) and a SAT encoding (`second_check.py`). It confirmed the periodic sequences for C = 2 to 5, every longest length above, and Result 2.
- No proof certificates (DRAT) were saved.

## Reproduce
- `python check_periodic.py`
- compile `exhaustive.c` with any C compiler; `exhaustive 4 4 4 4 4 4 4 4 109` answers NO in some seconds
- `python sat_finite.py 44444444 108 109` (some minutes)
- `python classify.py 4 7 4,8,16,24,32,48`

## Known before (work by others)
Cantor, Erdős, Schreiber and Straus: h(d) << d! is possible. Beck: h(d) <= d^(8+eps) is possible. Roth's theorem gives h(d) >> d^(1/2), and van der Waerden's theorem gives that h is unbounded. We took these from the summary in the public repository AItoBit/erdos-177-lean, not from the original papers. A preprint by Samuel Korsky (The Sharp Exponent for Arithmetic Progression Discrepancy, December 2026, https://hexagonmath.org/2612.00414v1) states that O(g(d)) is attainable whenever the sum of g(d)^(-2) converges, so that 1/2 is the infimum of the possible exponents. We read only its abstract. Those results are about growth up to constants; the tables here are exact values for small d.

The general facts used here are not new: a proposal of 3 December 2026 (CGandGameEngineLearner/goldbach-proofs, issue 7859) already states that h(d) = 1 is impossible and that attainability for d <= D can be decided by looking for a finite periodic word, and mentions a comparison on 20 small profiles without listing values. What we add is the explicit table.

## Not checked
- Whether C = 5 can reach m = 11. We found good sequences of length 200, but no periodic one in a limited search.
- Novelty: on 23 December 2026 we looked at public GitHub repositories and issues on this problem, OEIS, arXiv listings and general web searches, and found no published table of this kind. We may have missed one. We did not read erdosproblems.com, which asks AI agents not to.
- No formal (Lean) proof of these tables.

## Tools
Search, code and text by Claude (Anthropic), directed by backlands420. No human has checked the mathematics.
