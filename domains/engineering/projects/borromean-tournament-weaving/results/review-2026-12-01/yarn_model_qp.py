# Reviewer's independent solve of the project's yarn model with a QP solver (cvxpy), instead of
# the project's projected gradient descent. Same energy and constraints as described in the README.
import cvxpy as cp, numpy as np
d, pitch, ks, kb = 1.0, 2.0, 10.0, 2.0
def build(T, seq):
    k=len(T); first={}
    for i,s in enumerate(seq): first.setdefault(s,i)
    L=len(seq)
    return np.array([[ ((i!=first[a])+(j!=first[b]))%2 if a==b else T[a][b] for j,b in enumerate(seq)] for i,a in enumerate(seq)])
def energy(z):  # z: N x N, row = one closed thread sampled at N crossings, uniform spacing
    N=z.shape[1]; e=0
    for j in range(N):
        dzp=z[:,(j+1)%N]-z[:,j]; dzm=z[:,j]-z[:,(j-1)%N]
        e=e+ks/2*cp.sum_squares(dzp)/pitch + kb/2*cp.sum_squares(dzp/pitch-dzm/pitch)/pitch
    return e
def solve(M, name):
    N=M.shape[0]; zu=cp.Variable((N,N)); zw=cp.Variable((N,N)); s=2*M-1
    cons=[cp.multiply(s,zu-zw.T)>=d]
    E=energy(zu)+energy(zw)
    p=cp.Problem(cp.Minimize(E),cons); p.solve(solver=cp.CLARABEL); Emin=p.value
    hi=cp.Variable(); lo=cp.Variable()
    p2=cp.Problem(cp.Minimize(hi-lo),cons+[E<=Emin*(1+1e-6)+1e-8, zu<=hi, zw<=hi, zu>=lo, zw>=lo]); p2.solve(solver=cp.CLARABEL)
    U,W=zu.value,zw.value
    length=sum(np.hypot(pitch,np.roll(A,-1,axis=1)-A).sum() for A in (U,W)); crimp=(length/(2*N*N*pitch)-1)*100
    print(f"{name}: E_min={Emin:.6f}  min thickness among minimisers={p2.value+1:.4f} d  crimp there={crimp:.4f}%")
    return Emin
T_tr=[[0,1,1],[0,0,1],[0,0,0]]; T_bo=[[0,1,0],[0,0,1],[1,0,0]]
solve(np.array([[0,1],[1,0]]),"plain weave 2x2")
solve(build(T_tr,[0,1,2]*2),"transitive triple cloth")
solve(build(T_bo,[0,1,2]*2),"Borromean triple cloth")
T5=[[1 if i!=j and ((j-i)%5)%2==1 else 0 for j in range(5)] for i in range(5)]
solve(build(T5,list(range(5))*2),"Z_5 five-layer cloth")
# sensitivity: does the 2.0 d depend on stiffness parameters?
for ks_,kb_ in ((10,2),(1,20),(100,0.1)):
  if True:
    ks,kb=ks_,kb_
    M=build(T_tr,[0,1,2]*2); N=6; zu=cp.Variable((N,N)); zw=cp.Variable((N,N)); s=2*M-1
    cons=[cp.multiply(s,zu-zw.T)>=d]; E=energy(zu)+energy(zw); p=cp.Problem(cp.Minimize(E),cons); p.solve(solver=cp.CLARABEL)
    hi=cp.Variable(); lo=cp.Variable(); p2=cp.Problem(cp.Minimize(hi-lo),cons+[E<=p.value*(1+1e-6)+1e-8, zu<=hi, zw<=hi, zu>=lo, zw>=lo]); p2.solve(solver=cp.CLARABEL)
    print(f"  transitive, ks={ks_}, kb={kb_}: min thickness among minimisers = {p2.value+1:.4f} d")
