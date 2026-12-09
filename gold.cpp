#include <cstdio>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

int x_num = 23;
int y_num = x_num + 7;

vector<int> toBits(int n) {
  vector<int> b(5);
  for (int i = 0; i < 5; i++)
    b[i] = (n >> (4 - i)) & 1;
  return b;
}
string str(const vector<int> &v) {
  string s;
  for (int b : v)
    s += char('0' + b);
  return s;
}
vector<int> shiftRight(const vector<int> &s, int t) {
  vector<int> r(31);
  for (int i = 0; i < 31; i++)
    r[i] = s[(i - t + 31) % 31];
  return r;
}
double corr(const vector<int> &a, const vector<int> &b) {
  int m = 0;
  for (int i = 0; i < 31; i++)
    if (a[i] == b[i])
      m++;
  return double(m - (31 - m)) / 31;
}

vector<int> golde(vector<int> x, vector<int> y) {
  vector<int> out(31);
  for (int k = 0; k < 31; k++) {
    out[k] = x[4] ^ y[4];
    int fx = x[3] ^ x[4];
    int fy = y[1] ^ y[4];
    for (int i = 4; i > 0; i--) {
      x[i] = x[i - 1];
      y[i] = y[i - 1];
    }
    x[0] = fx;
    y[0] = fy;
  }
  return out;
}
int main() {
  vector<int> x1 = toBits(x_num);
  vector<int> y1 = toBits(y_num);
  vector<int> g1 = golde(x1, y1);
  cout << "\nПоследовательность Голда:\n" << str(g1) << "\n";

  for (int t = 0; t < 31; t++) {
    vector<int> sh = shiftRight(g1, t);
    double r = corr(g1, sh);
    printf("%5d | %s | %.4f (%d/%d)\n", t, str(sh).c_str(), r,
           int(r * 31 + (r < 0 ? -0.5 : 0.5)), 31);
  }

  vector<int> x2 = toBits(x_num + 1);
  vector<int> y2 = toBits(y_num - 5);
  vector<int> g2 = golde(x2, y2);
  cout << "\nПоследовательность Голда 2:\n" << str(g2) << "\n";
}