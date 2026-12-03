#백조의 호수
# hq로 엮지 말고 하루단위로 bfs로 엮기
# 2 큐 bfs?

from collections import deque
INF = int(1e9)
drdc = [(1,0), (-1,0), (0,1), (0,-1)]
N, M = map(int, input().split())
inrange= lambda r, c : bool(0<=r<N and 0<=c<M)

q = deque()
water = deque()
visited = [[-1]*M for _ in range(N)]
sr, sc, er, ec = -1,-1,-1,-1
matrix = []
for r in range(N):
    matrix.append(list(input().strip())) # 안바꿔주고 string으로 받는다
    for c, val in enumerate(matrix[-1]):
        if val == ".":
            water.append((r, c))
        if val == "L":
            water.append((r,c))
            if sr == -1:
                sr, sc = r, c
               
                q.append((sr, sc))
                visited[r][c] = 0
            else:
                er, ec = r, c

def expand(q, time):
    blocked = deque()
    while q:
        cr, cc = q.popleft()
        for dr, dc in drdc:
            nr,nc = cr + dr, cc + dc
            if not inrange(nr,nc): continue
            if visited[nr][nc] != -1: continue
            if matrix[nr][nc] == "X":
                blocked.append((cr,cc))
            else:
                q.append((nr,nc))
                visited[nr][nc] = time

    return blocked

def melt(water):
    nxt_water = deque()
    while water:
        cr, cc = water.popleft()
        for dr, dc in drdc:
            nr,nc = cr + dr, cc + dc
            if not inrange(nr,nc): continue
            if matrix[nr][nc] == "X":
                nxt_water.append((nr, nc))
                matrix[nr][nc] = "."
    return nxt_water
time = 0
if len(water) != N*M:
    while True:
        # print(f"==={time}===")
        # for row in matrix:
        #     print(*row)
        q = expand(q, time)
        if visited[er][ec] != -1:
            break
        time += 1
        water = melt(water)
    print(visited[er][ec])
else:
    print(0)