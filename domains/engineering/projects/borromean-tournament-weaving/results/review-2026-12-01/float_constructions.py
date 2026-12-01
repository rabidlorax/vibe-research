# Independent re-implementation (reviewer). No code shared with the project.
import itertools, random
def runs_ok(bits, F=2):
    n=len(bits)
    if len(set(bits))==1: return False
    s=bits.index(1-bits[0]); rot=bits[s:]+bits[:s]   # start at a change
    run=1; best=1
    for a,b in zip(rot,rot[1:]):
        run = run+1 if a==b else 1; best=max(best,run)
    return best<=F, best
def maxrun(bits): 
    r=runs_ok(bits); return len(bits) if r is False else r[1]
def cloth(T, wseq, fseq):
    # T[a][b]=1: layer a over layer b. plain weave inside each layer, alternating by occurrence.
    def occ(seq):
        c={}; out=[]
        for s in seq: out.append(c.get(s,0)); c[s]=c.get(s,0)+1
        return out
    wo, fo = occ(wseq), occ(fseq)
    return [[ (wo[i]+fo[j])%2 if a==b else T[a][b] for j,b in enumerate(fseq)] for i,a in enumerate(wseq)]
def floats(M):
    rows=max(maxrun(r) for r in M); cols=max(maxrun(list(c)) for c in zip(*M)); return rows, cols
def circ(m): return [[1 if i!=j and ((j-i)%m)%2==1 else 0 for j in range(m)] for i in range(m)]
def rand_tournament(q, rng):
    T=[[0]*q for _ in range(q)]
    for i in range(q):
        for j in range(i+1,q):
            if rng.random()<0.5: T[i][j]=1
            else: T[j][i]=1
    return T
def blowup(base, order, q, inner):
    k=len(base)*q
    T=[[0]*k for _ in range(k)]
    for a in range(k):
        for b in range(k):
            if a==b: continue
            ga,gb=a//q,b//q
            T[a][b]= inner[ga][a%q][b%q] if ga==gb else base[ga][gb]
    seq=[g*q+(p%q) for p in range(2*q) for g in order]
    return T, seq
rng=random.Random(12345)
print("Claim 1: 6-shaft cloth", floats(cloth(circ(3),[0,1,2]*2,[0,1,2]*2)))
bad=0; n=0
for m in (3,5,7,9,11,13):
    for q in (1,2,3,4,5,8):
        for trial in range(20):
            inner=[rand_tournament(q,rng) for _ in range(m)]   # different random internal tournament per block
            T,seq=blowup(circ(m),list(range(m)),q,inner)
            n+=1
            if floats(cloth(T,seq,seq))!=(2,2): bad+=1
print(f"Case 1 blow-ups C_m[random T_q]: {n} cloths, failures: {bad}")
# punctured Z_9
T8=[[1 if i!=j and ((j-i)%9)%2==1 else 0 for j in range(8)] for i in range(8)]
def agnostic(perm):
    for sa in range(8):
        for own in (0,1):
            row=[own if sb==sa else T8[sa][sb] for sb in perm]
            col=[own if sb==sa else T8[sb][sa] for sb in perm]
            if maxrun(row)>2 or maxrun(col)>2: return False
    return True
found=[(0,)+p for p in itertools.permutations(range(1,8)) if agnostic((0,)+p)]
print("self-bit-agnostic cyclic orders on punctured Z_9:", len(found), found)
bad=0;n=0
for q in (1,2,3,4,5,6,8,16):
    for trial in range(10 if q<16 else 2):
        inner=[rand_tournament(q,rng) for _ in range(8)]
        T,seq=blowup(T8,list(found[0]),q,inner); n+=1
        if floats(cloth(T,seq,seq))!=(2,2): bad+=1
print(f"Case 2 blow-ups P_8[random T_q] (k=8q, q up to 16): {n} cloths, failures: {bad}")
# k=2: brute force small repeats, plain-weave layers, any interleaving
best=99
for c in (2,4,6):
    for wseq in set(itertools.permutations([0]*c+[1]*c)):
        if wseq[0]!=0: continue
        M=cloth([[0,1],[0,0]],[0,1]*c,list(wseq))
        best=min(best,max(maxrun(r) for r in M))
print("k=2 minimum max warp float over all weft interleavings, repeats 4,8,12:", best)
