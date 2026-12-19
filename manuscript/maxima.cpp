// C++17. Enumerate words with no singleton letter up to alphabet renaming.
#include <algorithm>
#include <array>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

constexpr int limit = 13;
using Row = array<int, 6>;
int freq[6], nextpos[limit+1][6];
string w, x;
vector<Row> states;

// Return the state for an accepted prefix. State zero is the dead state.
int visit(int end, int letters) {
    Row children{};
    for (int a = 0; a < letters; ++a) {
        int first = nextpos[end][a];
        if (first < 0) continue;
        int pos = first;
        for (char c : x) {
            pos = nextpos[pos][c-'a'];
            if (pos < 0) break;
        }
        if (pos < 0 || nextpos[pos][a] < 0) continue;
        x.push_back('a'+a);
        children[a] = visit(first, letters);
        x.pop_back();
    }
    auto it = find(states.begin(), states.end(), children);
    if (it != states.end()) return 1 + (it - states.begin());
    states.push_back(children);
    return states.size();
}

long long total;
int best;
string witness;
void enumerate(int n, int letters, int singles) {
    if (w.size() == n) {
        ++total;
        fill_n(nextpos[n], letters, -1);
        for (int i = n-1; i >= 0; --i) {
            copy_n(nextpos[i+1], letters, nextpos[i]);
            nextpos[i][w[i]-'a'] = i+1;
        }
        states.clear();
        visit(0, letters);
        if (int(states.size()) + 1 > best) {
            best = states.size()+1;
            witness = w;
        }
        return;
    }
    for (int a = 0; a <= letters && a < 6; ++a) {
        int s = singles + (freq[a]==0) - (freq[a]==1);
        if (w.size()+1+s > n) continue;
        ++freq[a];
        w.push_back('a'+a);
        enumerate(n, letters + (a==letters), s);
        w.pop_back();
        --freq[a];
    }
}
int main() {
    cout << "n  representatives  maximum through n  witness\n";
    for (int n = 0; n <= limit; ++n) {
        total = 0;
        enumerate(n, 0, 0);
        cout << n << "  " << total << "  " << best << "  "
             << (witness.empty() ? "eps" : witness) << endl;
    }
}
