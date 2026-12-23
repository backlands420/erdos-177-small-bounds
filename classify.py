import sys,itertools,time
from sat_finite import solve,chk
import sat_periodic as per
m=int(sys.argv[1]); C=int(sys.argv[2]); Ps=list(map(int,sys.argv[3].split(',')))
yes={};no={};unk=[]
for h in sorted(itertools.product(range(2,C+1),repeat=m),key=sum):
    if any(all(a<=b for a,b in zip(y,h)) for y in yes): continue
    if any(all(a<=b for a,b in zip(h,n)) for n in no): continue
    ok=False
    for P in Ps:
        w=per.solve(P,list(h))
        if w: assert per.chk(w,list(h)); yes[h]=(P,''.join('+' if v>0 else '-' for v in w)); ok=True; break
    if ok: continue
    for N in (30,60,100,150):
        if solve(N,list(h)) is None: no[h]=N; ok=True; break
    if not ok: unk.append(h)
print('m',m,"cap",C); print('minimal attainable',len(yes))
for k,v in yes.items(): print(k,v)
mx=[n for n in no if not any(n!=q and all(a<=b for a,b in zip(n,q)) for q in no)]
print('maximal impossible',len(mx)); [print(k,no[k]) for k in sorted(mx)]
print('undecided',unk,flush=True)
