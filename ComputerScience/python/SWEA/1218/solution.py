# SWEA 1218. [S/W 문제해결 기본] 4일차 - 괄호 짝짓기
# python run.py SWEA/1218 io
PAIRS = {")": "(", "]": "[", "}": "{", ">": "<"}

for test_case in range(1, 11):
    n = int(input())
    s = input().strip()
    stack = []
    valid = 1
    for ch in s[:n]:
        if ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                valid = 0
                break
        else:
            stack.append(ch)
    if stack:
        valid = 0
    print(f"#{test_case} {valid}")
