"""Run with python audit/check.py from the repository. Standard library only."""
import csv, random, itertools, collections, math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/'data'/(name+'.csv')).open() as f: return list(csv.DictReader(f))
x=read('x962_annexJ')
g=read('gec2_occurrences')
rfc=read('rfc_scalars')
for row in g+rfc:
    assert int(row['hex'],16)==int(row['decimal'])
counts=collections.Counter(r['decimal'] for r in g)
print('GEC selections, distinct, exact pairs',len(g),len(counts),sum(math.comb(c,2) for c in counts.values()))
old=list(counts)+[r[k] for r in x for k in 'dk']
modern=[r['decimal'] for r in rfc]
def windows(v,n): return {v[i:i+n] for i in range(len(v)-n+1)}
def shared(pool):
    pairs=list(itertools.combinations(pool,2))
    best=[]
    for n in range(1,max(map(len,pool))+1):
        w={v:windows(v,n) for v in pool}
        pairs=[(a,b) for a,b in pairs if w[a]&w[b]]
        if not pairs: break
        if n>=10: best.append((n,len(pairs)))
    return n-1,best
freq=collections.Counter(max(n for n in range(1,min(len(a),len(b))+1) if windows(a,n)&windows(b,n)) for a,b in itertools.combinations(old,2))
print('Figure 2 (length, pairs)',sorted(freq.items()))
assert freq=={2:31,3:73,4:39,5:3,6:1,38:2,40:1,41:1,45:1,46:1}
print('Historical max and thresholds where pair count changes',shared(old)[0],[(n,c) for n,c in shared(old)[1] if n in (10,39,41,42,46)])
print('RFC max',shared(modern)[0])
print('10-window comparisons / 10^10 (iid digits)',sum((len(a)-9)*(len(b)-9) for a,b in itertools.combinations(old,2))/1e10)
for k in 'dk':
    a,b=x[0][k],x[1][k]
    it=iter(b)
    print('subsequence',k,all(i in it for i in a))
    core=a[12:58 if k=='d' else 57]
    pre,pos,ins,suf,carrier=('145642755521911534651',8,'7534','0','5'+core+'49') if k=='d' else ('17127872556521',5,'672','1670216363','93'+core+'4')
    assert b==pre+core[:pos]+ins+core[pos:]+suf and carrier in counts
    prev=['']*(len(b)+1)
    for c in a:
        cur=['']
        for i,t in enumerate(b):
            cur.append(prev[i]+c if c==t else max(cur[-1],prev[i+1],key=len))
        prev=cur
    print('longest common subsequence',len(prev[-1]),prev[-1])
    if k=='k':
        assert (int(a)-int(carrier)+3)%2**48==0
        assert (int(a)^int(carrier))%2**48==5
        print('k last 46 bits',int(a)%2**46,int(carrier)%2**46,'xor',(int(a)^int(carrier))%2**46)
occ=read('x963_occurrences')
for r in read('x963_reuse'):
    label=r['gec2_curve']+' '+r['gec2_role'].replace('second','2nd').replace('private key','priv')
    hits=[o for o in occ if o['gec2_value']==label and o['representation']==r['representation']]
    assert len(hits)==int(r['x963_occurrences']) and r['value'] in counts
    print(label,collections.Counter(o['role_label'] for o in hits))
print('X963 lines',len(occ),len(set(o['x963_text_line'] for o in occ)))
def rep(s):return len(s)-2-len(windows(s,3))
rng=random.Random(314159)
print('paired uniform 1..n-1, 50000 draws, decimal and hex exceedances')
for r in x:
    draws=[rng.randrange(1,int(r['n'])) for _ in range(50000)]
    for fmt in 'dx':
        scores=[rep(format(t,fmt)) for t in draws]
        print(r['example'],fmt,[sum(t>=target for t in scores) for target in [rep(format(int(r[k]),fmt)) for k in 'dk']])
rng=random.Random(1701)
def collision(pool,n):
    seen=set()
    for v in pool:
        w=windows(v,n)
        if not seen.isdisjoint(w):return True
        seen.update(w)
    return False
for pool in [old,modern]:
    trials=[[str(rng.randrange(10**(len(v)-1),10**len(v))) for v in pool] for _ in range(2000)]
    print(len(pool),'matched length max tails out of 2000',[(n,sum(collision(t,n) for t in trials)) for n in (6,7,8,9)])
