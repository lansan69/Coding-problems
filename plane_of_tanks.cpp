// B. Plane of Tanks: Pro
// url: https://codeforces.com/contest/175/problem/B
#include <bits/stdc++.h>
using namespace std;

void solve()
{
    int n;
    map<string, int> scores;

    cin >> n;

    // Step 1: map elements to assure uniqueness
    for (int i = 0; i < n; i++)
    {
        string name;
        int score;
        cin >> name >> score;

        auto it = scores.find(name);
        if (it != scores.end())
        {
            if (score > it->second)
                it->second = score;
        }
        else
        {
            scores.insert({name, score});
        }
    }

    // Step 2: pass scores to vector
    vector<int> freq;
    freq.reserve(scores.size());
    for (auto it = scores.begin(); it != scores.end(); ++it)
    {
        freq.push_back(it->second);
    }

    sort(freq.begin(), freq.end());

    // Step 3: calculate categories by frequency of bigger scores
    map<int, string> rank;

    for (size_t i = 0; i < freq.size(); ++i)
    {
        int pivot = freq[i];

        size_t j = i + 1;
        size_t bigger = 0; // number of elements strictly bigger than pivot

        while (j < freq.size())
        {
            if (freq[j] > pivot)
            {
                bigger = freq.size() - j;
                break;
            }
            ++j;
        }

        string category;
        if (bigger > freq.size() / 2)
        {
            category = "noob";
        }
        else if (bigger > freq.size() / 5)
        {
            category = "random";
        }
        else if (bigger > freq.size() / 10)
        {
            category = "average";
        }
        else if (bigger > freq.size() / 100)
        {
            category = "hardcore";
        }
        else
        {
            category = "pro";
        }

        // assign category only once per score
        if (rank.find(pivot) == rank.end())
        {
            rank.insert({pivot, category});
        }
    }

    // Step 4: map from score to vector of players
    map<int, vector<string>> byScore;

    for (auto it = scores.begin(); it != scores.end(); ++it)
    {
        byScore[it->second].push_back(it->first);
    }

    cout << scores.size()<<endl;

    // Output in descending score order as in problem
    for (auto it = byScore.rbegin(); it != byScore.rend(); ++it)
    {
        const vector<string> &players = it->second;
        for (size_t i = 0; i < players.size(); ++i)
        {
            cout << players[i] << " " << rank[it->first] << '\n';
        }
    }
}

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();
    return 0;
}