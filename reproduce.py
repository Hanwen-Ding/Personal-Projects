"""Python 3.11+, standard library only. Run in a writable directory."""
import csv, random
from collections import Counter
rng=random.Random(20261230)
rows=[]
def route(recognized,posted,pending,matched):
    if not recognized: return 'Security'
    if not matched: return 'Research'
    if posted==2: return 'Payments'
    if posted==1 and pending==1: return 'Monitor'
    return 'Research'
for i in range(1,241):
    recognized=rng.random()<.90
    posted,pending=rng.choice([(1,1),(1,1),(2,0),(0,2),(1,0)])
    matched=rng.random()<.85
    # Separately specified answer key, independent of proposed router.
    key={(1,1):'Monitor',(2,0):'Payments'}.get((posted,pending),'Research')
    if not matched: key='Research'
    if not recognized: key='Security'
    old='Security' if not recognized else ('Payments' if posted+pending>=2 else 'Research')
    new=route(recognized,posted,pending,matched)
    rows.append([f'R{i:03}',int(recognized),posted,pending,int(matched),key,old,new])
with open('cases.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow('case,recognized,posted,pending,details_match,key,v1,v2'.split(','))
    w.writerows(rows)
assert len(set(r[0] for r in rows))==240
assert all(r[-1]==r[-3] for r in rows)
print(Counter(r[5] for r in rows), Counter(r[5] for r in rows if r[5]!=r[6]))
for k in ['Security','Payments','Monitor','Research']:
    print(next(r for r in rows if r[5]==k and (k!='Research' or r[5]!=r[6])))
