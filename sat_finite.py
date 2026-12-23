# SAT: is there x:[0,N)->+-1 with every block sum of difference d at most h[d]? sat_finite.py 333 100 200  (x = no bound)
import sys,time
from pysat.solvers import Cadical153
def solve(N,h,T=None):
    # partial sums of each class stay in [0,H] for a free starting value
    s=Cadical153(); n=N
    for d0,H in enumerate(h):
        d=d0+1
        if H is None: continue
        for r in range(min(d,N)):
            idx=list(range(r,N,d))
            if len(idx)<=H: continue
            # p[i][v]: S_i>=v, v=1..H ; S en [0,H]
            P=[]
            for i in range(len(idx)+1):
                P.append([True]+[n+k+1 for k in range(H)]+[False]); n+=H
                for v in range(1,H): s.add_clause([-P[i][v+1],P[i][v]])
            def cl(*ls):
                o=[]
                for sg,l in ls:
                    if l is True:
                        if sg>0:return
                        continue
                    if l is False:
                        if sg<0:return
                        continue
                    o.append(sg*l)
                s.add_clause(o)
            for i,a in enumerate(idx):
                x=a+1
                for v in range(0,H+1):
                    # x=1: S'=S+1 ; x=0: S'=S-1
                    cl((-1,x),(-1,P[i][v]),(1,P[i+1][v+1]))
                    cl((-1,x),(1,P[i][v]),(-1,P[i+1][v+1]))
                    cl((1,x),(1,P[i+1][v]),(-1,P[i][v+1]))
                    cl((1,x),(-1,P[i+1][v]),(1,P[i][v+1]))
    r=s.solve()
    m=[1 if v>0 else -1 for v in s.get_model()[:N]] if r else None
    s.delete(); return m
def chk(m,h):
    for d0,H in enumerate(h):
        if H is None: continue
        for r in range(d0+1):
            S=lo=hi=0
            for v in m[r::d0+1]:
                S+=v; lo=min(lo,S); hi=max(hi,S)
            if hi-lo>H: return False
    return True
if __name__=='__main__':
    h=[int(c) if c!='x' else None for c in sys.argv[1]]
    for N in map(int,sys.argv[2:]):
        t=time.time(); m=solve(N,h)
        print(sys.argv[1],N,'YES' if m else 'NO',(chk(m,h) if m else ''),round(time.time()-t,1),flush=True)
        if m is None: break
        if N<=130: print(''.join('+' if v>0 else '-' for v in m))
