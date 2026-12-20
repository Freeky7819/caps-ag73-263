// Preveri dva vzporedna sloja enake velikosti. Fiksira 4-ravnino drugega.
#include <algorithm>
#include <array>
#include <atomic>
#include <iostream>
#include <thread>
#include <vector>
#ifdef _MSC_VER
#include <intrin.h>
int pc(unsigned long long n) { return (int)__popcnt64(n); }
int lsb(unsigned long long n) {
  unsigned long k;
  _BitScanForward64(&k, n);
  return k;
}
#else
int pc(unsigned long long n) { return __builtin_popcountll(n); }
int lsb(unsigned long long n) { return __builtin_ctzll(n); }
#endif
using namespace std;
using U = unsigned long long;
struct Mask {
  U a[4]{};
  void set(int x) { a[x / 64] |= 1ull << (x % 64); }
  bool has(int x) const { return (a[x / 64] >> (x % 64)) & 1; }
  int size() const { return pc(a[0]) + pc(a[1]) + pc(a[2]) + pc(a[3]); }
  void drop(const Mask &b) {
    for (int i = 0; i < 4; i++)
      a[i] &= ~b.a[i];
  }
};
int plus3(int x, int y) {
  int n = 0;
  for (int t = 1; t < 243; t *= 3)
    n += t * ((x / t + y / t) % 3);
  return n;
}
using Byte = unsigned char;
Byte A[243][243], N[243];
Mask full, hit[243];
int Y[3][20], K[3], top, need = 20, sizeA = 41;
struct Stats {
  long long all = 0, c1 = 0, c2 = 0, c3 = 0, tried = 0, passed = 0;
  int peak = 0;
};
struct Search {
  Stats s;
  Byte image[81];
  bool in[243]{};
  void fill(int d, int v) {
    int w = N[v];
    for (int j = 0; j < d; j++) {
      image[d + j] = A[v][image[j]];
      image[2 * d + j] = A[w][image[j]];
    }
  }
  void bind(int d, bool which) {
    for (int j = d; j < 3 * d; j++)
      in[image[j]] = which;
  }
  Mask freepart(int k) {
    Mask t = full;
    for (int j = 0; j < K[k]; j++)
      t.drop(hit[image[Y[k][j]]]);
    return t;
  }
  void offsets(Mask s0, Mask s1, Mask s2) {
    int gap[243], l = 0;
    for (int j = 0; j < 4; j++)
      for (U bits = s0.a[j]; bits; bits &= bits - 1)
        gap[l++] = 64 * j + lsb(bits);
    bind(27, true);
    for (int v = 1; v < 243; v++)
      if (!in[v]) {
        s.tried++;
        int z = 0;
        for (int i = 0; i < l; i++) {
          int p = gap[i];
          z += s1.has(A[p][N[v]]) && s2.has(A[p][v]);
          if (z + l - i - 1 < need)
            break;
        }
        if (need == 14 && z == need) {
          Mask gaps;
          for (int i = 0; i < l; i++) {
            int p = gap[i];
            if (s1.has(A[p][N[v]]) && s2.has(A[p][v]))
              gaps.set(p);
          }
          bool line = false;
          for (int i = 0; i < 243 && !line; i++)
            if (gaps.has(i))
              for (int j = 0; j < i; j++)
                if (gaps.has(j) && gaps.has(N[A[i][j]])) {
                  line = true;
                  break;
                }
          if (line) {
            s.peak++;
            continue;
          }
        }
        if (z >= need) {
          s.passed++;
        }
      }
    bind(27, false);
  }
  void step(int a, int b) {
    image[0] = 0;
    fill(1, a);
    fill(3, b);
    for (int j = 0; j < 9; j++)
      in[image[j]] = true;
    for (int c = 1; c < 243; c++)
      if (!in[c]) {
        fill(9, c);
        bind(9, true);
        Mask base = full;
        for (int j = 0; j < top; j++)
          base.drop(hit[image[Y[0][j]]]);
        s.all += 216;
        if (base.size() >= need)
          for (int d = 1; d < 243; d++)
            if (!in[d]) {
              fill(27, d);
              Mask s0 = base;
              for (int j = top; j < K[0]; j++)
                s0.drop(hit[image[Y[0][j]]]);
              if (s0.size() < need)
                continue;
              s.c1++;
              Mask s1 = freepart(1);
              if (s1.size() < need)
                continue;
              s.c2++;
              Mask s2 = freepart(2);
              if (s2.size() < need)
                continue;
              s.c3++;
              offsets(s0, s1, s2);
            }
        bind(9, false);
      }
    for (int j = 0; j < 9; j++)
      in[image[j]] = false;
  }
};
int main(int argc, char **argv) {
  if (argc != 2 && argc != 3)
    return 1;
  if (argc == 3) {
    sizeA = 42;
    need = atoi(argv[2]) - 84;
    if (need < 14 || need > 16)
      return 1;
  }
  int n = atoi(argv[1]);
  if (n < 1 || n > 16)
    return 1;
  for (int i = 0; i < 243; i++) {
    for (int j = 0; j < 243; j++)
      A[i][j] = plus3(i, j);
    N[i] = A[i][i];
    full.set(i);
  }
  for (int i = 0; i < sizeA; i++) {
    int p;
    if (!(cin >> p) || p < 0 || p >= 243)
      return 1;
    for (int j = 0; j < 243; j++)
      hit[j].set(A[j][p]);
  }
  for (int k = 0; k < 3; k++) {
    if (!(cin >> K[k]) || K[k] < 1 || K[k] > 20)
      return 1;
    for (int j = 0; j < K[k]; j++)
      if (!(cin >> Y[k][j]) || Y[k][j] < 0 || Y[k][j] >= 81)
        return 1;
  }
  while (top < K[0] && Y[0][top] < 27)
    top++;
  vector<pair<int, int>> jobs;
  int x, y;
  while (cin >> x >> y) {
    if (x <= 0 || x >= 243 || y <= 0 || y >= 243 || x == y || x == N[y])
      return 1;
    jobs.emplace_back(x, y);
  }
  vector<Stats> out(jobs.size());
  atomic<int> idx{0};
  vector<thread> workers;
  for (int k = 0; k < n; k++)
    workers.emplace_back([&] {
      while (true) {
        int i = idx.fetch_add(1);
        if (i >= int(jobs.size()))
          break;
        Search w{};
        w.step(jobs[i].first, jobs[i].second);
        out[i] = w.s;
      }
    });
  for (auto &t : workers)
    t.join();
  for (auto w : out)
    cout << w.all << " " << w.c1 << " " << w.c2 << " " << w.c3 << " " << w.tried
         << " " << w.passed << " " << w.peak << "\n";
}
