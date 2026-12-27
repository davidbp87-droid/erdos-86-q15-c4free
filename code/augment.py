import sys, random
edges=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
n=15; N=1<<n
seen=set((min(a,b),max(a,b)) for a,b in edges)
def key(a,b): return (a,b) if a<b else (b,a)
missing=[(v,v^(1<<d)) for v in range(N) for d in range(n) if not v>>d &1 and (v,v^(1<<d)) not in seen]
random.Random(7).shuffle(missing)
added=0
for a,b in missing:
    d=(a^b).bit_length()-1; closes=False
    for e in range(n):
        if e==d: continue
        a2=a^(1<<e); b2=b^(1<<e)
        if key(a,a2) in seen and key(a2,b2) in seen and key(b,b2) in seen:
            closes=True; break
    if not closes:
        seen.add((a,b)); added+=1
print(f"start={len(edges)} added={added} total={len(seen)}")
with open(sys.argv[2],'w') as f:
    for a,b in sorted(seen): f.write(f"{a} {b}\n")
