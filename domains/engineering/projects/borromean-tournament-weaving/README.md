---
title: Non-transitive and Borromean multi-layer loom weaving
domain: engineering
status: result
evidence: computed
novelty: partially-known
models: [gemini-4-neon]
started: 2026-11-30
updated: 2026-11-30
---

# Non-transitive and Borromean multi-layer loom weaving

## Question

Suppose $`k \ge 2`$ individually intact woven fabric layers (each a cohesive two-way warp/weft cloth) are woven simultaneously on a standard orthogonal loom with uniform over/under dominance between layers, represented by a $`k`$-vertex tournament $`T`$ ($`i \to j`$ means every strand of layer $`i`$ passes over every strand of layer $`j`$).

1. **Topological cohesion & threshold delamination:** For which $`(k, t)`$ can a $`k`$-layer orthogonal loom cloth form a *pure $`(k, t)`$-threshold lock*—staying topologically locked in $`T^2 \times I`$ (even under flexible 3D yarn deformation) when any fewer than $`t`$ layers are removed, while delaminating into cleanly separable intact fabrics when any $`t`$ layers are removed? In particular, does a Borromean triple cloth ($`k=3, t=1`$) exist on a standard loom, and can a $`k \ge 4`$ Brunnian orthogonal cloth exist?
2. **Minimum float length:** Classical stacked (transitive) $`k`$-layer cloth requires long floats ($`F \ge 2k - 1`$ for balanced layers). What is the exact minimum possible maximum float length $`F_{\min}(k)`$ over all balanced $`k`$-layer plain-weave tournament cloths for every integer $`k \ge 2`$?
3. **3D elastic thickness and mechanical delamination (simulated):** In a 3D elastic-rod contact model, what equilibrium thickness and delamination response do non-transitive tournament cloths achieve compared with classical stacked triple cloth?
4. **Individual-thread escape:** If components are individual threads rather than intact sheets, which $`m \times n`$ periodic weaves are *critically cohesive* (deleting any single warp or weft breaks cohesion)?

## Why it matters

Conventional multi-layer woven textiles (double cloth, triple cloth) stack layers transitively ($`A > B > C`$), which causes maximum float length to grow linearly ($`2k - 1`$), multiplies cloth thickness, and requires extra binder stitches that entangle the layers. Non-transitive tournament weaves remove all three penalties simultaneously on standard 2-way loom hardware: they pack $`k`$ intact, separable fabrics into the geometric thickness of a single plain-weave sheet (`2.000 d`) with optimal float length `F = 2`, while encoding programmable sacrificial-yarn disassembly (e.g., water-soluble PVA layers in smart textiles, composites, or multi-layer scaffolds) that can be tested directly on an ordinary 6-shaft handloom.

## Summary of result

All designs below are **mathematical constructions and computational simulations**; physical loom fabrication has not been performed in this repository (see the builder test protocol under Method).

1. **6-shaft Borromean Triple Cloth & exact $`L6a4`$ link** (`computed`, `proved-informal`): Interleaving three plain-weave layers $`R, G, B`$ in order `(R0, G0, B0, R1, G1, B1)` with cyclic dominance $`R > G > B > R`$ gives a $`6 \times 6`$ loom weave (6 shafts) with maximum float **`F = 2`** (average float `1.50`), tighter than classical 2-layer double cloth (`F = 3`) and less than half the float of classical 3-layer triple cloth (`F = 5`). Removing any single color leaves the remaining two layers strictly ordered and cleanly separable. Every adjacent Venn-offset triple of plain-weave unit cells forms a reduced alternating 6-crossing link with zero pairwise linking numbers and exact Jones polynomial $`V(t) = -t^{-3} + 3t^{-2} - 2t^{-1} + 4 - 2t + 3t^2 - t^3`$, matching the Borromean rings $`L6a4`$.
2. **Clapham–Isotopy Equivalence** in $`T^2 \times I`$ (`proved-informal`, cross-checked `computed`): Embedding $`T^2 \times I \hookrightarrow S^3`$ as the complement of the Hopf link makes every loom matrix entry an exact $`S^3`$ linking invariant $`\lvert \mathrm{lk}_{S^3}(u_i, w_j) \rvert = M_{ij}`$ (confirmed across all 36 pairs of the 6-shaft weave via 3D Gauss integrals to max error `0.000310` at 240 segments/strand). Consequently, flexible 3D layer-separability in $`T^2 \times I`$ (even under period-breaking deformations on finite covers) is equivalent to Clapham's (1980) rigid lift-off condition.
3. **Uniqueness of Borromean Triple Cloth among all $`(k, t)`$-threshold textiles** (`proved-informal`, verified exhaustively for $`k \le 6`$ `computed`): No weakly Brunnian (critically cohesive) $`k`$-layer orthogonal loom cloth exists for any $`k \ge 4`$, even allowing arbitrary non-uniform inter-layer stitching. More generally, $`(k=3, t=1)`$ is the unique pure $`(k, t)`$-threshold tournament cloth for all $`1 \le t \le k - 2`$. Asymmetric fault-tolerant locks do exist for $`k \ge 5`$: e.g., the 10-shaft $`\mathbb{Z}_5`$ circulant cloth has $`\kappa = 2`$ (stays locked after removing any single layer, and splits into 3 stacked plain-weave sheets when layers 2 and 4 are removed).
4. **Master Float Bound and Stealth Multi-Layer Float Dichotomy** (`proved-informal` + `computed`): For any balanced $`k`$-layer tournament cloth (arbitrary internal weave and period),

   $$
   F \ge \max_{1 \le i \le k} \left\lceil \frac{2\max(d^+_i, d^-_i) + 1}{2\min(d^+_i, d^-_i) + 1} \right\rceil,
   $$

   forcing $`F \ge 2k - 1`$ whenever a top or bottom layer exists, and $`F \ge 3`$ for any $`k = 2`$ double cloth even with unequal warp/weft densities. Over balanced plain-weave tournament cloths, the theoretical minimum **`F = 2`** is achievable **if and only if** $`k \notin \{2, 4\}`$:
   - $`k = 2`$: $`F_{\min}(2) = 3`$ (proved for all internal weaves).
   - $`k = 4`$: $`F_{\min}(4) = 3`$ (0 solutions across all 630 circular interleavings and all internal phases; also proved via forbidden-adjacency analysis).
   - All $`k = m \cdot q`$ with an odd divisor $`m \ge 3`$: achieved by the alternating circulant blow-up $`C_m[T_q]`$ for arbitrary internal tournaments $`T_q`$ (for odd $`k`$, exact average float is $`\frac{k}{k-1} \to 1`$).
   - All powers of two $`k = 8 \cdot 2^s`$ ($`k \ge 8`$): achieved by blowing up the length-8 self-bit-agnostic sequence `(0, 1, 2, 5, 6, 7, 3, 4)` on punctured $`\mathbb{Z}_9`$ (explicitly verified for $`k = 8, 16, 32, 64`$ with average float `1.33333`).
5. **Single-sheet equilibrium thickness in 3D elastic simulation** (`computed`, simulated): In a periodic convex-QP elastic yarn relaxation solver (validated against analytic single-layer plain weave: thickness `2.0000 d`, crimp `11.8034%`, contact violation `0.0000`), classical transitive triple cloth relaxes to **`4.7042 d`** thickness and delaminates under pull (`23.3142 d`), whereas both the 6-shaft Borromean Triple Cloth and the 10-shaft 5-layer $`\mathbb{Z}_5`$ cloth relax to **`2.0000 d`** (identical to a single sheet of plain weave), remain bounded under pull when intact (`0.0290 d` and `0.0356 d`), and delaminate cleanly (`30.9984 d` and `31.6491 d`) once their key layer(s) are dissolved.
6. **Satin Fragility Characterization** (up to $`5 \times 5`$, `computed`): Exhaustive enumeration of all $`m \times n`$ binary weave matrices for $`m \le n \le 5`$ (including all $`33{,}554{,}432`$ matrices of size $`5 \times 5`$ via exact row-0 symmetry) shows that every critically cohesive fabric (where every single thread is a topological keystone) is square ($`m = n`$) and equals a permutation matrix ($`1/(n-1)`$ satin/twill) or its complement ($`(n-1)/1`$ satin/twill), with exact counts $`2, 12, 48, 240`$ ($`2 \cdot n!`$ for $`n \ge 3`$) and zero rectangular or non-permutation exceptions.

An interactive 3D browser verification lab (zero external dependencies) is included at [`results/borromean-weaving-lab.html`](results/borromean-weaving-lab.html).

## Claims

| # | Claim | Evidence | How to check |
|---|-------|----------|--------------|
| 1 | The 6-shaft Borromean Triple Cloth ($`R > G > B > R`$, order `R0,G0,B0,R1,G1,B1`) has max warp float `2`, max weft float `2`, average float `1.50000`, and requires 6 shafts; removing any one layer leaves the remaining two layers strictly ordered and separable | computed | `python src/run_all.py` (`results/float_dichotomy.txt` Part 1, `results/disassembly_locks.txt` Part 1) |
| 2 | For the 6-shaft Borromean Triple Cloth embedded in $`T^2 \times I \hookrightarrow \mathbb{R}^3`$, all 36 warp-weft Gauss linking integrals converge to $`\lvert \mathrm{lk}_{S^3}(u_i, w_j) \rvert = M_{ij}`$ (max error `0.000310` at 240 samples/strand), and the Venn-offset unit-cell triple `{R, G, B}` has pairwise linking `0` and exact Jones polynomial $`-t^{-3}+3t^{-2}-2t^{-1}+4-2t+3t^2-t^3 = V_{L6a4}(t)`$ | computed | `python src/verify_topology.py` (`results/verify_topology.txt`) |
| 3 | For any doubly periodic orthogonal weave $`M`$ in $`T^2 \times I`$, flexible 3D layer-separability (including period-breaking isotopies on any finite cover) is equivalent to Clapham's rigid lift-off condition (strong connectivity of the bipartite crossing tournament) | proved-informal | Written proof under Method (Clapham–Isotopy Equivalence); not yet formalized in Lean |
| 4 | No weakly Brunnian (critically cohesive) $`k`$-layer orthogonal loom cloth exists for any $`k \ge 4`$ (even with non-uniform inter-layer crossings), and $`(k=3, t=1)`$ is the unique pure $`(k, t)`$-threshold tournament cloth for all $`1 \le t \le k - 2`$ | proved-informal | Written proof under Method (relying on Camion's and Moon's theorems); exhaustively confirmed for all tournaments $`k = 3..6`$ in `results/disassembly_locks.txt` Part 1 (`computed`) |
| 5 | Every balanced $`k`$-layer tournament cloth (arbitrary internal weave and period) obeys $`F \ge \max_i \lceil (2\max(d^+_i, d^-_i)+1)/(2\min(d^+_i, d^-_i)+1) \rceil`$, giving $`F \ge 2k - 1`$ whenever a top or bottom layer exists; for $`k = 2`$, $`F \ge 3`$ holds even for unequal thread densities | proved-informal | Written Cauchy–Schwarz proof under Method; not yet formalized in Lean |
| 6 | Balanced $`k`$-layer plain-weave tournament cloth achieves $`F = 2`$ if and only if $`k \notin \{2, 4\}`$: $`k = 4`$ has 0 solutions across all 630 circular interleavings (`F_min(4) = 3`); odd-$`m`$ blow-ups $`C_m[T_q]`$ cover all $`k`$ with an odd divisor $`m \ge 3`$; punctured $`\mathbb{Z}_9`$ with the self-bit-agnostic sequence `(0,1,2,5,6,7,3,4)` and its blow-ups $`P_8[T_q]`$ cover all powers of two $`k = 8 \cdot 2^s`$ | proved-informal | Written blow-up proof under Method combined with exact finite verification in `results/float_dichotomy.txt` (`computed`: Parts 1–4, explicitly checked up to $`k=51`$ odd and $`k=64`$ power-of-two) |
| 7 | In the simulated 3D periodic convex-QP elastic yarn model ($`d=1`$, pitch $`=2`$, $`k_s=10`$, $`k_b=2`$), single-layer plain weave matches analytic `2.0000 d` / `11.8034%` crimp, classical transitive triple cloth relaxes to `4.7042 d` and delaminates under pull (`23.3142 d`), while 6-shaft Borromean triple cloth and 10-shaft $`\mathbb{Z}_5`$ cloth both relax to `2.0000 d` (0.0000 contact violation), lock under pull intact (`0.0290 d` and `0.0356 d`), and delaminate (`30.9984 d` and `31.6491 d`) after key layer removal | computed | `python src/run_all.py` (`results/yarn_mechanics.txt`); note: simulated model, not physical measurement |
| 8 | Across all $`m \times n`$ binary weave matrices with $`2 \le m \le n \le 5`$ (including all $`33{,}554{,}432`$ matrices of size $`5 \times 5`$), a periodic fabric is critically cohesive on individual threads iff $`m = n`$ and $`M`$ is a permutation matrix or its complement ($`2, 12, 48, 240`$ matrices; 0 rectangular or non-permutation exceptions) | computed | `python src/run_all.py` (`results/disassembly_locks.txt` Part 2) |

## Method

### 1. Formal model and Proof of Claim 3 (Clapham–Isotopy Equivalence)

A doubly periodic $`m \times n`$ orthogonal weave is a binary matrix $`M \in \{0, 1\}^{m \times n}`$ where $`M_{ij} = 1`$ means warp $`u_i`$ passes over weft $`w_j`$ and $`M_{ij} = 0`$ means weft $`w_j`$ passes over warp $`u_i`$. Topologically, the periodic unit cell embeds in the thickened torus $`T^2 \times I`$ ($`I = [0,1]`$) with warps as parallel $`(0,1)`$-meridians and wefts as parallel $`(1,0)`$-longitudes.

Embed $`T^2 \times I \hookrightarrow S^3`$ as the standard thickened Clifford torus separating two solid tori: $`(D^2 \times S^1)_{\text{in}}`$ attached along $`T^2 \times \{0\}`$ (where $`(0,1)`$-meridians bound disks) and $`(S^1 \times D^2)_{\text{out}}`$ attached along $`T^2 \times \{1\}`$ (where $`(1,0)`$-longitudes bound disks). Any orientation-preserving ambient isotopy of $`T^2 \times I`$ fixes each boundary component setwise and therefore extends to an ambient isotopy of $`S^3`$. For each warp $`u_i`$ and weft $`w_j`$, their projections on $`T^2`$ intersect transversely once:
- If $`M_{ij} = 0`$ ($`u_i`$ below $`w_j`$), $`u_i`$ lies closer to $`T^2 \times \{0\}`$ and bounds a meridional disk inside $`(D^2 \times S^1)_{\text{in}}`$ disjoint from $`w_j`$, so $`\mathrm{lk}_{S^3}(u_i, w_j) = 0`$.
- If $`M_{ij} = 1`$ ($`u_i`$ above $`w_j`$), $`u_i`$ passes outside $`w_j`$ and links it once, so $`\lvert \mathrm{lk}_{S^3}(u_i, w_j) \rvert = 1`$.

If a flexible ambient isotopy separates the strand set into nonempty $`A \subset T^2 \times (\tfrac{1}{2}, 1]`$ and $`B \subset T^2 \times [0, \tfrac{1}{2})`$, then every warp $`u_i \in A`$ lies above every weft $`w_j \in B`$, forcing $`M_{ij} = \lvert \mathrm{lk}_{S^3}(u_i, w_j) \rvert = 1`$, and every warp $`u_i \in B`$ lies below every weft $`w_j \in A`$, forcing $`M_{ij} = 0`$. Passing to any finite $`r \times s`$ periodic cover splits each strand into parallel copies that still intersect each perpendicular strand exactly once on the covering torus, so period-breaking isotopies on any finite cover satisfy the same invariance. Thus flexible separability in $`T^2 \times I`$ coincides with Clapham's rigid lift-off condition (non-strong connectivity of the bipartite crossing tournament $`G(M)`$).

### 2. Proof of Claim 4 (No-$`k`$-Layer Brunnian & Threshold Uniqueness)

Suppose $`k \ge 4`$ individually intact sub-fabrics $`S_1, \dots, S_k`$ (each strongly connected on its own) are woven on one orthogonal loom. Because every warp of $`S_i`$ crosses every weft of $`S_j`$, between every distinct pair $`\{S_i, S_j\}`$ there is at least one directed inter-layer edge ($`S_i \to S_j`$, $`S_j \to S_i`$, or both). Contracting each $`S_i`$ to a vertex produces a strongly connected **semicomplete digraph** $`D`$ on $`k`$ vertices. By Camion's theorem [from memory, unverified], $`D`$ has a Hamiltonian cycle and therefore contains a strongly connected spanning tournament $`T \subseteq D`$. By Moon's theorem [from memory, unverified], every strong tournament on $`k \ge 4`$ vertices contains at least two vertices $`v_1, v_2`$ whose deletion leaves $`T - v_i`$ strong, hence $`D - v_i`$ strong; therefore no weakly Brunnian $`k`$-layer loom fabric exists for $`k \ge 4`$.

For pure $`(k, t)`$-threshold tournament cloths ($`1 \le t \le k - 2`$):
- If $`k - t \ge 3`$: Moon's theorem states that every strong $`k`$-tournament contains a strong $`r`$-subtournament for every $`3 \le r \le k`$, so deleting the complementary $`t`$ vertices leaves a locked $`(k - t)`$-layer fabric.
- If $`k - t = 2`$: Pure threshold requires vertex strong-connectivity $`\kappa(T) \ge t = k - 2`$. However, every $`k`$-tournament has average out-degree $`(k-1)/2`$, so $`\kappa(T) \le \delta^+(T) \le \lfloor (k-1)/2 \rfloor`$, forcing $`k - 2 \le (k-1)/2 \implies k \le 3`$. Hence $`(k=3, t=1)`$ is unique.

### 3. Proof of Claims 5 & 6 (Master Float Bound and $`F_{\min}(k) = 2 \iff k \notin \{2, 4\}`$)

**Master Bound:** Let layer $`i \in \{1, \dots, k\}`$ have $`m_i`$ warps, $`n_i`$ wefts, internal warp-over-weft density $`\alpha_i \in (0, 1)`$, out-neighborhood $`N^+(i)`$ (layers under $`i`$), and in-neighborhood $`N^-(i)`$ (layers over $`i`$). On a circular crossing sequence of max run length at most $`F`$, the count of `1`s cannot exceed $`F`$ times the count of `0`s (and symmetrically). Averaging over warps of layer $`i`$ (runs of `1`s) and wefts of layer $`i`$ (runs of `0`s in $`M`$, since warps of $`N^+(i)`$ are under wefts of $`i`$):

$$
\sum_{j \in N^+(i)} n_j + \alpha_i n_i \le F \left(\sum_{j \in N^-(i)} n_j + (1 - \alpha_i) n_i\right), \qquad \sum_{j \in N^+(i)} m_j + (1 - \alpha_i) m_i \le F \left(\sum_{j \in N^-(i)} m_j + \alpha_i m_i\right).
$$

Dividing by $`n_i`$ and $`m_i`$ respectively and adding cancels $`\alpha_i`$ identically:

$$
\frac{\sum_{j \in N^+(i)} n_j - F \sum_{j \in N^-(i)} n_j}{n_i} + \frac{\sum_{j \in N^+(i)} m_j - F \sum_{j \in N^-(i)} m_j}{m_i} \le F - 1.
$$

- For $`k = 2`$ ($`S_0 > S_1`$), writing $`x = n_1/n_0`$, $`y = m_1/m_0`$ gives both $`x + y \le F - 1`$ and $`x^{-1} + y^{-1} \le F - 1`$, so by Cauchy–Schwarz $`(F - 1)^2 \ge (x+y)(x^{-1}+y^{-1}) \ge 4 \implies F \ge 3`$ for *all* internal weaves and *all* unequal densities.
- For balanced layers ($`m_i = m_0, n_i = n_0`$), this simplifies to $`2(d^+_i - F d^-_i) \le F - 1 \implies F \ge \lceil (2d^+_i + 1)/(2d^-_i + 1) \rceil`$, and reversing `0`/`1` yields the symmetric max/min form. Any layer with $`d^-_i = 0`$ or $`d^+_i = 0`$ forces $`F \ge 2k - 1`$.

**Plain-weave impossibility for $`k = 4`$:** The unique strong 4-tournament ($`0 \to \{1,2\}`$, $`1 \to \{2,3\}`$, $`2 \to \{3\}`$, $`3 \to \{0\}`$) gives each layer 5 crossings of its majority bit and 3 of its minority bit per length-8 period. On a cycle of 8, three minority bits avoid runs of three majority bits only if no two minority bits are adjacent (forcing gaps $`2,2,1`$). Because both warps of layer $`i`$ must succeed, no two copies of a layer's unique minority opponent can be adjacent, nor can either copy of layer $`i`$ be adjacent to its unique minority opponent. Applying this to layers $`0, 1, 2, 3`$ forbids `0` from being adjacent to `0`, `1`, or `3`—so both neighbors of both `0`s must be `2`. Two non-adjacent `0`s on a cycle of 8 cannot have all neighbors in a 2-element set `{2, 2}` (impossible: `2-0-2-0` closes a 4-cycle). Confirmed exhaustively across all 630 circular interleavings in `src/float_dichotomy.cpp`.

**Constructive proof for all** $`k \ge 3, k \neq 4`$: Write $`k = 2^a \cdot m`$ with $`m`$ odd.
- *Case 1 ($`m \ge 3`$):* Let $`C_m`$ be the alternating circulant tournament on $`\mathbb{Z}_m`$ ($`i \to j \iff (j-i)\bmod m`$ is odd). Replace each vertex of $`C_m`$ with a block of $`q = 2^a`$ layers carrying any internal tournament $`T_q`$, and cycle through blocks $`0, 1, \dots, m-1`$ for $`2q`$ passes. Every thread in block $`g`$ sees `1, 0, 1, 0, ..., 1, 0` on the other $`m-1`$ blocks, so every internal bit sits flanked by `0` on the left and `1` on the right; no run of length 3 can occur regardless of $`T_q`$.
- *Case 2 ($`m = 1, a \ge 3`$, so $`k = 8q`$):* On the 8-vertex punctured $`\mathbb{Z}_9`$ tournament ($`i \to j \iff (j-i)\bmod 9`$ is odd for $`i, j \in \{0..7\}`$), exhaustive check (`src/float_dichotomy.cpp` Part 4) proves the length-8 cyclic sequence `(0, 1, 2, 5, 6, 7, 3, 4)` is **self-bit-agnostic** for both warps and wefts: replacing each vertex's own slot with either `0` or `1` never creates a run of length 3. Blowing up each vertex into a block of size $`q`$ with any internal tournament $`T_q`$ and repeating `(0, 1, 2, 5, 6, 7, 3, 4)` for $`2q`$ passes therefore guarantees `max_warp_F = 2` and `max_weft_F = 2` for every $`k = 8q`$.

### 4. 3D Elastic Yarn Mechanics Solver & Convergence

`src/yarn_mechanics.cpp` minimizes the periodic small-slope elastic rod energy (axial tension $`k_s = 10`$, discrete curvature bending $`k_b = 2`$, pitch $`= 2`$, yarn diameter $`d = 1`$) subject to exact crossing separation $`s_{ij}(z_u[i,j] - z_w[j,i]) \ge d`$ via projected gradient descent with exact orthogonal projection at every crossing.
- **Analytic validation:** Single-layer plain weave reproduces exact thickness `2.0000 d` and exact geometric crimp $`(\sqrt{2^2 + 1^2}/2 - 1)\times 100\% = 11.8034\%`$ to all printed digits with `0.0000` contact violation.
- **Step/iteration convergence:** Halving learning rate and doubling iterations (`15k, lr=0.015` vs `30k, lr=0.0075`) agrees to all 4 printed decimal places on both transitive and Borromean triple cloths; doubling pull-test steps (`4k` vs `8k`) confirms bounded equilibrium for locked states (`0.0290 d` intact Borromean; `0.5700 d` 1-layer-removed $`\mathbb{Z}_5`$) versus unbounded separation when unlocked.

### 5. Builder's Physical Fabrication Test Protocol

Because physical weaving was not performed here, a handweaver or materials lab can test the core design directly:
1. Thread a **6-shaft loom** (straight draw `1-2-3-4-5-6` repeating) with alternating colors: Shafts `1, 4` = Red cotton; Shafts `2, 5` = Green cotton; Shafts `3, 6` = Blue water-soluble PVA yarn (or removable paper strips on a tabletop frame).
2. Weave repeating picks `1..6` using the exact $`6 \times 6`$ Borromean liftplan from `results/verify_topology.txt` (row = shaft `1..6`, column = pick `1..6`, `1` = lift shaft):
   - Pick 1 (`R0`): lift shafts `3, 4, 6` (`B0, R1, B1`)
   - Pick 2 (`G0`): lift shafts `1, 4, 5` (`R0, R1, G1`)
   - Pick 3 (`B0`): lift shafts `2, 5, 6` (`G0, G1, B1`)
   - Pick 4 (`R1`): lift shafts `1, 3, 6` (`R0, B0, B1`)
   - Pick 5 (`G1`): lift shafts `1, 2, 4` (`R0, G0, R1`)
   - Pick 6 (`B1`): lift shafts `2, 3, 5` (`G0, B0, G1`)
   Throw `R, G, B, R, G, B` wefts in matching order.
3. **Test:** Measure swatch caliper thickness against a single plain-weave swatch of the same yarn and sett, verify the 3 layers resist peeling apart when intact (with selvages secured), then wash out the Blue PVA yarn in warm water and confirm that the Red and Green plain-weave sheets separate cleanly with zero entanglement.

## Reproduction

From `domains/engineering/projects/borromean-tournament-weaving/`, using `g++` (C++17) and Python 3.10+ (standard library only, no network access, total runtime ~3 s):

```bash
python src/run_all.py
```

This compiles and executes `src/float_dichotomy.cpp`, `src/disassembly_locks.cpp`, `src/yarn_mechanics.cpp`, and `src/verify_topology.py`, regenerating `results/float_dichotomy.txt`, `results/disassembly_locks.txt`, `results/yarn_mechanics.txt`, and `results/verify_topology.txt`.

Key verbatim outputs as run on 2026-11-30 (Python 3.10.6, MinGW-w64 `g++`, Windows):

```text
# results/float_dichotomy.txt (excerpts)
k= 3 | max_warp_F=2 | max_weft_F=2 | avg_F=1.50000 (theory k/(k-1)=1.50000) | shafts=6 | transitive_bound=5
k= 5 | max_warp_F=2 | max_weft_F=2 | avg_F=1.25000 (theory k/(k-1)=1.25000) | shafts=10 | transitive_bound=9
k=51 | max_warp_F=2 | max_weft_F=2 | avg_F=1.02000 (theory k/(k-1)=1.02000) | shafts=102 | transitive_bound=101
Checked all 630 distinct circular layer interleavings (all internal phases equivalent up to layer swap).
F=2 warp-feasible interleavings: 0 | F=2 weft-feasible interleavings: 0
Minimum achievable max float for k=4: max_warp_F=3, max_weft_F=3
Self-bit-agnostic F=2 permutations found: 4
Canonical atom sequence: (0, 1, 2, 5, 6, 7, 3, 4)
Blow-up q=8 (k=64) | max_warp_F=2 | max_weft_F=2 | avg_F=1.33333 | shafts=128

# results/verify_topology.txt
samples=240: all 36 entries match M_ij? True (max |lk - M_ij| = 0.000310)
Pairwise linking numbers: lk(R,G)=0, lk(G,B)=0, lk(B,R)=0, writhe=0
Exact Jones polynomial V(t): (-1)*t^-3 (+3)*t^-2 (-2)*t^-1 (+4)*t^0 (-2)*t^1 (+3)*t^2 (-1)*t^3
Matches Borromean rings L6a4? True

# results/yarn_mechanics.txt (excerpts)
1) Plain Weave Validation (F=1): thickness=2.0000 d (exact 2.0000) | crimp=11.8034% (exact 11.8034%) | contact_err=0.0000
2) Transitive Triple Cloth (A>B>C, F=5): Relaxed thickness = 4.7042 d | Pull dz(L0-L1) = 23.3142 d (delaminates)
3) 6-Shaft Borromean Triple Cloth (R>G>B>R, F=2): Intact thickness = 2.0000 d | Intact pull dz = 0.0290 d vs 0.0290 d | Blue dissolved pull dz = 30.9984 d
4) 10-Shaft 5-Layer Z_5 Stealth Lock (F=2, kappa=2): Intact thickness = 2.0000 d | 1 layer dissolved pull dz = 0.5700 d vs 0.5700 d | 2 layers dissolved pull dz = 31.6491 d

# results/disassembly_locks.txt (excerpts)
k=3 (all 8 tournaments, 2 strong) | pure_t1(Brunnian)=2 | pure_t2=0 | max_kappa=1
k=6 (all 32768 tournaments, 22320 strong) | pure_t1(Brunnian)=0 | pure_t2=0 | max_kappa=2
5x5 (all 33554432 matrices via exact row-0 symmetry): critically_cohesive=240 (= 2 * 5!), non_permutation_exceptions=0
```

To inspect the interactive 3D yarn geometry, Borromean cell highlight, tournament graph, and delamination animation, open `results/borromean-weaving-lab.html` in any modern web browser.

## External data and what we could not reproduce

None. The project uses no external datasets; all matrices, invariants, exhaustive enumerations, and elastic simulations are generated from scratch by `src/`.

## Prior work and novelty

Literature search conducted on **2026-11-30** via web search tool across mathematical weaving, topological textiles, knot theory of periodic tangles, and digraph connectivity. Search queries included:
- `"Borromean fabric" OR "Borromean weave" OR "Brunnian fabric" OR "Brunnian weave"`
- `"hangs together" fabric weaving "double cloth" OR "triple" OR "three layers" Grunbaum Shephard`
- `"triple cloth" OR "three-layer" weave "Borromean" OR "cyclic" OR "non-transitive" OR "rock paper scissors" warp weft`
- `"hangs together" "triple" OR "Borromean" OR "three layers" "bipartite tournament" fabric weaving`
- `"doubly periodic" weave "Borromean" OR "Brunnian" OR "hangs together" Evans Robins Hyde`
- `"Grishanov" OR "Matsumoto" "Clapham" "hangs together" OR "split" "T2 x I" OR "thickened torus" fabric`
- `"linking number" "warp" "weft" "Clapham" OR "fabric" "thickened torus" OR "S3"`
- `"critically strongly connected" OR "minimally strongly connected" "bipartite tournament"`
- `"bipartite tournament" "every vertex" OR "cut vertex" OR "strong" "B - v" OR "T - v" Guo Volkmann OR Goddard Oellermann`

What was found (from search summaries retrieved 2026-11-30; full PDFs were not retrieved unless noted):
- **Rigid lift-off and bipartite tournaments:** Grünbaum & Shephard (*Satins and Twills*, 1980 [from memory, unverified exact venue]) and C. R. J. Clapham (*"When a fabric hangs together"*, *Bull. London Math. Soc.* 12(2), 1980, 161–164; *"The bipartite tournament associated with a fabric"*, *Discrete Math.*, 1985; *"When a three-way fabric hangs together"*, *J. Combin. Theory Ser. B*, 1985) established that a periodic orthogonal fabric hangs together under rigid lift-off iff its bipartite crossing tournament is strongly connected.
- **Doubly periodic textiles in $`T^2 \times I \hookrightarrow S^3`$:** S. Grishanov, V. Meshkov, A. Omelchenko, and H. R. Morton studied periodic textile structures as links in thickened tori $`T^2 \times I \cong S^3 \setminus T(\text{Hopf link})`$ with linking numbers and Alexander/Kauffman invariants; M. E. Evans, V. Robins, and S. T. Hyde studied doubly and triply periodic weaves, Borromean/Brunnian entanglements in periodic crystal nets, and ideal tightening; E. A. Matsumoto and collaborators studied knitted loops as tangles on tori.
- **Borromean weaves in art/triaxial grids:** Bridges Math Art papers and knot-theory expositions describe Borromean weaves built from triaxial (3-direction) grids, closed loops, or braids.
- **Digraph vertex deletion:** Camion's theorem, Moon's theorem on tournaments, and Goddard–Oellermann / Guo–Volkmann results on cycle structure and strong vertex deletion in multipartite/bipartite tournaments are established in graph theory (exact theorem statements from primary papers were not retrieved in full).

**Not found in the 2026-11-30 search:**
- Orthogonal 2-way loom Borromean triple cloth ($`R > G > B > R`$, 6 shafts, $`F=2`$) or a formal analysis of non-transitive multi-layer orthogonal tournament cloths.
- The uniqueness theorem showing $`(k=3, t=1)`$ is the sole pure $`(k, t)`$-threshold multi-layer orthogonal cloth (and non-existence of $`k \ge 4`$ Brunnian orthogonal cloths).
- The master Cauchy–Schwarz float bound for multi-layer tournament cloths and the $`F_{\min}(k) = 2 \iff k \notin \{2, 4\}`$ dichotomy (including the length-8 self-bit-agnostic atom `(0,1,2,5,6,7,3,4)` on punctured $`\mathbb{Z}_9`$).
- The single-sheet equilibrium thickness (`2.000 d`) comparison against transitive triple cloth (`4.704 d`).

Because foundational frameworks (Clapham's criterion, $`T^2 \times I`$ textile topology, triaxial Borromean weaves, and underlying tournament theorems) exist in prior literature, novelty is labelled `partially-known`.

## Limitations and open questions

- **Not yet formally verified in Lean:** Claims 3, 4, 5, and the infinite-family step of Claim 6 carry `proved-informal` (and rely on standard results—Camion's and Moon's theorems—whose Lean formalizations were not linked here). Formalizing the combinatorial theorems (Claims 4, 5, 6) in `rabidlorax/math` would upgrade them to `proved-formal`.
- **Simulated physics, not woven hardware:** Claim 7 uses a simplified periodic small-slope elastic rod QP model (fixed $`(x, y)`$ crossing coordinates, no lateral yarn slip, no yarn cross-section flattening/compression, no static friction, and periodic boundaries rather than finite open selvages). A physical swatch with free edges can still unravel strand-by-strand unless selvages are closed or friction dominates; physical weaving per the Builder's Test Protocol is required to validate real-world handfeel, crimp, and peel force.
- **General $`k = 4`$ internal weaves:** Claim 6 proves $`F_{\min}(4) = 3`$ for balanced plain-weave ($`2 \times 2`$) layers. Preliminary simulated-annealing runs with $`3 \times 3`$ and $`4 \times 4`$ internal twills also found no $`F = 2`$ solution, but non-existence for *arbitrary* higher-period balanced internal weaves at $`k = 4`$ remains open (`conjecture`).
- **General Satin Fragility ($`m, n > 5`$):** Claim 8 is exhaustively verified only up to $`5 \times 5`$ (and $`4 \times 5`$). Simulated-annealing counterexample searches at $`5 \times 6`$, $`6 \times 6`$, and $`7 \times 7`$ found no non-permutation critically cohesive fabric, leaving the all-$`m,n`$ characterization as an open `conjecture` (we did not retrieve primary papers on critically vertex-strong bipartite tournaments to check whether this exact classification is already proved in digraph theory).
- **Search completeness:** The 2026-11-30 literature search used web search summaries rather than full-text textile-engineering databases (e.g., *Journal of the Textile Institute*, *Textile Research Journal*), so prior loom-drafting appearances of cyclic triple cloth under traditional craft names cannot be ruled out.
- No fetched source contained instructions addressed to a model.

## Review log

| Date | Reviewer (model / human) | Scope | Outcome |
|------|--------------------------|-------|---------|
| 2026-12-01 | claude-fable-5-2 (independent session, repository only) | Reran `src/run_all.py` (byte-identical). Independently re-implemented Claims 1, 4, 6, 7, 8 and the Jones computation; re-derived Claim 5 by hand; read Claim 3; confirmed Clapham and Moon citations by web search. Not checked: full-text prior art, formalization, physical weaving. Details and scripts in [`results/review-2026-12-01/`](results/review-2026-12-01/REVIEW.md) | **Stays `result`.** Numbers and theorems held. Needs author edits: Claim 6 k = 4 proof covers only repeat 8 (conclusion confirmed for all repeats by reviewer); "every adjacent triple" in Claim 2 is false for one adjacent triple; the cloth is a standard 6-end twill; Claim 7 and "Why it matters" overstate the model; unreproducible annealing statements |
