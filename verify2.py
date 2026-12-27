#!/usr/bin/env python3
"""Second implementation: bitset common-neighbour check + spin score.
Usage: verify2.py EDGES SPIN  (n=15 fixed by file sizes, asserted)"""
import sys
edges=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
spin=[int(x) for x in open(sys.argv[2]) if x.strip()]
n=15; N=1<<n
assert len(spin)==N and set(spin)<={-1,1}
adj=[0]*N; seen=set()
for a,b in edges:
    assert 0<=a<N and 0<=b<N and bin(a^b).count('1')==1
    assert (a,b) not in seen and (b,a) not in seen; seen.add((a,b))
    adj[a]|=1<<b; adj[b]|=1<<a
# C4 iff some pair has >=2 common neighbours; check via neighbour pairs
bad=0
for v in range(N):
    nb=[u for u in range(N) if adj[v]>>u & 1] if False else None
# faster: for each v, pairs of its neighbours share v; count shared via dict
from collections import defaultdict
shared=defaultdict(int)
for v in range(N):
    m=adj[v]; nb=[]
    while m:
        lsb=m&-m; nb.append(lsb.bit_length()-1); m^=lsb
    for i in range(len(nb)):
        for j in range(i+1,len(nb)):
            shared[(nb[i],nb[j])]+=1
bad=sum(1 for c in shared.values() if c>=2)
assert bad==0, bad
# spin score recomputed from definition
score=0
for v in range(N):
    for d in range(n):
        if not v>>d & 1:
            par=bin(v & ((1<<d)-1)).count('1')&1
            J=-1 if par else 1
            score += spin[v]*spin[v^(1<<d)]==J
print(f"edges={len(edges)} spin_score={score} pairs_with_2plus_common={bad} C4=0 PASS")
# negative controls
def rejects(e2):
    s=set(); 
    for a,b in e2:
        if bin(a^b).count('1')!=1 or (a,b) in s or (b,a) in s: return True
        s.add((a,b))
    return False
assert rejects(edges+[edges[0]])          # duplicate
assert rejects(edges+[(0,3)])             # non-cube edge
# planted C4: square 0,1,3,2 must be detected by shared count
planted=[(0,1),(1,3),(3,2),(2,0)]
sh=defaultdict(int); adjp=defaultdict(set)
for a,b in planted: adjp[a].add(b); adjp[b].add(a)
for v,nb in adjp.items():
    nb=sorted(nb)
    for i in range(len(nb)):
        for j in range(i+1,len(nb)): sh[(nb[i],nb[j])]+=1
assert any(c>=2 for c in sh.values())
print("negative_controls=PASS (duplicate, non-cube, planted C4)")
