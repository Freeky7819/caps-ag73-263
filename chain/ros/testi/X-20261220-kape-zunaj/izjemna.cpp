// Seštevek Δ in P z do tremi izbrisi. Vhod ustvari delta100.py.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#ifdef _MSC_VER
#include <intrin.h>
int pc(uint64_t u) { return (int)__popcnt64(u); }
#else
int pc(uint64_t u) { return __builtin_popcountll(u); }
#endif
using namespace std;
using B = unsigned char;
using U = uint64_t;
B tab[243][243], A[243][243], N[243], P[45], Y[42], q[255][2];
U sums[3][243];
int need;
long long frames = 0, passed = 0, checked = 0, tested = 0, nodes = 0,
          opened = 0;
bool walk(U *rows, int n, int s, int left) {
  ++nodes;
  if (s >= need)
    return true;
  if (n + s < need || !left)
    return false;
  U used = 0;
  int width = s;
  for (int i = 0; i < n; i++) {
    U z = rows[i] & ~used;
    if (z)
      used |= z & (-z);
    else
      width++;
  }
  if (width < need)
    return false;
  for (int j = 0; j <= n + s - need; j++) {
    U x = rows[j];
    int d = pc(x);
    if (d > left)
      continue;
    int score = s + 1 - d;
    U next[243];
    int k = 0;
    for (int i = j + 1; i < n; i++) {
      U z = rows[i] & ~x;
      if (!z)
        score++;
      else if (pc(z) <= left - d)
        next[k++] = z;
    }
    if (walk(next, k, score, left - d))
      return true;
  }
  return false;
}
void test(const B *L) {
  bool used[243]{};
  for (int i = 0; i < 81; i++)
    used[L[i]] = true;
  for (auto &t : sums)
    fill(t, t + 243, 0);
  for (int j : Y) {
    auto &t = sums[j / 81];
    auto &a = A[L[j % 81]];
    for (int i = 0; i < 45; i++)
      t[a[P[i]]] |= 1ull << i;
  }
  int ht[243], m = 0;
  for (int i = 0; i < 243; i++)
    if (pc(sums[0][i]) <= 3)
      ht[m++] = i;
  for (int v = 1; v < 243; v++)
    if (!used[v]) {
      checked++;
      U rows[243];
      int c[4]{}, n = 0;
      auto &neg = A[N[v]], &pos = A[v];
      for (int j = 0; j < m; j++) {
        int i = ht[j];
        U z = sums[0][i] | sums[1][neg[i]] | sums[2][pos[i]];
        int k = pc(z);
        if (k > 3)
          continue;
        c[k]++;
        if (z)
          rows[n++] = z;
      }
      if (c[0] < need && c[0] + c[1] < need + 1 &&
          c[0] + c[1] + c[2] < need + 2 && n + c[0] < need + 3)
        continue;
      tested++;
      if (walk(rows, n, c[0], 3)) {
        opened++;
        if (opened < 4)
          cerr << frames << " " << v << " " << n << " " << c[0] << endl;
      }
    }
}
int main(int argc, char **argv) {
  if (argc != 3)
    return 1;
  need = atoi(argv[2]) - 87;
  if (need < 11 || need > 13)
    return 1;
  ifstream f(argv[1], ios::binary);
  auto read = [&](void *p, int n) {
    if (!f.read((char *)p, n))
      exit(2);
  };
  for (int i = 0; i < 243; i++) {
    for (int j = 0; j < 243; j++)
      for (int t = 1; t < 243; t *= 3)
        A[i][j] += t * ((i / t + j / t) % 3);
    N[i] = A[i][i];
  }
  B n, L[81];
  read(P, 45);
  read(Y, 42);
  read(&n, 1);
  read(q, n * 2);
  read(tab, sizeof(tab));
  for (int i : P)
    if (i >= 243)
      return 1;
  for (int i : Y)
    if (i >= 243)
      return 1;
  for (int i = 0; i < n; i++)
    if (q[i][0] >= 81 || q[i][1] >= 81)
      return 1;
  for (int i = 0; i < 4077216; i++) {
    read(L, 81);
    frames++;
    for (int j : L)
      if (j >= 243)
        return 1;
    int score = tab[L[1]][L[3]];
    bool keep = true;
    for (int k = 0; k < n; k++)
      if (tab[L[q[k][0]]][L[q[k][1]]] < score) {
        keep = false;
        break;
      }
    if (!keep)
      continue;
    passed++;
    test(L);
  }
  if (f.peek() != EOF)
    return 3;
  cout << frames << " " << passed << " " << checked << " " << tested << " "
       << nodes << " " << opened << endl;
  return opened ? 4 : 0;
}
