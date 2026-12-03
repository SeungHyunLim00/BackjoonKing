#백조의 호수
# 다익 가지치기 확인용
from collections import deque
from heapq import heappop, heappush

INF = int(1e9)
drdc = [(1,0), (-1,0), (0,1), (0,-1)]
N, M = map(int, input().split())
inrange= lambda r, c : bool(0<=r<N and 0<=c<M)

water = deque()
time_ma = [[-1]*M for _ in range(N)] #이자 visited

sr, sc, er, ec = -1,-1,-1,-1
matrix = []
for r in range(N):
    matrix.append(list(input().strip()))
    for c, val in enumerate(matrix[-1]):
        if val == ".":
            water.append((r, c))
            time_ma[r][c] = 0
        elif val == "L":
            water.append((r,c)) # 백조도 아마... 물 위에 있지?
            time_ma[r][c] = 0
            if sr == -1:
                sr, sc = r, c
            else: er, ec = r, c

if len(water) != N*M: # 모든게 물이면 할 필요x
    time = 0
    while water:
        time += 1
        for _ in range(len(water)):
            cr, cc = water.popleft()
            for dr, dc in drdc:
                nr,nc = cr + dr, cc + dc
                if not inrange(nr,nc): continue
                if time_ma[nr][nc] != -1 : continue
                if matrix[nr][nc] == ".": continue
                # 방문x 한 얼음임
                water.append((nr,nc))
                time_ma[nr][nc] = time
                matrix[nr][nc] = "." # 녹이기

def solve():
    hq = []
    heappush(hq, (0, sr, sc))

    visited = [[INF]*M for _ in range(N)]
    visited[sr][sc] = 0
    while hq:
        curt, cr, cc = heappop(hq)

        if visited[cr][cc] < curt: continue # 이거 넣어야하나?
        if cr == er and cc == ec:
            return curt
        for dr, dc in drdc:
            nr, nc = cr + dr, cc + dc
            if not inrange(nr,nc): continue

            nxtt = max(curt, time_ma[nr][nc])
            if visited[nr][nc] <= nxtt: continue
            heappush(hq, (nxtt, nr, nc))
            visited[nr][nc] = nxtt

print(solve())
