# Piet
# 몽롱한 와중 구상 15분? 자다깨다.....
# visited한 번 하고 처리하는거 하면 될 듯 한데.... 변형 floodfill
# 색 동일해도 그룹은 다를수있
# 15:36 검증시작
# 아니 이거 무한대로 돌 수도 있자나 안그런 케이스만 주는겨?
# 종료되지 않는 프로그램은 입력되지 않으며, 가장 왼쪽 위 코델은 검은색이 아님이 보장된다.
# 그러네
#padding 했어도 괜찮았겠군

from collections import deque


drdc = [(0, -1), (-1,0), (0,1), (1,0)]
N, M = map(int, input().split())
inrange = lambda r, c : bool(0<=r<N and 0<=c<M)
matrix = []
for _ in range(N):
    matrix.append(input()) # 바꾸는게 없음

ans = []

visited = [[0]*M for _ in range(N)]
q = deque()
gnum = 0
for r in range(N):
    for c in range(M):
        if visited[r][c] or matrix[r][c] == "X" : continue
        gnum += 1
        q.append((r,c))
        visited[r][c] = gnum

        while q:
            cr, cc = q.popleft()
            for dr, dc in drdc:
                nr, nc = cr + dr, cc + dc
                if not inrange(nr, nc):continue
                if visited[nr][nc] : continue
                if matrix[nr][nc] != matrix[cr][cc] : continue
                q.append((nr,nc))
                visited[nr][nc] = gnum

cr, cc, cg = 0, 0, visited[0][0] ######돌려놔!!
ans.append(matrix[0][0])
DP, CC = 2, 0


def find(cg, DP, CC):

    if DP == 0 : # 왼쪽
        for c in range(M):
            if CC == 0: # 아래
                for r in range(N-1, -1, -1):
                    if visited[r][c] == cg: return r, c
            else: # CC = 2
                for r in range(M):
                    if visited[r][c] == cg: return r, c
    elif DP == 1: # 위
        for r in range(N):
            if CC == 0:
                for c in range(M):
                    if visited[r][c] == cg: return r, c
            else:  # CC = 2
                for c in range(M - 1, -1, -1):
                    if visited[r][c] == cg: return r, c
    elif DP == 2: # 오른
        for c in range(M-1, -1, -1):
            if CC == 0:
                for r in range(N):
                    if visited[r][c] == cg: return r, c
            else:  # CC = 2
                for r in range(N-1, -1, -1):
                    if visited[r][c] == cg: return r, c
    elif DP == 3:
        for r in range(N-1, -1, -1):
            if CC == 0:
                for c in range(M-1, -1, -1):
                    if visited[r][c] == cg: return r, c
            else:  # CC = 2
                for c in range(M):
                    if visited[r][c] == cg: return r, c
    return # 못찾음


while True:
    CC_change = 0

    for _ in range(8):
        res =  find(cg, DP, CC)
        if res is not None:
            cr, cc = res
            dr, dc = drdc[DP]
            nr, nc = cr + dr, cc + dc
        if res is None or not inrange(nr, nc) or matrix[nr][nc] == "X":
            if CC_change:
                DP = (DP + 1) % 4
                CC_change = 0
            else:
                CC = 2 - CC
                CC_change += 1
            continue
        else:
            cr, cc = nr, nc
            cg = visited[cr][cc]
            ans.append(matrix[cr][cc])
            break
    else:
        break


print("".join(ans))