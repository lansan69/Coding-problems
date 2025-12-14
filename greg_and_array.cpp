// Greg and Array
// https://codeforces.com/contest/295/problem/A

#include <iostream>
#include <vector>
using namespace std;

void solve()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, k;
    vector<int> l, r, d, x, y;
    vector<long long> a; //might have big numbers

    cin >> n >> m >> k;

    a.reserve(n);
    for (int i = 0; i < n; ++i)
    {
        long long e;
        cin >> e;
        a.push_back(e);
    }

    l.reserve(m);
    r.reserve(m);
    d.reserve(m);
    for (int i = 0; i < m; ++i)
    {
        int l_aux, r_aux, d_aux;
        cin >> l_aux >> r_aux >> d_aux;
        l.push_back(l_aux);
        r.push_back(r_aux);
        d.push_back(d_aux);
    }

    x.reserve(k);
    y.reserve(k);
    for (int i = 0; i < k; ++i)
    {
        int x_aux, y_aux;
        cin >> x_aux >> y_aux;
        x.push_back(x_aux);
        y.push_back(y_aux);
    }

    vector<long long> op(m + 1, 0);  // difference array for operations count
    vector<long long> aux(n + 1, 0); // difference array for final increments

    // We define the number of times each operation is applied
    for (int i = 0; i < k; ++i) ///k times for number of querys
    {
        op[x[i] - 1] += 1;
        if (y[i] < m)
        {
            op[y[i]] -= 1;
        }
    }

    // Prefix sum on op to get how many times each operation is applied
    for (int i = 1; i < m; ++i) // m times for number of operations
    {
        op[i] += op[i - 1];
    }

    // Apply operations via another difference array on the array a
    for (int i = 0; i < m; ++i)
    {
        if (op[i] != 0)
        {
            long long times = op[i];
            aux[l[i] - 1] += times * d[i];
            if (r[i] < n)
            {
                aux[r[i]] -= times * d[i];
            }
        }
    }

    // Prefix sum on aux to get final increments for each position
    for (int i = 1; i < n; ++i)
    {
        aux[i] += aux[i - 1];
    }

    // Output final array
    for (int i = 0; i < n; ++i)
    {
        cout << a[i] + aux[i];
        if (i != n - 1)
        {
            cout << ' ';
        }
    }
    cout << '\n';
}

int main()
{
    int T = 1;
    while (T--)
    {
        solve();
    }
    return 0;
}
