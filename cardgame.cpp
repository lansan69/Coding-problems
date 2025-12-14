// A card game
// url: https://codeforces.com/contest/1932/problem/D

#include <iostream>
#include <vector>
using namespace std;

void solve()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);


    int n;
    vector<string> cards;
    vector<char> copy;

    map<string,vector> final;

    cin >> n;
    for(int i=0;i<2*n;i++){
        string aux;
        cin >> aux;

        cards.push_back(aux);
    }

    for(auto it=cards.begin();it!=cards.end();it++){
        copy.push_back((*it)[(*it).length()-1]);
    }

    for (auto it = copy.begin(); it != copy.end(); it++)
    {
        cout << *it <<endl;
    }
}

int main()
{
    int T;
    cin >> T;

    while (T--)
    {
        solve();
    }
    return 0;
}
