#include <vector>

using namespace std;

namespace pg::q258705 {
const int MOD = 10007;
int solution(int n, vector<int> tops) {
    vector<vector<int>> tiles(n + 1, vector<int>(2, 0));

    tiles[0][0] = tiles[0][1] = 1;

    for (size_t i = 1; i <= n; ++i) {
        tiles[i][0] = tiles[i - 1][1];
        tiles[i][1] = tiles[i - 1][1];

        int scale = tops[i - 1] == 1 ? 3 : 2;
        tiles[i][0] += scale * tiles[i - 1][0];
        tiles[i][1] += (scale - 1) * tiles[i - 1][0];

        tiles[i][0] %= MOD;
        tiles[i][1] %= MOD;
    }

    return tiles[n][0];
}
} // namespace pg::q258705