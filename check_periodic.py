"""Checks the periodic sequences in periodic.json (plain Python).
For a sequence of period P and a difference d, the terms n, n+d, n+2d, ... run through one orbit of +d
in Z/P. If each orbit sums to 0, every block sum is a difference of two partial sums of the orbit, so the
largest |block sum| is (max partial sum) - (min partial sum)."""
import json
from math import gcd
def bound(x,d):
    P=len(x); worst=0
    for r in range(gcd(P,d)):
        S=lo=hi=0
        for k in range(P//gcd(P,d)):
            S+=x[(r+k*d)%P]; lo=min(lo,S); hi=max(hi,S)
        if S: return None
        worst=max(worst,hi-lo)
    return worst
bad=0
for h,s in json.load(open('periodic.json')):
    x=[1 if c=='+' else -1 for c in s]; b=[bound(x,d) for d in range(1,len(h)+1)]
    ok=all(v is not None and v<=w for v,w in zip(b,h)); bad+=not ok
    print('bounds',h,'period',len(s),'attained',b,'OK' if ok else 'WRONG')
print('ALL OK' if not bad else 'FAIL')
