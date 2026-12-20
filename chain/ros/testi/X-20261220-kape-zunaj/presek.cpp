// Presek dveh hiperravnin. Legi obeh osi sta že izbrani.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
#ifdef _MSC_VER
#include <intrin.h>
int pc(unsigned long long n) { return (int)__popcnt64(n); }
int bit(unsigned long long n) {
  unsigned long k;
  _BitScanForward64(&k, n);
  return (int)k;
}
#else
int pc(unsigned long long n) { return __builtin_popcountll(n); }
int bit(unsigned long long n) { return __builtin_ctzll(n); }
#endif
using namespace std;
using U = unsigned long long;
struct M {
  U a = 0, b = 0;
  int size() const { return pc(a) + pc(b); }
  int first() const { return a ? bit(a) : 64 + bit(b); }
  bool empty() const { return !(a | b); }
  void add(int i) {
    if (i < 64)
      a |= 1ull << i;
    else
      b |= 1ull << (i - 64);
  }
  void drop(int i) {
    if (i < 64)
      a &= ~(1ull << i);
    else
      b &= ~(1ull << (i - 64));
  }
  bool has(int i) const { return i < 64 ? (a >> i) & 1 : (b >> (i - 64)) & 1; }
  M operator&(M y) const { return {a & y.a, b & y.b}; }
  M operator-(M y) const { return {a & ~y.a, b & ~y.b}; }
  M operator|(M y) const { return {a | y.a, b | y.b}; }
};
using Cells = array<M, 4>;
int third[81][81], sc[81][81];
M all;
int target = 103;
struct Axis {
  int n = 0;
  M ban[81];
  int el[20];
  void read() {
    if (!(cin >> n) || n < 1 || n > 20)
      abort();
    M unique;
    for (int j = 0; j < n; j++) {
      int u;
      if (!(cin >> u) || u < 0 || u >= 81 || unique.has(u))
        abort();
      unique.add(u);
      el[j] = u;
      for (int i = 0; i < 81; i++)
        ban[i].add(third[i][u]);
    }
  }
};
struct Pair {
  Axis a, b;
};
M freecell(const Axis &a, const Axis &b) {
  M t = all;
  for (int i = 0; i < a.n; i++)
    t = t - b.ban[a.el[i]];
  return t;
}
struct Search {
  int limit = 20;
  int need, lim[4][4];
  long long nodes = 0, near = 0, passed = 0, open = 0;
  const Axis *edges[4][4]{};
  Cells found;
  void edge(int a, int b, const Axis &z, int maxsize) {
    edges[a][b] = edges[b][a] = &z;
    lim[a][b] = lim[b][a] = maxsize - z.n;
  }
  // Od prvega zadetka do preverljive priče s 112 točkami.
  using Plane = array<M, 3>;
  using Space = array<M, 9>;
  static int neg(int a) { return (3 - a) % 3; }
  static int level(int a, int b) { return (6 - a - b) % 3; }
  static int cell(int a, int b) {
    return 3 * level(a / 3, b / 3) + level(a % 3, b % 3);
  }
  static void fill(M &t, const Axis &a) {
    for (int i = 0; i < a.n; i++)
      t.add(a.el[i]);
  }
  static bool iscap(const Space &h, int n) {
    int cnt = 0;
    for (int i = 0; i < 9; i++) {
      cnt += h[i].size();
      for (M a = h[i]; !a.empty();) {
        int x = a.first();
        a.drop(x);
        for (int j = i; j < 9; j++)
          for (M b = (i == j ? a : h[j]); !b.empty();) {
            int y = b.first();
            b.drop(y);
            if (h[cell(i, j)].has(third[x][y]))
              return false;
          }
      }
    }
    return cnt == n;
  }
  Cells outside;
  int missing = 0;
  bool recover(const Space &k, Space &hill) {
    // Vsak predlog, tudi neuspešna rekonstrukcija, prestane neodvisni iscap.
    int incidence[9][81]{};
    int cnt = 0;
    for (int a = 0; a < 9; a++)
      for (int b = 0; b < 81; b++) {
        if (a * 81 + b == 0)
          continue;
        int v = 81 * a + b;
        while (v % 3 == 0)
          v /= 3;
        if (v % 3 != 1)
          continue;
        int levels[3]{};
        for (int i = 0; i < 9; i++)
          for (M z = k[i]; !z.empty();) {
            int x = z.first();
            z.drop(x);
            levels[(sc[a][i] + sc[b][x]) % 3]++;
          }
        for (int i = 0; i < 3; i++)
          if (levels[i] <= 22) {
            cnt++;
            for (int j = 0; j < 9; j++)
              for (int h = 0; h < 81; h++)
                if ((sc[a][j] + sc[b][h]) % 3 == i)
                  incidence[j][h]++;
          }
      }
    if (cnt != 56)
      return false;
    hill = {};
    for (int i = 0; i < 9; i++)
      for (int x = 0; x < 81; x++)
        if (incidence[i][x] == 11)
          hill[i].add(x);
    return iscap(hill, 112);
  }
  vector<Space> cache;
  void outside_of(const Space &k, const Space &hill) {
    missing = target - 83;
    for (int i : {0, 1, 2, 3, 6})
      missing -= (k[i] - hill[i]).size();
    for (int i = 0; i < 4; i++)
      outside[i] = all - hill[4 + 3 * (i / 2) + i % 2];
  }
  bool witness(const Axis &x, const Axis &y, const Axis &z, const Axis &u,
               const Axis &v) {
    Space k{};
    fill(k[0], x);
    fill(k[1], y);
    fill(k[2], z);
    fill(k[3], u);
    fill(k[6], v);
    for (int i = 0; i < 4; i++)
      k[4 + 3 * (i / 2) + i % 2] = found[i];
    // Dopolni prvo vrstico in poišči najpogostejše središče sekant.
    Plane p = {all, all, all};
    int cnt[9][81]{}, mx = 0, c = 0, t = 0;
    for (int i = 0; i < 9; i++)
      for (M a = k[i]; !a.empty();) {
        int e = a.first();
        a.drop(e);
        for (int j = i; j < 9; j++)
          for (M b = (i == j ? a : k[j]); !b.empty();) {
            int h = b.first();
            b.drop(h);
            int q = cell(i, j), r = third[e][h];
            if (j < 3)
              p[q].drop(r);
            if (q >= 3 && ++cnt[q][r] > mx) {
              mx = cnt[q][r];
              c = q;
              t = r;
            }
          }
      }
    if (c < 3)
      c = 3;
    Space hill{};
    for (int i = 0; i < 3; i++) {
      hill[i] = p[i];
      hill[3 * (c / 3) + i] = all;
      for (M a = p[i]; !a.empty();) {
        int e = a.first();
        a.drop(e);
        hill[cell(i, c)].add(third[e][t]);
      }
    }
    for (int i = 0; i < 3; i++)
      for (M a = p[i]; !a.empty();) {
        int e = a.first();
        a.drop(e);
        for (int j = 3 * neg(c / 3); j < 3 * neg(c / 3) + 3; j++)
          for (M b = hill[j]; !b.empty();) {
            int h = b.first();
            b.drop(h);
            hill[cell(i, j)].drop(third[e][h]);
          }
      }
    if (!iscap(hill, 112) && !recover(k, hill))
      return false;
    if (limit == 20 && cache.size() < 1024)
      cache.push_back(hill);
    outside_of(k, hill);
    return true;
  }
  bool possible(const Cells &pool, const Cells &kept, int sum) {
    int avail[4], s[4], k = 0;
    for (int i = 0; i < 4; i++) {
      s[i] = kept[i].size();
      avail[i] = min(limit, s[i] + pool[i].size());
      k += avail[i];
    }
    if (k < need)
      return false;
    for (int i = 0; i < 4; i++)
      for (int j = 0; j < i; j++) {
        if (s[i] + s[j] > lim[i][j])
          return false;
        if (k - avail[i] - avail[j] + lim[i][j] < need)
          return false;
      }
    for (int j = 1; j < 4; j++) {
      int u = j == 1 ? 2 : 1, v = 6 - u - j;
      if (min(lim[0][j], avail[0] + avail[j]) +
              min(lim[u][v], avail[u] + avail[v]) <
          need)
        return false;
    }
    return sum <= need;
  }
  // Razbijemo na klike grafa sporov. V vsaki lahko izberemo največ eno točko.
  int cover(Cells pool, int stop) {
    int cnt = 0;
    for (int i = 0; i < 4; i++)
      while (!pool[i].empty()) {
        if (++cnt >= stop)
          return cnt;
        int x = pool[i].first();
        pool[i].drop(x);
        int point[4];
        point[i] = x;
        for (int j = i + 1; j < 4; j++) {
          M can = pool[j];
          for (int k = i; k < j; k++)
            if (point[k] >= 0)
              can = can & edges[k][j]->ban[point[k]];
          if (can.empty())
            point[j] = -1;
          else {
            point[j] = can.first();
            pool[j].drop(point[j]);
          }
        }
      }
    return cnt;
  }
  bool walk(Cells pool, Cells kept, int used) {
    nodes++;
    if (missing > 0) {
      int can = 0, have = 0;
      for (int i = 0; i < 4; i++) {
        can += (outside[i] & pool[i]).size();
        have += (outside[i] & kept[i]).size();
      }
      if (can + have < missing || have + need - used < missing)
        return false;
      if (have + need - used == missing)
        for (int i = 0; i < 4; i++)
          pool[i] = pool[i] & outside[i];
      if (cover({pool[0] & outside[0], pool[1] & outside[1],
                 pool[2] & outside[2], pool[3] & outside[3]},
                missing - have) < missing - have)
        return false;
    }
    if (!possible(pool, kept, used))
      return false;
    if (used == need) {
      found = kept;
      return true;
    }
    for (int i = 0; i < 4; i++) {
      if (kept[i].size() == limit)
        pool[i] = {};
      for (int j = 0; j < 4; j++)
        if (j != i && kept[i].size() + kept[j].size() == lim[i][j])
          pool[i] = pool[j] = {};
    }
    if (cover(pool, need - used) < need - used)
      return false;
    int best = -1, I = -1, X = -1;
    for (int i = 0; i < 4; i++) {
      for (M q = pool[i]; !q.empty();) {
        int x = q.first();
        q.drop(x);
        int deg = 0;
        for (int j = 0; j < 4; j++)
          if (j != i)
            deg += (pool[j] & edges[i][j]->ban[x]).size();
        if (deg > best) {
          best = deg;
          I = i;
          X = x;
        }
      }
    }
    if (I < 0)
      return false;
    pool[I].drop(X);
    Cells smaller = pool;
    for (int j = 0; j < 4; j++)
      if (j != I)
        smaller[j] = pool[j] - edges[I][j]->ban[X];
    for (M q = kept[I]; !q.empty();) {
      int u = q.first();
      q.drop(u);
      smaller[I].drop(third[u][X]);
    }
    kept[I].add(X);
    if (walk(smaller, kept, used + 1))
      return true;
    kept[I].drop(X);
    return walk(pool, kept, used);
  }
  bool test(const Axis &x, const Axis &y, const Axis &z, const Axis &u,
            const Axis &v, int d) {
    limit = (d <= 2 ? 16 : 20);
    int left = x.n + y.n + z.n, right = x.n + u.n + v.n;
    need = target - left - right + x.n;
    Cells pool = {freecell(z, v), freecell(y, v), freecell(z, u),
                  freecell(y, u)};
    edge(0, 1, u, limit == 16 ? (d ? 39 : 36) : (left == 42 ? 41 : 42));
    edge(2, 3, v, limit == 16 ? (d ? 39 : 36) : (left == 42 ? 41 : 42));
    edge(0, 2, y, limit == 16 || right == 42 ? 41 : 42);
    edge(1, 3, z, limit == 16 || right == 42 ? 41 : 42);
    edge(0, 3, x, limit == 16 ? 41 : 42);
    edge(1, 2, x, limit == 16 ? 41 : 42);
    if (target <= 102) {
      edge(0, 1, u, 45);
      edge(2, 3, v, 45);
      edge(0, 2, y, 45);
      edge(1, 3, z, 45);
      edge(0, 3, x, 45);
      edge(1, 2, x, 45);
    }
    if (!possible(pool, {}, 0))
      return false;
    passed++;
    missing = 0;
    if (!cache.empty()) {
      Space k{};
      fill(k[0], x);
      fill(k[1], y);
      fill(k[2], z);
      fill(k[3], u);
      fill(k[6], v);
      for (auto it = cache.rbegin(); it != cache.rend(); it++) {
        if ((k[3] - (*it)[3]).size() + (k[6] - (*it)[6]).size() > 1)
          continue;
        if ((k[1] - (*it)[1]).size() + (k[2] - (*it)[2]).size() +
                (k[0] - (*it)[0]).size() >
            1)
          continue;
        outside_of(k, *it);
        if (!walk(pool, {}, 0)) {
          near++;
          return false;
        }
        missing = 0;
        break;
      }
    }
    if (!walk(pool, {}, 0))
      return false;
    if (!witness(x, y, z, u, v))
      return true;
    near++;
    return walk(pool, {}, 0);
  }
};
int main(int argc, char **argv) {
  if (argc == 2 && string(argv[1]) == "102")
    target = 102;
  else if (argc == 2 && string(argv[1]) == "101")
    target = 101;
  else if (argc == 2 && string(argv[1]) == "100")
    target = 100;
  else if (argc == 2 && string(argv[1]) == "98")
    target = 98;
  else if (argc != 1)
    return 1;
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  for (int i = 0; i < 81; i++) {
    all.add(i);
    for (int j = 0; j < 81; j++) {
      int s = 0;
      for (int t = 1; t < 81; t *= 3)
        s += t * ((6 - i / t % 3 - j / t % 3) % 3);
      third[i][j] = s;
      for (int t = 1; t < 81; t *= 3)
        sc[i][j] += i / t % 3 * (j / t % 3);
      sc[i][j] %= 3;
    }
  }
  int idx, d, l, r;
  while (cin >> idx >> d >> l >> r) {
    if (l < 1 || r < 1)
      abort();
    if (target == 103) {
      if (d != 0 && d != 2 && d != 4242 && d != 4241 && d != 4141)
        abort();
    } else if (d / 100 < 41 || d / 100 > 45 || d % 100 < 41 || d % 100 > 45)
      abort();
    Axis x;
    x.read();
    vector<Pair> L(l), R(r);
    for (auto &q : L) {
      q.a.read();
      q.b.read();
      if (q.a.n + q.b.n + x.n != (d <= 2 ? 45 - d : d / 100))
        abort();
    }
    for (auto &q : R) {
      q.a.read();
      q.b.read();
      if (q.a.n + q.b.n + x.n != (d <= 2 ? 41 : d % 100))
        abort();
    }
    Search work;
    for (int i = 0; i < l; i++)
      for (int j = 0; j < r; j++)
        if (work.test(x, L[i].a, L[i].b, R[j].a, R[j].b, d)) {
          work.open++;
          if (work.open <= 2) {
            cerr << "OSTANE " << idx << " " << d << " " << i << " " << j;
            for (M z : work.found)
              cerr << " " << z.a << " " << z.b;
            cerr << endl;
          }
          if (work.open >= 5)
            return 4;
        }
    cout << idx << " " << d << " " << l << " " << r << " " << (long long)l * r
         << " " << work.passed << " " << work.nodes << " " << work.near << " "
         << work.open << endl;
  }
  return 0;
}
