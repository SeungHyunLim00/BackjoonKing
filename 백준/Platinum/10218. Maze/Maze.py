# 집합 bfs 방식으로 재접근
# 개 무식하게 푸네
from collections import deque

TESTCASES = int(input())


drdc = [(0,-1), (-1,0), (0,1), (1,0)]
num_to_str = {0:"L", 1:"U", 2:"R", 3:"D"}

def nxt(r, c, d):  # 벽/출구 만날 때까지 미끄러짐
    dr, dc = drdc[d]
    while True:
        nr, nc = r + dr, c + dc
        if matrix[nr][nc] == "#": return r, c
        if matrix[nr][nc] == "O": return nr, nc
        r, c = nr, nc

for testcase in range(1, TESTCASES + 1):
    N, M = map(int, input().split())

    er, ec= -1,-1
    tot = 0
    start = set()
    matrix = []
    for r in range(N):
        matrix.append(input())
        for c, val in enumerate(matrix[-1]):
            if val == ".":
                start.add((r,c))
            elif val == "O":
                er, ec = r, c

    def solve():

        v = set()
        v.add(frozenset(start))
        q = deque()
        q.append((start, 0, []))

        while q:
            state, trial, choice = q.popleft()
            if trial > 10: return
            if not state: return choice

            for d, (dr, dc) in enumerate(drdc):
                new = set()
                for r, c in state:
                    nr, nc= nxt(r,c,d)
                    if matrix[nr][nc] != "O":
                        new.add((nr,nc))
                new = frozenset(new)
                if new in v: continue
                q.append((new, trial + 1, choice + [d]))
                v.add(new)

        return

    res = solve()
    if res:
        for i in res:
            print(num_to_str[i], end = "")
        print()

    else: print(f"XHAE")



