# 아기상어 뚜루룻뚜
# 이거 그 전투로봇이자나
from collections import deque

drdc = [(1,0), (-1,0), (0,1), (0,-1)]
N = int(input())
INF = int(1e9)
sr, sc = -1, -1
matrix = []
for r in range(N):
    matrix.append(list(map(int, input().split())))
    for c, val in enumerate(matrix[-1]):
        if val == 9:
            sr, sc = r, c
            matrix[r][c] = 0

def bfs(r, c, cLv):
    q = deque()
    q.append((r,c))
    ans = (INF, INF)

    visited = [[False]*N for _ in range(N)]
    visited[r][c] = True
    dist = 0
    while q:
        for _ in range(len(q)):
            cr, cc = q.popleft()
            if 0 < matrix[cr][cc] < cLv:
                temp = (cr, cc)
                if temp < ans : ans = temp
                continue
            for dr, dc in drdc:
                nr, nc = cr + dr, cc + dc
                if not (0<=nr<N and 0<=nc<N): continue
                if visited[nr][nc] : continue
                if matrix[nr][nc] > cLv: continue
                q.append((nr,nc))
                visited[nr][nc] = True
        if ans != (INF, INF): return ans[0], ans[1], dist
        else: dist += 1
    return -1, -1, -1

cr, cc, cLv = sr, sc, 2
cExp, tot_time = 0, 0

while True:
    nr, nc, d = bfs(cr, cc, cLv)
    if nr == -1: break # 먹을 수 있는 애가 없음
    if matrix[nr][nc] < cLv:
        matrix[nr][nc] = 0
        cExp += 1
        if cExp == cLv : cLv += 1 ; cExp = 0
    tot_time += d
    cr, cc = nr, nc

print(tot_time)