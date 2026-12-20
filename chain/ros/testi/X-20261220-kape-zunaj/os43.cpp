// Presek velikosti 18 med slojema velikosti 43 in 40.
#define SKIP_MAIN40
#include "stik40.cpp"

int main() {
  init40();
  target = 102;
  for (int i = 0; i < 81; ++i)
    for (int j = 0; j < 81; ++j) {
      for (int p = 1; p < 81; p *= 3)
        sc[i][j] += i / p % 3 * (j / p % 3);
      sc[i][j] %= 3;
    }
  Axes40 b;
  b.x.read();
  int n;
  cin >> n;
  if (!cin || b.x.n != 18 || n <= 0)
    abort();
  b.group.resize(n);
  for (auto &g : b.group)
    for (int &i : g) {
      cin >> i;
      if (i < 0 || i >= 81)
        abort();
    }
  cin >> n;
  if (!cin || n <= 0)
    abort();
  vector<Pair> L(n);
  for (auto &l : L) {
    l.a.read();
    l.b.read();
    if (l.a.n + l.b.n != 25)
      abort();
  }
  int start, stop;
  cin >> start >> stop;
  if (!cin || start < 0 || stop > n || start >= stop)
    abort();
  for (int i = 2; i <= 11; ++i)
    b.sought[i] = true;
  b.last = 11;
  M c = all;
  c.drop(0);
  b.extend(1, c, all - b.x.ban[0]);
  long long pairs = 0;
  for (int j = 2; j <= 11; j++)
    pairs += b.right[j].size();
  for (int i = start; i < stop; i++) {
    Search s;
    const auto &l = L[i];
    for (int j = 2; j <= 11; j++) {
      for (const auto &p : b.right[j]) {
        auto r = b.expand(p, j, false);
        if (s.test(b.x, l.a, l.b, r.a, r.b, 4340)) {
          s.open++;
          if (s.open >= 3)
            return 5;
        }
      }
    }
    cout << i << " " << pairs << " " << s.passed << " " << s.nodes << " "
         << s.near << " " << s.open << endl;
  }
  return 0;
}
