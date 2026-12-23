# SAT: periodic +-1 sequence: each orbit of +d in Z/P has sum 0 and partial sums of range at most h[d]
import sys,time
from math import gcd
from pysat.solvers import Cadical153
def orbits(P,d):
    g=gcd(P,d)
    for r in range(g):
        yield [(r+k*d)%P for k in range(P//g)]
def solve(P,h):
    s=Cadical153(); n=P
    for d,H in enumerate(h,1):
        if H is None: continue
        for o in orbits(P,d):
            L=len(o)
            if L%2: return None
            V=[[True]+[n+i*H+k+1 for k in range(H)]+[False] for i in range(L)]; n+=L*H
            for i in range(L):
                for v in range(1,H): s.add_clause([-V[i][v+1],V[i][v]])
            def cl(*ls):
                o2=[]
                for sg,l in ls:
                    if l is True or l is False:
                        if l==(sg>0): return
                        continue
                    o2.append(sg*l)
                s.add_clause(o2)
            for i,a in enumerate(o):
                x=a+1; A=V[i]; B=V[(i+1)%L]
                for v in range(H+1):
                    cl((-1,x),(-1,A[v]),(1,B[v+1])); cl((-1,x),(1,A[v]),(-1,B[v+1]))
                    cl((1,x),(1,B[v]),(-1,A[v+1])); cl((1,x),(-1,B[v]),(1,A[v+1]))
    r=s.solve(); m=[1 if v>0 else -1 for v in s.get_model()[:P]] if r else None
    s.delete(); return m
def chk(m,h):
    P=len(m)
    for d,H in enumerate(h,1):
        if H is None: continue
        for o in orbits(P,d):
            S=lo=hi=0
            for a in o: S+=m[a]; lo=min(lo,S); hi=max(hi,S)
            if S or hi-lo>H: return False
    return True
if __name__=='__main__':
    h=[int(c) if c!='x' else None for c in sys.argv[1]]
    for P in range(4,int(sys.argv[2])+1,4):
        m=solve(P,h)
        if m: print(sys.argv[1],'period',P,chk(m,h),''.join('+' if v>0 else '-' for v in m)); break
    else: print(sys.argv[1],'no period up to',sys.argv[2])
