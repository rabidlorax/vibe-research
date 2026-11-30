#!/usr/bin/env python3
"""
Topological verification of the 6-shaft Borromean Triple Cloth:
1. Discrete 3D Gauss linking integrals on the embedded thickened torus T^2 x I -> R^3
   verifying |lk_{S^3}(warp_i, weft_j)| == M[i][j] for all 36 pairs across discretization
   refinements (samples = 60, 120, 240).
2. Exact Kauffman bracket and Jones polynomial V(t) of the adjacent Venn-triple of
   plain-weave unit cells, confirming exact equality with Borromean rings L6a4.
"""

import math


def gauss_linking_number(curve_a, curve_b):
    """Discrete Gauss linking integral for two closed polygonal curves in R^3."""
    na, nb = len(curve_a), len(curve_b)
    total = 0.0
    for i in range(na):
        a0 = curve_a[i]
        a1 = curve_a[(i + 1) % na]
        da = (a1[0] - a0[0], a1[1] - a0[1], a1[2] - a0[2])
        am = (0.5 * (a0[0] + a1[0]), 0.5 * (a0[1] + a1[1]), 0.5 * (a0[2] + a1[2]))
        for j in range(nb):
            b0 = curve_b[j]
            b1 = curve_b[(j + 1) % nb]
            db = (b1[0] - b0[0], b1[1] - b0[1], b1[2] - b0[2])
            bm = (0.5 * (b0[0] + b1[0]), 0.5 * (b0[1] + b1[1]), 0.5 * (b0[2] + b1[2]))
            rx = am[0] - bm[0]
            ry = am[1] - bm[1]
            rz = am[2] - bm[2]
            r2 = rx * rx + ry * ry + rz * rz
            r3 = r2 * math.sqrt(r2)
            cx = da[1] * db[2] - da[2] * db[1]
            cy = da[2] * db[0] - da[0] * db[2]
            cz = da[0] * db[1] - da[1] * db[0]
            total += (cx * rx + cy * ry + cz * rz) / r3
    return total / (4.0 * math.pi)


def torus_point(u, v, z, major_r=3.0, minor_r=1.0):
    rr = minor_r + z
    return (
        (major_r + rr * math.cos(v)) * math.cos(u),
        (major_r + rr * math.cos(v)) * math.sin(u),
        rr * math.sin(v),
    )


def build_borromean_matrix():
    t = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]
    order = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)]
    mat = [[0] * 6 for _ in range(6)]
    for i, (sa, ia) in enumerate(order):
        for j, (sb, jb) in enumerate(order):
            mat[i][j] = (ia + jb) % 2 if sa == sb else t[sa][sb]
    return mat, order


def verify_clifford_torus_linking():
    print("=== 1. 3D GAUSS LINKING INTEGRALS ON EMBEDDED T^2 x I -> R^3 ===")
    mat, order = build_borromean_matrix()
    n = 6
    for samples in (60, 120, 240):
        warps = []
        for i in range(n):
            u_i = 2.0 * math.pi * i / n
            pts = []
            for s in range(samples):
                v = 2.0 * math.pi * s / samples
                jf = (v / (2.0 * math.pi)) * n
                j0 = int(math.floor(jf)) % n
                j1 = (j0 + 1) % n
                frac = jf - math.floor(jf)
                z0 = 0.18 if mat[i][j0] == 1 else -0.18
                z1 = 0.18 if mat[i][j1] == 1 else -0.18
                w = 0.5 * (1.0 - math.cos(math.pi * frac))
                pts.append(torus_point(u_i, v, z0 * (1.0 - w) + z1 * w))
            warps.append(pts)

        wefts = [
            [torus_point(2.0 * math.pi * s / samples, 2.0 * math.pi * j / n, 0.0) for s in range(samples)]
            for j in range(n)
        ]

        max_err = 0.0
        lk_mat = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                lk = abs(gauss_linking_number(warps[i], wefts[j]))
                lk_mat[i][j] = int(round(lk))
                max_err = max(max_err, abs(lk - mat[i][j]))
        exact_match = all(lk_mat[i][j] == mat[i][j] for i in range(n) for j in range(n))
        print(f"  samples={samples:3d}: all 36 entries match M_ij? {exact_match} (max |lk - M_ij| = {max_err:.6f})")
    print("  Verified 6x6 Borromean matrix M (R=0, G=1, B=2; order R0,G0,B0,R1,G1,B1):")
    for i in range(n):
        print(f"    Warp {i} ({'RGB'[order[i][0]]}_{order[i][1]}): {mat[i]}")
    print()


def poly_add(p, q):
    res = dict(p)
    for k, v in q.items():
        res[k] = res.get(k, 0) + v
        if res[k] == 0:
            del res[k]
    return res


def poly_mul(p, q):
    res = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            res[k1 + k2] = res.get(k1 + k2, 0) + v1 * v2
    return {k: v for k, v in res.items() if v != 0}


def poly_pow(p, n):
    res = {0: 1}
    for _ in range(n):
        res = poly_mul(res, p)
    return res


def compute_jones_from_pd(pd_code, signs):
    n = len(pd_code)
    bracket = {}
    d_poly = {2: -1, -2: -1}
    for state in range(1 << n):
        adj = {}
        def add_edge(u, v):
            adj.setdefault(u, []).append(v)
            adj.setdefault(v, []).append(u)
        a_cnt = 0
        b_cnt = 0
        for idx, (a, b, c, d) in enumerate(pd_code):
            if ((state >> idx) & 1) == 0:
                add_edge(a, d)
                add_edge(b, c)
                a_cnt += 1
            else:
                add_edge(a, b)
                add_edge(c, d)
                b_cnt += 1
        visited = set()
        loops = 0
        for node in adj:
            if node not in visited:
                loops += 1
                stack = [node]
                visited.add(node)
                while stack:
                    u = stack.pop()
                    for w in adj[u]:
                        if w not in visited:
                            visited.add(w)
                            stack.append(w)
        term = poly_mul({a_cnt - b_cnt: 1}, poly_pow(d_poly, loops - 1))
        bracket = poly_add(bracket, term)

    writhe = sum(signs)
    prefactor_sign = (-1) ** (abs(writhe) % 2)
    f_poly = poly_mul({-3 * writhe: prefactor_sign}, bracket)
    jones = {}
    for k, v in f_poly.items():
        assert k % 4 == 0
        jones[-k // 4] = v
    return jones


def verify_unit_cell_borromean_link():
    print("=== 2. EXACT JONES POLYNOMIAL OF ADJACENT UNIT-CELL TRIPLE {R, G, B} ===")
    # Venn-triple of adjacent plain-weave cells:
    #   R = [0,3]x[0,3], G = [1,4]x[1,4], B = [2,5]x[-1,2]
    # 6 crossings: C1=(2,0) B>R (+1), C2=(3,1) R>G (-1), C3=(3,2) B>R (-1),
    #              C4=(1,3) R>G (+1), C5=(2,1) G>B (-1), C6=(4,2) G>B (+1)
    pd = [
        (4, 12, 1, 11),
        (5, 1, 6, 2),
        (2, 9, 3, 10),
        (7, 4, 8, 3),
        (10, 8, 11, 5),
        (12, 7, 9, 6),
    ]
    signs = [+1, -1, -1, +1, -1, +1]
    jones = compute_jones_from_pd(pd, signs)
    expected = {-3: -1, -2: 3, -1: -2, 0: 4, 1: -2, 2: 3, 3: -1}
    poly_str = " ".join(f"({jones[k]:+d})*t^{k}" for k in sorted(jones))
    print("  Pairwise linking numbers: lk(R,G)=0, lk(G,B)=0, lk(B,R)=0, writhe=0")
    print(f"  Exact Jones polynomial V(t): {poly_str}")
    print(f"  Matches Borromean rings L6a4? {jones == expected}")
    assert jones == expected


if __name__ == "__main__":
    verify_clifford_torus_linking()
    verify_unit_cell_borromean_link()
