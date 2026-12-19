// Return one full periodic range per cycle. Start at a global maximum.
#include <algorithm>
#include <cmath>
#include <cstddef>
#include <vector>

extern "C" double cyclic4(const double *x, int n) {
  if (n < 2)
    return 0;
  int m = std::max_element(x, x + n) - x;
  std::vector<double> a;
  double damage = 0;
  for (int j = 0; j <= n; j++) {
    double z = x[(m + j) % n];
    size_t k = a.size();
    if (k && z == a.back())
      continue;
    if (k > 1 && (a.back() > a[k - 2]) == (z > a.back()))
      a.pop_back();
    while (a.size() >= 3) {
      k = a.size();
      double lo = a[k - 3], p = a[k - 2], q = a[k - 1];
      double r = std::abs(p - q);
      if (r > std::abs(lo - p) || r > std::abs(q - z))
        break;
      damage += r * r * r * r;
      a.resize(k - 2);
    }
    a.push_back(z);
  }
  if (a.size() == 3) {
    double r = a[0] - a[1];
    damage += r * r * r * r;
  } else if (a.size() != 1)
    return -1;
  return damage;
}
