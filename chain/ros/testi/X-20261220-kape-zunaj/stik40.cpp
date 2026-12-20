// Dve 40-kapi v predpisani mreži s skupno celico 16 ali več.
#define main presek_original_main
#include "presek.cpp"
#undef main
#include <set>

using Perm = array<int, 81>;
using Key = array<unsigned char, 24>;
using Grid = array<int, 3>;
int delta40[81][81];
int plus40(int x, int y) { return delta40[x][delta40[0][y]]; }
int pop40(M &m) {
  int i = m.first();
  m.drop(i);
  return i;
}

struct Axes40 {
  bool pp17 = false;
  Axis x;
  vector<Perm> group;
  vector<Grid> grids;
  int small[21]{}, big[21]{};
  bool sought[21]{};
  int last = 0;
  set<Key> left[21], right[21];

  // Premik po strigu. Prva točka manjše celice je 0.
  bool first(int n) const {
    for (int i = 0; i < n; ++i)
      for (const auto &g : group) {
        int seq[5]{};
        bool tied = false;
        for (int j = 0; j < n; ++j)
          if (i != j) {
            int v = seq[j] = delta40[g[small[j]]][g[small[i]]];
            if (v < small[1])
              return false;
            if (v == small[1])
              tied = true;
          }
        if (n > 2 && tied) {
          sort(seq, seq + n);
          if (lexicographical_compare(seq, seq + n, small, small + n))
            return false;
        }
      }
    return true;
  }
  Key norm(const Perm &g, int n, int b) const {
    Key best;
    best.fill(255);
    for (int i = 0; i < n; ++i) {
      int p = g[small[i]];
      Key k{};
      for (int j = 0; j < n; ++j)
        k[j] = delta40[g[small[j]]][p];
      sort(k.begin(), k.begin() + n);
      if (lexicographical_compare(best.begin(), best.begin() + n, k.begin(),
                                  k.begin() + n))
        continue;
      for (int j = 0; j < b; ++j)
        k[n + j] = plus40(g[big[j]], p);
      sort(k.begin() + n, k.begin() + n + b);
      if (k < best)
        best = k;
    }
    return best;
  }
  void collect(int n, int b) {
    Key base = norm(group[0], n, b);
    if (right[n].count(base))
      return;
    left[n].insert(base);
    for (const Perm &g : group)
      right[n].insert(norm(g, n, b));
  }
  void choose(int b, int r, M pool, int n) {
    if (!r) {
      collect(n, b);
      return;
    }
    while (pool.size() >= r) {
      int y = pop40(pool);
      M c = pool;
      for (int j = 0; j < b; ++j)
        c.drop(third[y][big[j]]);
      if (c.size() + 1 < r)
        continue;
      big[b] = y;
      choose(b + 1, r - 1, c, n);
    }
  }
  void extend(int n, M C, M B) {
    if (n >= 2 && n <= 5 && !first(n))
      return;
    int need = 40 - x.n - n;
    if (sought[n] && B.size() >= need)
      choose(0, need, B, n);
    if (n >= last)
      return;
    while (!C.empty()) {
      int y = pop40(C);
      M b = B - x.ban[y];
      if (b.size() < 40 - x.n - last)
        continue;
      M c = C;
      for (int j = 0; j < n; ++j)
        c.drop(third[y][small[j]]);
      small[n] = y;
      extend(n + 1, c, b);
    }
  }
  static Axis make(const Key &k, int off, int n) {
    Axis a{};
    a.n = n;
    for (int i = 0; i < n; ++i) {
      a.el[i] = k[i + off];
      for (int j = 0; j < 81; ++j)
        a.ban[j].add(third[j][a.el[i]]);
    }
    return a;
  }
  Pair expand(const Key &k, int n, bool rev) const {
    Pair p{make(k, n, 40 - x.n - n), make(k, 0, n)};
    if (rev)
      swap(p.a, p.b);
    return p;
  }

  // Iz kake celice moramo izbrati k[i] točk.
  // Vsaka točka mora pustiti vsaj k[j] sosedov v vsakem drugem delu.
  static bool filter(Cells &pool, const int k[], const Search &s) {
    for (int i = 0; i < 4; i++) {
      int cnt = 0;
      M left = pool[i];
      while (!left.empty()) {
        int x = pop40(left);

        for (M t = left; !t.empty();) {
          int y = pop40(t), z = third[x][y];
          if (t.has(z)) {
            left.drop(y);
            left.drop(z);
            if (pool[i].size() - ++cnt < k[i])
              return false;
            break;
          }
        }
      }
    }
    bool changed;
    do {
      changed = false;
      for (int j = 0; j < 4; j++)
        if (k[j]) {
          for (int i = 0; i < 4; i++)
            if (i != j && k[i]) {
              const Axis &edge = *s.edges[i][j];
              if (pool[j].size() >= edge.n + k[j])
                continue;
              for (M q = pool[i]; !q.empty();) {
                int x = pop40(q);
                if ((pool[j] - edge.ban[x]).size() < k[j]) {
                  pool[i].drop(x);
                  changed = true;
                  if (pool[i].size() < k[i])
                    return false;
                }
              }
            }
        }
    } while (changed);
    return true;
  }
  void test(Grid g, int row2, int col2) {
    int b = g[0], c = g[1], d = g[2], a = x.n;
    int p = min(b, 40 - a - b), q = min(c, 40 - a - c);
    if (left[q].size() * right[p].size() < left[p].size() * right[q].size()) {
      swap(b, c);
      swap(row2, col2);
      swap(p, q);
    }
    int k[] = {d, row2 - c - d, col2 - b - d, a + b + c + d + 22 - row2 - col2};
    for (int z : k)
      if (z < 0 || z > 20)
        abort();
    Search s;
    s.need = 22 + a;
    s.missing = 0;
    vector<Pair> compact;
    for (const auto &kl : left[p])
      compact.push_back(expand(kl, p, b == p));
    for (const auto &kr : right[q]) {
      Pair r = expand(kr, q, c == q);
      for (const Pair &l : compact) {

        const Axis &y = l.a, &z = l.b, &u = r.a, &v = r.b;
        if (y.n != b || u.n != c)
          abort();
        Cells pool;
        pool[3] = freecell(y, u);
        if (pool[3].size() < k[3])
          continue;
        pool[1] = freecell(y, v);
        if (pool[1].size() < k[1])
          continue;
        pool[2] = freecell(z, u);
        if (pool[2].size() < k[2])
          continue;
        pool[0] = freecell(z, v);
        if (pool[0].size() < k[0])
          continue;

        s.edge(0, 1, u, u.n + k[0] + k[1]);
        s.edge(2, 3, v, v.n + k[2] + k[3]);
        s.edge(0, 2, y, y.n + k[0] + k[2]);
        s.edge(1, 3, z, z.n + k[1] + k[3]);
        s.edge(0, 3, x, a + k[0] + k[3]);
        s.edge(1, 2, x, a + k[1] + k[2]);
        if (!filter(pool, k, s))
          continue;
        s.passed++;
        s.missing = 0;
        if (s.walk(pool, {}, 0)) {
          if ((a == 16 || (a == 17 && pp17)) && s.witness(x, y, z, u, v)) {
            s.near++;
            if (!s.walk(pool, {}, 0))
              continue;
          }
          s.open++;
        }
      }
    }
    cout << a << " " << g[0] << " " << g[1] << " " << g[2] << " "
         << left[p].size() << " " << right[q].size() << " " << s.passed << " "
         << s.nodes << " ";
    if (a == 16 || (a == 17 && pp17))
      cout << s.near << " ";
    cout << s.open << endl;
  }
  void run(int row2, int col2) {
    x.read();
    int n;
    cin >> n;
    if (!cin || n <= 0 || x.n < 16 || x.n > 19)
      abort();
    group.resize(n);
    for (auto &g : group)
      for (int &i : g) {
        cin >> i;
        if (i < 0 || i >= 81)
          abort();
      }
    cin >> n;
    if (n <= 0)
      abort();
    grids.resize(n);
    for (auto &g : grids) {
      cin >> g[0] >> g[1] >> g[2];
      if (!cin)
        abort();
      for (int b : {g[0], g[1]}) {
        int r = min(b, 40 - x.n - b);
        if (r <= 0 || r > 11)
          abort();
        sought[r] = true;
        last = max(last, r);
      }
    }
    M c = all;
    c.drop(0);
    extend(1, c, all - x.ban[0]);
    for (Grid g : grids)
      test(g, row2, col2);
  }
};
void init40() {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  for (int i = 0; i < 81; ++i) {
    all.add(i);
    for (int j = 0; j < 81; ++j)
      for (int p = 1; p < 81; p *= 3) {
        third[i][j] += p * ((6 - i / p % 3 - j / p % 3) % 3);
        delta40[i][j] += p * ((3 + i / p % 3 - j / p % 3) % 3);
      }
  }
}
#ifndef SKIP_MAIN40
int main(int argc, char **argv) {
  init40();
  target = 102;
  for (int i = 0; i < 81; i++)
    for (int j = 0; j < 81; j++) {
      for (int t = 1; t < 81; t *= 3)
        sc[i][j] += i / t % 3 * (j / t % 3);
      sc[i][j] %= 3;
    }
  Axes40 work;
  string kind = argc > 1 ? argv[1] : "PP";
  if (kind == "PPD") {
    work.pp17 = true;
    kind = "PP";
  }
  if (argc > 2 || kind.size() != 2 ||
      kind.find_first_not_of("PQ") != string::npos)
    return 1;
  work.run(kind[0] == 'P' ? 40 : 39, kind[1] == 'P' ? 40 : 39);
  return 0;
}
#endif
