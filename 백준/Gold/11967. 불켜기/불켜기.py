# 불켜기

from collections import deque

N, M = map(int, input().split())

switch = [[[]for _ in range(N)]for _ in range(N)]
for _ in range(M):
    x, y, a, b = map(int,input().split())
    switch[x-1][y-1].append((a-1, b-1))

q = deque()
q.append((0,0))
bright = [[0]*N for _ in range(N)]
visited = [[0]*N for _ in range(N)]
bright[0][0] = 1
visited[0][0] = 1

drdc = [(1,0), (-1,0), (0,1), (0,-1)]



while q:
    r, c = q.popleft()

    for nr, nc in switch[r][c]:
        bright[nr][nc] = 1
        if visited[nr][nc]: continue

        for dr, dc in drdc:
            nnr, nnc = nr + dr, nc + dc
            if (0<=nnr<N and 0<=nnc<N) and visited[nnr][nnc]:
                q.append((nr,nc))
                visited[nr][nc] = 1
                break

    for dr, dc in drdc:
        nr, nc = r + dr, c + dc
        if not (0<=nr<N and 0<=nc<N): continue
        if visited[nr][nc]: continue
        if not bright[nr][nc]: continue
        q.append((nr,nc))
        visited[nr][nc] = 1

print(sum(sum(row) for row in bright))