// Dve polni plasti, skupaj največ 6 izbrisov.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U = uint64_t;
struct Edge {
  U x, y;
};
struct Bucket {
  int n = 0;
  Edge e[6];
};
long long nodes = 0;
int target, budget;
bool split(Bucket *rows, int n, int score, int left) {
  ++nodes;
  if (score >= target)
    return true;
  if (n + score < target || !left)
    return false;
  U used = 0, other = 0;
  int slack = target - score;
  for (int k = 0; k < n; k++) {
    auto &b = rows[k];
    int i = 0;
    for (; i < b.n; i++) {
      Edge v = b.e[i];
      if (!(used & v.x || other & v.y)) {
        used |= v.x;
        other |= v.y;
        break;
      }
    }
    if (i == b.n && !--slack)
      break;
  }
  if (slack > 0)
    return false;
  for (int j = 0; j <= n + score - target; j++) {
    int d = rows[j].n;
    if (d > left)
      continue;
    int add = score + 1 - d;
    U x = 0, y = 0;
    for (int k = 0; k < d; k++) {
      x |= rows[j].e[k].x;
      y |= rows[j].e[k].y;
    }
    int s = 0;
    Bucket next[243];
    for (int k = j + 1; k < n; k++) {
      auto &b = rows[k];
      auto &t = next[s];
      t.n = 0;
      for (int i = 0; i < b.n; i++) {
        Edge v = b.e[i];
        if (!(x & v.x || y & v.y))
          t.e[t.n++] = v;
      }
      if (!t.n)
        add++;
      else if (t.n <= left - d)
        s++;
    }
    if (split(next, s, add, left - d))
      return true;
  }
  return false;
}
int A[243][243], X[22][45], minus3[243];
bool mirrored(int *x, int *y) {
  bool present[243]{};
  for (int i = 0; i < 45; i++)
    present[x[i]] = true;
  for (int i = 0; i < 45; i++) {
    int t = A[x[0]][y[i]];
    bool ok = true;
    for (int j = 0; j < 45; j++)
      if (!present[A[t][minus3[y[j]]]]) {
        ok = false;
        break;
      }
    if (ok)
      return true;
  }
  return false;
}
int main() {
  int m;
  if (!(cin >> target >> budget >> m) || budget < 0 || budget > 6)
    return 1;
  for (int i = 0; i < 243; i++) {
    for (int j = 0; j < 243; j++)
      for (int k = 1; k < 243; k *= 3)
        A[i][j] += k * ((i / k + j / k) % 3);
    minus3[i] = A[i][i];
  }
  for (auto &x : X)
    for (int &p : x)
      if (!(cin >> p) || p < 0 || p >= 243)
        return 1;
  for (int h = 0; h < m; h++) {
    int f[243];
    for (int &p : f)
      if (!(cin >> p) || p < 0 || p >= 243)
        return 1;
    int refl = 0, bad = 0;
    for (int i = 0; i < 22; i++)
      for (int j = 0; j < 22; j++) {
        int *x = X[i], y[45];
        for (int k = 0; k < 45; k++)
          y[k] = f[X[j][k]];
        Bucket b[243], rows[243];
        for (int k = 0; k < 45; k++) {
          auto *a = A[x[k]];
          for (int l = 0; l < 45; l++) {
            Bucket &z = b[a[y[l]]];
            if (z.n < budget)
              z.e[z.n] = {1ull << k, 1ull << l};
            z.n++;
          }
        }
        int n = 0, free = 0;
        for (auto &z : b)
          if (!z.n)
            free++;
          else if (z.n <= budget)
            rows[n++] = z;
        if (free == 22 && mirrored(x, y)) {
          refl++;
          continue;
        }
        sort(rows, rows + n,
             [](const Bucket &a, const Bucket &b) { return a.n < b.n; });
        if (split(rows, n, free, budget)) {
          cout << "? " << h << " " << i << " " << j << " " << free << " " << n
               << endl;
          bad++;
        }
      }
    cout << h << " " << refl << " " << bad << " " << nodes << endl;
  }
}
