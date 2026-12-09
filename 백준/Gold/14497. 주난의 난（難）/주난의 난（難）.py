# 주난의 난
from collections import deque

N, M = map(int, input().split())
sr, sc, er, ec = map(lambda t: int(t)-1, input().split())

matrix = []
for _ in range(N):
    matrix.append(list(input().strip()))

def solve():
    drdc = [(1,0), (0,1), (-1,0), (0,-1)] #, (1, -1), (1,1), (-1,1), (-1,-1)]
    visited = [[-1]*M for _ in range(N)]
    q = deque()
    q.append((sr,sc))
    q2 = deque()
    visited[sr][sc] = 0
    trial = 0
    ans = 0
    while visited[er][ec] == -1:

        while q:
            cr, cc = q.popleft()
            if cr == er and cc == ec:
                break

            for dr, dc in drdc:
                nr, nc = cr + dr, cc + dc
                if not (0<=nr<N and 0<=nc<M): continue
                if visited[nr][nc] != -1: continue
                if matrix[nr][nc] =="0":
                    q.append((nr,nc))
                    q2.append((nr,nc))
                    visited[nr][nc] = trial
            q2.append((cr, cc))

        while q2:
            cr, cc = q2.popleft()
            for dr, dc in drdc:
                nr, nc = cr + dr, cc + dc
                if not (0<=nr<N and 0<=nc<M): continue
                if visited[nr][nc] != -1: continue
                if matrix[nr][nc] == "1":
                    q.append((nr,nc))
                    visited[nr][nc] = trial + 1
                elif matrix[nr][nc] == "#":
                    return trial + 1
        trial += 1

print(solve())