#include <bits/stdc++.h>
using namespace std;

void solve()
{
    vector<int> a(2), b(2), c(2); // size 2 from the start

    // read original and the two rectangles
    cin >> a[0] >> a[1];
    cin >> b[0] >> b[1];
    cin >> c[0] >> c[1];

    // sort so that [0] <= [1] in each
    sort(a.begin(), a.end());
    sort(b.begin(), b.end());
    sort(c.begin(), c.end());

    // There are just 4 ways of arranging the rectangles (according to your logic)
    int a1 = b[0], b1 = b[1];
    int a2 = c[0], b2 = c[1];

    vector<pair<int, int>> rectangles;

    // all configurations
    rectangles.push_back({max(a1, a2), b1 + b2}); // side by side
    rectangles.push_back({a1 + a2, max(b1, b2)}); // one on top of the other
    rectangles.push_back({a1 + b2, max(b1, a2)});
    rectangles.push_back({a2 + b1, max(b2, a1)});

    // make each pair sorted so p.first <= p.second
    for (auto &p : rectangles)
    {
        if (p.second < p.first)
            swap(p.first, p.second);
    }

    string res = "NO";
    for (auto &p : rectangles)
    {
        if (p.first <= a[0] && p.second <= a[1])
        {
            res = "YES";
            break;
        }
    }

    cout << res << '\n';
}

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T = 1;
    while (T--)
    {
        solve();
    }
    return 0;
}
