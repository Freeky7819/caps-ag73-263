// Vhod tvori pregled.py. Posamezen primerek je štirirazsežna 17-kapa v F3^5.
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <thread>
#include <vector>
#ifdef _MSC_VER
#include <intrin.h>
int pc(unsigned long long n) { return (int)__popcnt64(n); }
int indexbit(unsigned long long n) {
  unsigned long k;
  _BitScanForward64(&k, n);
  return (int)k;
}
#else
int pc(unsigned long long n) { return __builtin_popcountll(n); }
int indexbit(unsigned long long n) { return __builtin_ctzll(n); }
#endif
using namespace std;
using U = unsigned long long;
using Byte = unsigned char;
struct Mask {
  U a[4]{};
  int size() const { return pc(a[0]) + pc(a[1]) + pc(a[2]) + pc(a[3]); }
  bool has(int i) const { return (a[i / 64] >> (i % 64)) & 1; }
  void add(int i) { a[i / 64] |= 1ull << (i % 64); }
  void drop(int i) { a[i / 64] &= ~(1ull << (i % 64)); }
  Mask operator&(const Mask &b) const {
    Mask c;
    for (int i = 0; i < 4; i++)
      c.a[i] = a[i] & b.a[i];
    return c;
  }
  Mask operator|(const Mask &b) const {
    Mask c;
    for (int i = 0; i < 4; i++)
      c.a[i] = a[i] | b.a[i];
    return c;
  }
  Mask operator-(const Mask &b) const {
    Mask c;
    for (int i = 0; i < 4; i++)
      c.a[i] = a[i] & ~b.a[i];
    return c;
  }
};
Byte A[243][243], N[243], P[45];
int id[243];
Mask full, shiftP[243], mir[243], middle[243];
struct Input {
  Byte Y[17], peak;
  vector<pair<int, int>> order;
};
Input jobs[143];
vector<array<Byte, 81>> frames(4077216);
int tab[243][243];
int plus3(int x, int y) {
  int s = 0;
  for (int t = 1; t < 243; t *= 3)
    s += t * ((x / t + y / t) % 3);
  return s;
}
void read_data(const char *path) {
  FILE *f = fopen(path, "rb");
  if (!f)
    abort();
  auto byte = [&]() {
    int a = getc(f);
    if (a < 0)
      abort();
    return a;
  };
  auto word = [&]() {
    int a = byte();
    return a + 256 * byte();
  };
  for (Byte &p : P) {
    p = (Byte)byte();
    if (p >= 243)
      abort();
  }
  for (Input &job : jobs) {
    for (Byte &y : job.Y) {
      y = (Byte)byte();
      if (y >= 81)
        abort();
    }
    job.peak = (Byte)byte();
    int n = word();
    while (n--) {
      int a = byte(), b = byte();
      if (a >= 81 || b >= 81)
        abort();
      job.order.emplace_back(a, b);
    }
  }
  for (auto &row : tab)
    for (int &x : row)
      x = word();
  static_assert(sizeof(frames[0]) == 81);
  if (fread(frames.data(), 81, frames.size(), f) != frames.size() ||
      getc(f) != EOF)
    abort();
  fclose(f);
  for (int i = 0; i < 243; i++) {
    for (int j = 0; j < 243; j++)
      A[i][j] = (Byte)plus3(i, j);
    N[i] = A[i][i];
    full.add(i);
  }
  Mask S = full;
  for (int i = 0; i < 45; i++) {
    id[P[i]] = i;
    for (int j : P)
      S.drop(A[P[i]][N[j]]);
  }
  if (S.size() != 22)
    abort();
  for (int i = 0; i < 243; i++) {
    for (int p : P) {
      shiftP[i].add(A[i][p]);
      mir[i].add(A[i][N[p]]);
    }
    for (int v = 0; v < 243; v++)
      if (S.has(v))
        middle[i].add(A[i][v]);
  }
}
struct Stats {
  long long hits = 0, old = 0, nodes = 0, near = 0, open = 0;
};
struct Search {
  Stats s[3];
  int Y[17], d, p1, p2, base;
  long long count = 0;
  Mask pool;
  bool fresh;
  Mask row(int v) const {
    Mask t = shiftP[v];
    if (d >= 1)
      t.drop(A[v][p1]);
    if (d >= 2)
      t.drop(A[v][p2]);
    return t;
  }
  // Zgornja meja prek disjunktnih premic.
  int upper(Mask B) {
    int n = B.size();
    for (int i = 0; i < 243; i++)
      if (B.has(i)) {
        for (int j = i + 1; j < 243; j++)
          if (B.has(j)) {
            int t = N[A[i][j]];
            if (B.has(t)) {
              B.drop(i);
              B.drop(j);
              B.drop(t);
              n--;
              break;
            }
          }
      }
    return n;
  }
  void visit(Mask H, Mask L) {
    Stats &st = s[d];
    st.nodes++;
    int extra = H.size() - (18 + d);
    int need = max(17, 40 - extra);
    int l = L.size(), cost[243], mx = 0;
    for (int i = 0; i < 243; i++)
      if (L.has(i)) {
        int c = (row(i) & H).size();
        if (c > extra) {
          L.drop(i);
          if (--l < need)
            return;
        } else {
          cost[i] = c;
          mx = max(mx, c);
        }
      }
    if (l < need)
      return;
    // B vključuje Y. Po izbiri v se ustrezna mesta odstranijo iz H.
    for (int k = mx; k >= 1; k--)
      for (int i = 0; i < 243; i++)
        if (L.has(i) && cost[i] == k) {
          if (l >= 40 - extra + k)
            visit(H - row(i), L);
          L.drop(i);
          if (--l < need)
            return;
        }
    if (upper(L) + H.size() < 58 + d || upper(H) < 18 + d ||
        upper(H) + l < 58 + d)
      return;
    for (int p : P) {
      int u = A[p][Y[0]];
      if ((L - mir[u]).size() + (H - middle[u]).size() <= 19) {
        st.near++;
        return;
      }
    }
    st.open++;
  }
  void test(int drops, int x, int y, Mask H) {
    d = drops;
    p1 = x;
    p2 = y;
    if (H.size() < 18 + d)
      return;
    s[d].hits++;
    if (d < 2 && H.size() >= 20)
      s[d].old++;
    if (fresh) {
      pool = full;
      for (int i = 0; i < 17; i++)
        for (int j = 0; j < i; j++)
          pool.drop(N[A[Y[i]][Y[j]]]);
      fresh = false;
    }
    visit(H, pool);
  }
  void frame(const array<Byte, 81> &m, const Input &job) {
    int r = tab[m[1]][m[3]];
    for (auto [i, j] : job.order)
      if (tab[m[i]][m[j]] < r)
        return;
    count++;
    Mask once, two, three;
    for (int i = 0; i < 17; i++) {
      int y = Y[i] = m[job.Y[i]];
      Mask q = shiftP[y];
      three = three | (two & q);
      two = two | (once & q);
      once = once | q;
    }
    Mask H = full - once;
    base = H.size();
    fresh = true;
    if (base >= 18)
      test(0, 0, 0, H);
    if (three.size() > 223 && two.size() > 224)
      return;
    Mask one = once - two;
    int n[45]{}, mx = 0;
    for (int y : Y) {
      Mask B = one & shiftP[y];
      for (int k = 0; k < 4; k++)
        for (U bits = B.a[k]; bits; bits &= bits - 1) {
          int z = k * 64 + indexbit(bits);
          int i = id[A[z][N[y]]];
          mx = max(mx, ++n[i]);
        }
    }
    if (base + mx < 19 && base + 2 * mx + job.peak < 20)
      return;
    Mask from[45];
    int idx[45], l = 0;
    for (int i = 0; i < 45; i++) {
      if (base + n[i] < 19 && base + n[i] + mx + job.peak < 20)
        continue;
      int x = P[i];
      for (int y : Y)
        from[i].add(A[x][y]);
      if (base + n[i] >= 19)
        test(1, x, 0, H | (one & from[i]));
      idx[l++] = i;
    }
    Mask twice = two - three;
    for (int a = 0; a < l; a++)
      for (int b = 0; b < a; b++) {
        int i = idx[a], j = idx[b];
        int left = 20 - base - n[i] - n[j];
        if (left > job.peak)
          continue;
        Mask both = twice & from[i] & from[j];
        if (both.size() >= left)
          test(2, P[i], P[j], H | both | (one & (from[i] | from[j])));
      }
  }
};
int main(int argc, char **argv) {
  if (argc != 3)
    return 1;
  int n = atoi(argv[2]);
  if (n < 1 || n > 32)
    return 2;
  read_data(argv[1]);
  atomic<int> next{0};
  vector<thread> workers;
  mutex lock;
  for (int k = 0; k < n; k++)
    workers.emplace_back([&] {
      while (true) {
        int i = next.fetch_add(1);
        if (i >= 143)
          break;
        Search x;
        for (auto &m : frames)
          x.frame(m, jobs[i]);
        lock_guard<mutex> guard(lock);
        printf("%d %lld", i, x.count);
        for (auto &a : x.s)
          printf(" %lld %lld %lld %lld %lld", a.hits, a.old, a.nodes, a.near,
                 a.open);
        printf("\n");
        fflush(stdout);
      }
    });
  for (auto &w : workers)
    w.join();
}
