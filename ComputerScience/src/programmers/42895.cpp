#include <set>
#include <vector>

using namespace std;

namespace pg::q42895 {
int solution(int N, int number) {
    vector<set<long long>> dp(9);
    for (int i = 1; i < dp.size(); ++i) {
        long long n = N;
        for (int k = 1; k < i; ++k)
            n = n * 10 + N;
        dp[i].insert(n);
        for (int j = 1; 2 * j <= i; ++j) {
            for (long long a : dp[j]) {
                for (long long b : dp[i - j]) {
                    dp[i].insert(a * b);
                    dp[i].insert(a + b);
                    dp[i].insert(a - b);
                    if (b != 0)
                        dp[i].insert(a / b);
                    dp[i].insert(b - a);
                    if (a != 0)
                        dp[i].insert(b / a);
                }
            }
        }

        if (dp[i].contains(number))
            return i;
    }

    return -1;
}
} // namespace pg::q42895