# Reviewer's check of the Jones-polynomial claim, deriving the diagram from the weave matrix
# instead of using the project's hand-entered PD code.
import itertools
from collections import defaultdict
t=[[0,1,0],[0,0,1],[1,0,0]]; order=[(0,0),(1,0),(2,0),(0,1),(1,1),(2,1)]
M=[[ (ia+jb)%2 if sa==sb else t[sa][sb] for (sb,jb) in order] for (sa,ia) in order]
def link_from_rects(rects):
    # each rect (x0,x1,y0,y1): vertical edges are warps x0,x1; horizontal edges are wefts y0,y1. Traverse counter-clockwise.
    comps=[]
    for (x0,x1,y0,y1) in rects:
        comps.append([((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))])
    cross=[]  # (point, comp_v, edge_v, comp_h, edge_h)
    for a,ca in enumerate(comps):
        for b,cb in enumerate(comps):
            if a==b: continue
            for ea,(p,q) in enumerate(ca):
                if p[0]!=q[0]: continue           # vertical edge of a (warp)
                for eb,(r,s) in enumerate(cb):
                    if r[1]!=s[1]: continue       # horizontal edge of b (weft)
                    x=p[0]; y=r[1]
                    if min(p[1],q[1])<y<max(p[1],q[1]) and min(r[0],s[0])<x<max(r[0],s[0]):
                        cross.append(((x,y),a,ea,b,eb))
    # arcs: walk each component, cut at crossings
    arc_id=0; visits=defaultdict(dict)   # crossing index -> {comp: (arc_in, arc_out, direction)}
    for c,edges in enumerate(comps):
        seq=[]
        for e,(p,q) in enumerate(edges):
            dirv=((q[0]>p[0])-(q[0]<p[0]),(q[1]>p[1])-(q[1]<p[1]))
            pts=[(i,pt) for i,(pt,a,ea,b,eb) in enumerate(cross) if (a==c and ea==e) or (b==c and eb==e)]
            pts.sort(key=lambda ip:(ip[1][0]-p[0])*dirv[0]+(ip[1][1]-p[1])*dirv[1])
            seq+=[(i,dirv) for i,_ in pts]
        n=len(seq); ids=list(range(arc_id,arc_id+n)); arc_id+=n
        for kk,(i,dirv) in enumerate(seq):
            visits[i][c]=(ids[kk-1],ids[kk],dirv)   # arc arriving, arc leaving
    pd=[]; writhe=0; lk=defaultdict(int)
    for i,(pt,a,ea,b,eb) in enumerate(cross):
        over,under=(a,b) if M[pt[0]%6][pt[1]%6]==1 else (b,a)   # a owns the warp
        uin,uout,u=visits[i][under]; oin,oout,o=visits[i][over]
        left=(u[1],-u[0])            # rot90 of (-u) = (u_y, -u_x): next half-edge counter-clockwise after the incoming under arc
        b_arc = oout if o==left else oin; d_arc = oin if o==left else oout
        pd.append((uin,b_arc,uout,d_arc))
        sign = 1 if (o[0]*u[1]-o[1]*u[0])>0 else -1   # cross(over,under) sign
        writhe+=sign; lk[tuple(sorted((over,under)))]+=sign
    return pd,writhe,{k:v//2 for k,v in lk.items()},len(cross)
def padd(p,q):
    r=dict(p)
    for k,v in q.items():
        r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v}
def pmul(p,q):
    r={}
    for a,x in p.items():
        for b,y in q.items(): r[a+b]=r.get(a+b,0)+x*y
    return {k:v for k,v in r.items() if v}
def jones(pd,writhe):
    n=len(pd); br={}; dl={2:-1,-2:-1}
    for st in range(1<<n):
        par={}
        def find(x):
            par.setdefault(x,x)
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        A=0
        for i,(a,b,c,d) in enumerate(pd):
            if st>>i&1: pairs=((a,b),(c,d)); A-=1
            else: pairs=((a,d),(b,c)); A+=1
            for x,y in pairs: par[find(x)]=find(y)
        loops=len({find(x) for x in list(par)})
        term={A:1}
        for _ in range(loops-1): term=pmul(term,dl)
        br=padd(br,term)
    f=pmul({-3*writhe:(-1)**(writhe%2)},br)
    assert all(k%4==0 for k in f)
    return {-k//4:v for k,v in f.items()}
borr={-3:-1,-2:3,-1:-2,0:4,1:-2,2:3,3:-1}
for name,rects in [("project's triple R=[0,3]^2, G=[1,4]^2, B=[2,5]x[-1,2]",[(0,3,0,3),(1,4,1,4),(2,5,-1,2)]),
                   ("diagonal triple R=[0,3]^2, G=[1,4]^2, B=[2,5]^2",[(0,3,0,3),(1,4,1,4),(2,5,2,5)]),
                   ("shifted triple R=[3,6]^2, G=[4,7]^2, B=[5,8]x[2,5]",[(3,6,3,6),(4,7,4,7),(5,8,2,5)])]:
    pd,w,lk,nc=link_from_rects(rects); J=jones(pd,w)
    Jm={-k:v for k,v in J.items()}
    print(f"{name}: crossings={nc} writhe={w} pairwise lk={dict(lk)} Jones={dict(sorted(J.items()))} equals Borromean: {J==borr or Jm==borr}")
