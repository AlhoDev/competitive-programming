// Distinct Numbers
// CSES — https://cses.fi/problemset/task/1621
// Tópico: Set

#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;

    set<int> valores;

    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        valores.insert(x);
    }

    cout << valores.size() << '\n';

    return 0;
}
