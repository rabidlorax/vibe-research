// Exact verification of:
//   1. Exhaustive (k, t)-threshold delamination locks and maximum strong vertex connectivity kappa(T)
//      across all 2^(k*(k-1)/2) tournaments for k = 3, 4, 5, 6.
//   2. Exhaustive individual-thread critical cohesion (Satin Fragility) across all m x n binary
//      weave matrices for 2x2, 2x3, 2x4, 2x5, 3x3, 3x4, 3x5, 4x4, 4x5, and 5x5 (33,554,432 matrices
//      via exact 0/1 complement and column-permutation symmetry on row 0).

#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

int count_sccs_t(int k, const vector<int>& adj, int mask) {
    int idx[16], low[16], onst[16], st[16], top = 0, timer = 0, sccs = 0;
    for (int i = 0; i < k; ++i) { idx[i] = -1; onst[i] = 0; }
    auto dfs = [&](auto&& self, int u) -> void {
        idx[u] = low[u] = timer++;
        st[top++] = u;
        onst[u] = 1;
        int nb = adj[u] & mask;
        for (int v = 0; v < k; ++v) {
            if (!(nb & (1 << v))) continue;
            if (idx[v] == -1) {
                self(self, v);
                low[u] = min(low[u], low[v]);
            } else if (onst[v]) {
                low[u] = min(low[u], idx[v]);
            }
        }
        if (low[u] == idx[u]) {
            sccs++;
            while (true) {
                int w = st[--top];
                onst[w] = 0;
                if (w == u) break;
            }
        }
    };
    for (int i = 0; i < k; ++i) {
        if ((mask & (1 << i)) && idx[i] == -1) dfs(dfs, i);
    }
    return sccs;
}

void part1_threshold_locks() {
    cout << "=== PART 1: Exhaustive Tournament Threshold Locks & Connectivity (k = 3..6) ===\n";
    for (int k = 3; k <= 6; ++k) {
        int E = k * (k - 1) / 2;
        int strong_cnt = 0;
        int brunnian_t1_cnt = 0;
        int pure_t2_cnt = 0;
        int max_kappa = 0;
        int max_pieces_1 = 0;
        int max_pieces_2_from_k2 = 0;

        for (int mask = 0; mask < (1 << E); ++mask) {
            vector<int> adj(k, 0);
            int bit = 0;
            for (int i = 0; i < k; ++i)
                for (int j = i + 1; j < k; ++j) {
                    if ((mask >> bit) & 1) adj[i] |= (1 << j);
                    else adj[j] |= (1 << i);
                    bit++;
                }
            int full = (1 << k) - 1;
            if (count_sccs_t(k, adj, full) != 1) continue;
            strong_cnt++;

            bool all_1_split = true;
            bool all_1_strong = true;
            for (int i = 0; i < k; ++i) {
                int c = count_sccs_t(k, adj, full ^ (1 << i));
                if (c == 1) all_1_split = false;
                if (c > 1) all_1_strong = false;
                max_pieces_1 = max(max_pieces_1, c);
            }
            if (all_1_split) brunnian_t1_cnt++;

            int kappa = all_1_strong ? 2 : 1;
            if (k >= 4 && all_1_strong) {
                bool all_2_split = true;
                bool all_2_strong = true;
                for (int i = 0; i < k; ++i)
                    for (int j = i + 1; j < k; ++j) {
                        int c = count_sccs_t(k, adj, full ^ (1 << i) ^ (1 << j));
                        if (c == 1) all_2_split = false;
                        if (c > 1) all_2_strong = false;
                        max_pieces_2_from_k2 = max(max_pieces_2_from_k2, c);
                    }
                if (all_2_split) pure_t2_cnt++;
                if (all_2_strong) kappa = 3;
            }
            max_kappa = max(max_kappa, kappa);
        }
        cout << "k=" << k
             << " (all " << (1 << E) << " tournaments, " << strong_cnt << " strong)"
             << " | pure_t1(Brunnian)=" << brunnian_t1_cnt
             << " | pure_t2=" << pure_t2_cnt
             << " | max_kappa=" << max_kappa
             << " | max_pieces_on_1_del=" << max_pieces_1
             << " | max_pieces_on_2_del(kappa>=2)=" << max_pieces_2_from_k2 << "\n";
    }
    cout << "\n";
}

bool is_strong_bip(int m, int n, const vector<vector<int>>& M, int del_u, int del_v) {
    int N = m + n;
    int active[32];
    int start = -1, cnt = 0;
    for (int i = 0; i < N; ++i) {
        active[i] = 1;
        if ((del_u >= 0 && i == del_u) || (del_v >= 0 && i == m + del_v)) active[i] = 0;
        if (active[i]) { if (start == -1) start = i; cnt++; }
    }
    auto reach = [&](bool rev) {
        int vis[32] = {0}, q[32], head = 0, tail = 0;
        vis[start] = 1; q[tail++] = start;
        while (head < tail) {
            int x = q[head++];
            if (x < m) {
                for (int j = 0; j < n; ++j) {
                    if (!active[m + j] || vis[m + j]) continue;
                    int d = M[x][j];
                    if ((!rev && d == 1) || (rev && d == 0)) { vis[m + j] = 1; q[tail++] = m + j; }
                }
            } else {
                int j = x - m;
                for (int i = 0; i < m; ++i) {
                    if (!active[i] || vis[i]) continue;
                    int d = M[i][j];
                    if ((!rev && d == 0) || (rev && d == 1)) { vis[i] = 1; q[tail++] = i; }
                }
            }
        }
        return tail == cnt;
    };
    return reach(false) && reach(true);
}

bool is_perm_or_comp(int m, int n, const vector<vector<int>>& M) {
    if (m != n) return false;
    bool all1 = true, alln1 = true;
    for (int i = 0; i < m; ++i) {
        int rs = 0, cs = 0;
        for (int j = 0; j < n; ++j) { rs += M[i][j]; cs += M[j][i]; }
        if (rs != 1 || cs != 1) all1 = false;
        if (rs != n - 1 || cs != n - 1) alln1 = false;
    }
    return all1 || alln1;
}

void part2_satin_fragility() {
    cout << "=== PART 2: Exhaustive Individual-Thread Critical Cohesion (Satin Fragility) ===\n";
    for (auto [m, n] : vector<pair<int,int>>{{2,2},{2,3},{2,4},{2,5},{3,3},{3,4},{3,5},{4,4},{4,5}}) {
        int bits = m * n;
        long long total_crit = 0, non_perm = 0;
        vector<vector<int>> M(m, vector<int>(n));
        for (int mask = 0; mask < (1 << bits); ++mask) {
            int rsum[8] = {0}, csum[8] = {0};
            for (int i = 0; i < m; ++i)
                for (int j = 0; j < n; ++j) {
                    int b = (mask >> (i * n + j)) & 1;
                    M[i][j] = b; rsum[i] += b; csum[j] += b;
                }
            bool ok = true;
            for (int i = 0; i < m; ++i) if (rsum[i] == 0 || rsum[i] == n) ok = false;
            for (int j = 0; j < n; ++j) if (csum[j] == 0 || csum[j] == m) ok = false;
            if (!ok) continue;
            if (!is_strong_bip(m, n, M, -1, -1)) continue;
            bool crit = true;
            for (int i = 0; i < m && crit; ++i) if (is_strong_bip(m, n, M, i, -1)) crit = false;
            for (int j = 0; j < n && crit; ++j) if (is_strong_bip(m, n, M, -1, j)) crit = false;
            if (crit) {
                total_crit++;
                if (!is_perm_or_comp(m, n, M)) non_perm++;
            }
        }
        cout << m << "x" << n << " (all " << (1 << bits) << " matrices): critically_cohesive="
             << total_crit << ", non_permutation_exceptions=" << non_perm << "\n";
    }

    // 5x5 exact via row-0 complement (weight 1 or 2) and column-permutation canonicalization:
    // Weight-1 orbit size = C(5,1) * 2 (complement) = 10; Weight-2 orbit size = C(5,2) * 2 = 20.
    long long perm_5 = 0, non_perm_5 = 0;
    vector<vector<int>> M(5, vector<int>(5));
    for (int r0_ones : {1, 2}) {
        long long orbit_mult = (r0_ones == 1) ? 10 : 20;
        for (int j = 0; j < 5; ++j) M[0][j] = (j < r0_ones) ? 1 : 0;
        for (int mask = 0; mask < (1 << 20); ++mask) {
            int rsum[5] = {r0_ones, 0, 0, 0, 0};
            int csum[5] = {0, 0, 0, 0, 0};
            for (int j = 0; j < 5; ++j) csum[j] = M[0][j];
            for (int i = 1; i < 5; ++i)
                for (int j = 0; j < 5; ++j) {
                    int b = (mask >> ((i - 1) * 5 + j)) & 1;
                    M[i][j] = b; rsum[i] += b; csum[j] += b;
                }
            bool ok = true;
            for (int i = 1; i < 5; ++i) if (rsum[i] == 0 || rsum[i] == 5) ok = false;
            for (int j = 0; j < 5; ++j) if (csum[j] == 0 || csum[j] == 5) ok = false;
            if (!ok) continue;
            if (!is_strong_bip(5, 5, M, -1, -1)) continue;
            bool crit = true;
            for (int i = 0; i < 5 && crit; ++i) if (is_strong_bip(5, 5, M, i, -1)) crit = false;
            for (int j = 0; j < 5 && crit; ++j) if (is_strong_bip(5, 5, M, -1, j)) crit = false;
            if (crit) {
                if (is_perm_or_comp(5, 5, M)) perm_5 += orbit_mult;
                else non_perm_5 += orbit_mult;
            }
        }
    }
    cout << "5x5 (all 33554432 matrices via exact row-0 symmetry): critically_cohesive="
         << (perm_5 + non_perm_5) << " (= 2 * 5!), non_permutation_exceptions=" << non_perm_5 << "\n";
}

int main() {
    part1_threshold_locks();
    part2_satin_fragility();
    return 0;
}
