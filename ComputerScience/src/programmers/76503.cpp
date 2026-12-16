#include <vector>
#include <queue>
#include <algorithm>

using namespace std;

namespace pg::q76503
{
    using pii = pair<int, int>;
    long long solution(vector<int> a, vector<vector<int>> edges)
    {
        pii mp{0, 0};
        int md = -1;

        for(const vector<int>& e : edges)
        {
            if(md >= abs(a[e[0]] - a[e[1]])) continue;
            md = abs(a[e[0]] - a[e[1]]);
            mp.first = e[0];
            mp.second = e[1];
        }

        queue<int> q;
        q.push(mp.first);
        q.push(mp.second);
        long long answer = 0;
        while(!q.empty())
        {
            int cur = q.front();
            q.pop();

            
        }

        return answer;
    }
}