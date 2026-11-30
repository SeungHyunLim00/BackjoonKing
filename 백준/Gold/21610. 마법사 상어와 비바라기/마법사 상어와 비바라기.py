# 마법사 상어와 비바라기
# 구상 없이 들어감

drs = [0, -1, -1, -1, 0, 1, 1, 1]
dcs = [-1, -1, 0, 1, 1, 1, 0, -1]

N, M = map(int, input().split())
matrix = []
for _ in range(N):
    matrix.append(list(map(int, input().split())))

clouds = set([(N-1, 0), (N-1, 1), (N-2, 0), (N-2, 1)])

for _ in range(M):
    d, s = map(int, input().split())
    dr, dc = drs[d-1], dcs[d-1]
    newc = set()
    for r, c in clouds:
        nr, nc = r + dr*s, c + dc*s
        if not(0<=nr<N): nr %=N
        if not(0<=nc<N): nc %=N
        newc.add((nr,nc))
        matrix[nr][nc] += 1

    for r, c in newc:
        for dr, dc in zip(drs, dcs):
            if dr*dc == 0: continue
            nr, nc = r + dr, c + dc
            if not (0<=nr<N and 0<=nc<N): continue
            if matrix[nr][nc] : matrix[r][c] += 1

    clouds.clear()
    for r in range(N):
        for c in range(N):
            if (r,c) in newc: continue
            if matrix[r][c] >= 2:
                clouds.add((r,c))
                matrix[r][c] -= 2

print(sum(sum(row) for row in matrix))