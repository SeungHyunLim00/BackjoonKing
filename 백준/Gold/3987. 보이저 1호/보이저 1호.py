# 보이저 1호
# 손구상 없이 들어감
# 서너번 풀어본 유형
# 14:14 시작
# 무한전파랑 나갈때 처리만 까다로운 문제
# 14: 30 예제 다 맞
# 1차제출 실패 엣 왜지
# 탐사선이 있는 곳에는 뭐가 있는지 아닌지  조건?
# 아 C 로 들어갔을때 까먹음
# 잉 또 뭐냐 48%는 된듯
# dist 를 +1 해보자
# 아 visited 할때 origd도 중요하구나 -> 다른 경로이면 그거 안됨

from collections import deque
#         U,      R     D       L
drdc = [(-1,0), (0,1), (1,0), (0,-1)]

trans = {'/':dict(), '\\':dict()}
trans['/'] = {1:0, 3:2, 2:3, 0:1}
trans['\\'] = {0:3, 3:0, 1:2, 2:1}

N, M = map(int, input().split())
matrix = []
for _ in range(N):
    matrix.append(input())

q = deque()
sr, sc = map(lambda t: int(t) - 1, input().split())
visited = dict()
for d in range(4):
    q.append((sr, sc, d, d, 0)) # dist
    visited[d] =  [[0]*M for _ in range(N)]
    visited[d][sr][sc] |= 1<<d

def solve():
    comp = (1, 1) # 작을수록

    while q:
        cr, cc, origd, d, dist = q.popleft()
        #print(f"at {cr, cc} : od{origd} | d{d} dist{dist}")
        dr, dc = drdc[d]
        nr, nc, nd = cr + dr, cc + dc, d
        ndist = dist + 1
        temp = (-ndist, origd)

        if not (0<=nr<N and 0<=nc<M) :
            if temp < comp: comp = temp
            continue
        val = matrix[nr][nc]
        if val == "C":
            if temp < comp: comp = temp
            continue
        elif val in trans:
            nd = trans[val][d]
            #print(f"at {nr,nc} {val} : od {origd} dist {dist} - d {d} -> {nd}")
        if visited[origd][nr][nc] & 1<<nd:
            return (None, origd)# 무한 전파

        q.append((nr, nc, origd, nd, ndist))
        visited[origd][nr][nc] |= 1<<nd
    return comp


res = solve()
mdist, itsd = res
if itsd == 0: print("U")
elif itsd == 1: print("R")
elif itsd == 2: print("D")
elif itsd == 3: print("L")
print(-mdist) if mdist else print("Voyager")