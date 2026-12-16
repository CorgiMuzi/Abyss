# https://school.programmers.co.kr/learn/courses/30/lessons/42895
def solution(N, number):
    dp = [set() for _ in range(9)]
    for i in range(1, 9):
        dp[i].add(int(str(N) * i))
        for j in range(1, i // 2 + 1):
            for a in dp[j]:
                for b in dp[i - j]:
                    dp[i].update((a + b, a - b, b - a, a * b))
                    if b != 0:
                        dp[i].add(int(a / b))
                    if a != 0:
                        dp[i].add(int(b / a))
        if number in dp[i]:
            return i
    return -1


# ((인자, ...), 기대값)  — python run.py programmers/42895 func
TESTS = [
    ((5, 12), 4),
    ((2, 11), 3),
]
