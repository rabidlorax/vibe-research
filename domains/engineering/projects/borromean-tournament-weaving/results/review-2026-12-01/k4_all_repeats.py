# Exact version of the k=4 argument: every simple cycle of the valid-state automaton has
# (#layer0, #layer1, #layer2, #layer3) with #0 = #3 = #1 + #2, so no closed walk is balanced.
import itertools, networkx as nx
T=[[0]*4 for _ in range(4)]
for a,b in [(0,1),(0,2),(1,2),(1,3),(2,3),(3,0)]: T[a][b]=1
def step(s,b):
    rows,par=s; new=[]
    for a in range(4):
        for p in range(2):
            last,run=rows[a*2+p]; bit=((p+par[b])&1) if a==b else T[a][b]
            if bit==last:
                run+=1
                if run>2: return None
            else: last,run=bit,1
            new.append((last,run))
    par=list(par); par[b]^=1; return (tuple(new),tuple(par))
G=nx.MultiDiGraph()
for rows in itertools.product([(0,1),(0,2),(1,1),(1,2)],repeat=8):
    for par in itertools.product([0,1],repeat=4):
        for b in range(4):
            t=step((rows,par),b)
            if t: G.add_edge((rows,par),t,sym=b)
while True:
    bad=[n for n in G if G.out_degree(n)==0 or G.in_degree(n)==0]
    if not bad: break
    G.remove_nodes_from(bad)
vecs=set(); ncyc=0; words=set()
D=nx.DiGraph(G)
assert all(len(G[u][v])==1 for u,v in D.edges())   # no parallel edges, so DiGraph cycles are all cycles
for cyc in nx.simple_cycles(D):
    c=[0]*4; w=[]
    for u,v in zip(cyc,cyc[1:]+cyc[:1]):
        s=list(G[u][v].values())[0]['sym']; c[s]+=1; w.append(s)
    vecs.add(tuple(c)); ncyc+=1
    i=w.index(0); words.add(''.join(map(str,w[i:]+w[:i])) if len(w)<=6 else '')
print("simple cycles:",ncyc,"distinct count vectors:",sorted(vecs))
print("all satisfy #0 == #3 == #1+#2:",all(c[0]==c[3]==c[1]+c[2] for c in vecs))
print("short cycle words (rotated to start at 0):",sorted(w for w in words if w))
