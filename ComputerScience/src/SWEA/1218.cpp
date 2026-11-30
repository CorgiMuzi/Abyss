#include <iostream>
#include <stack>
#include <string>

using namespace std;

namespace swea::q1218 {
int solution() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    freopen("ComputerScience/src/SWEA/input.txt", "r", stdin);

    for (int test_case = 1; test_case <= 10; ++test_case) {
        int N;
        cin >> N;
        string str;
        cin >> str;

        stack<char> stk;
        int valid = 1;
        for (size_t i = 0; i < N; ++i) {
            if(valid == 0) break;
            switch (str[i]) {
            case ')':
                if (stk.empty() || stk.top() != '(')
                    valid = 0;
                else
                    stk.pop();
                break;
            case '}':
                if (stk.empty() || stk.top() != '{')
                    valid = 0;
                else
                    stk.pop();
                break;
            case ']':
                if (stk.empty() || stk.top() != '[')
                    valid = 0;
                else
                    stk.pop();
                break;
            case '>':
                if (stk.empty() || stk.top() != '<')
                    valid = 0;
                else
                    stk.pop();
                break;
            default:
                stk.push(str[i]);
            }
        }

        if(valid && !stk.empty()) valid = 0;

        cout << "#" << test_case << " " << valid << "\n";
    }

    return 0;
}
} // namespace SWEA
