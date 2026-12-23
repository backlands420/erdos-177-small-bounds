from math import gcd
from itertools import product
import time
from pysat.solvers import Cadical153
def prof(p,m):
    P=len(p);x=[1 if c=='+' else -1 for c in p];r=[]
    for d in range(1,m+1):
        L=P//gcd(P,d);mx=0
        for a in range(P):
            s=0;pre=[0]
            for k in range(L): s+=x[(a+k*d)%P];pre.append(s)
            if s: mx=None;break
            mx=max(mx,max(pre)-min(pre))   # zero period sum => prefix sums periodic => exact sup
        r.append(mx)
    return r
def brute(s,m):
    x=[1 if c=='+' else -1 for c in s];r=[]
    for d in range(1,m+1):
        b=0
        for a in range(len(x)):
            t=0
            for k in range(a,len(x),d): t+=x[k];b=max(b,abs(t))
        r.append(b)
    return r
print('claim2')
for C,m,p in [(2,3,"++--"),(3,4,"++-+-++---+++---"),(4,7,"--+-++-+"),(5,10,"+++++-+-+---++-+-+-+--+++-+-+-----++-+++-+---+--")]:
    r=prof(p,m+4);print(C,m,len(p),r,'OK' if all(v is not None and v<=C for v in r[:m]) else 'BAD','brute',brute(p*12,m))
print('claim4')
mins=[(2,2,4,2),(4,2,2,2),(2,4,3,2),(3,3,3,2),(2,6,2,3),(3,4,2,4),(3,5,2,3)]
maxi={(2,3,3,7):84,(2,5,2,7):80,(3,2,3,7):87,(3,3,2,7):136,(3,4,2,3):80,(3,7,2,2):21}
pers=["++-+--+-","++++----","++-+-+-+--+-+-++-+--+-+-","++-+-++---+++---","++-+-+-+-+-+--+-+-+-+-+-","+++---+++--++---+++---++-+-+-++---+++---++-+-+--","+-+-++---+++---+++---+++---++-+-+--+++---+++--+-"]
R=[prof(p,4) for p in pers]
for p,r in zip(pers,R): print(len(p),r,brute(p*12,4))
le=lambda a,b:all(u<=v for u,v in zip(a,b))
print('each min covered by a period:',[[i for i,r in enumerate(R) if None not in r and le(r,h)] for h in mins])
c=[0,0,0]
for h in product(range(2,8),repeat=4):
    g=any(le(a,h) for a in mins);b=any(le(h,a) for a in maxi)
    c[0 if g and not b else 1 if b and not g else 2]+=1
    if g==b: print('GAP',h,g,b)
print('attainable,impossible,gap/conflict',c)
print('antichain',not any(a!=b and le(a,b) for S in(mins,list(maxi)) for a in S for b in S))
# maximal: raising any coordinate (<7) becomes attainable
print('maximal ok',all(any(le(q,h[:i]+(h[i]+1,)+h[i+1:]) for q in mins) for h in maxi for i in range(4) if h[i]<7))
print('minimal ok',all(any(le(h[:i]+(h[i]-1,)+h[i+1:],q) for q in maxi) for h in mins for i in range(4) if h[i]>2))
# SAT: walk height p_k in 0..h, order encoding t[j] <=> p>=j
def sat(h,N):
    s=Cadical153();n=N
    x=list(range(1,N+1))
    s.add_clause([x[0]])
    for d,H in enumerate(h,1):
        for r in range(min(d,N)):
            idx=range(r,N,d);prev=None
            for k in range(len(idx)+1):
                cur={j:n+j for j in range(1,H+1)};n+=H
                for j in range(1,H): s.add_clause([-cur[j+1],cur[j]])
                if prev:
                    v=x[idx[k-1]]
                    for j in range(0,H+1):
                        # x: p>=j -> p'>=j+1 ; p'>=j+1 -> p>=j (H+1 false, 0 true). symmetrical for -x
                        def imp(A,a,B,b,l):
                            if a>H or b<=0:return
                            cl=[l]
                            if a>0: cl.append(-A[a])
                            if b<=H: cl.append(B[b])
                            s.add_clause(cl)
                        imp(prev,j,cur,j+1,-v);imp(cur,j+1,prev,j,-v)
                        imp(cur,j,prev,j+1,v);imp(prev,j+1,cur,j,v)
                prev=cur
    ok=s.solve();w=''.join('+' if q>0 else '-' for q in s.get_model()[:N]) if ok else None
    s.delete();return ok,w
for h,L in [((2,)*4,8),((3,)*5,42),*maxi.items(),((4,)*8,108)]:
    t=time.time();a,w=sat(h,L);u,_=sat(h,L+1)
    print(h,L,'SAT' if a else 'UNSAT','brute',w and brute(w,len(h)),'| N+1:','SAT' if u else 'UNSAT',round(time.time()-t,1),flush=True)
