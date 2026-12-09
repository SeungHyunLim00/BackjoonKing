# 슈넬치킨 랑데부
# 구상 5분 -> 도중 바뀜
# visited 공유하면 안됨
# 돌아갈 경우
# 중복방문 가능
#상혁이는 연병장의 안쪽에서 1분마다 인접한 칸으로 이동한다. -> 가장자리에서 달릴 수 있나??
# 격자 내 같은 칸에 동시 도착하려면 그래야하는데...
# 1차 제출 09:35 시간초과 -> 아 N, M이 1000이군... 시복 까먹었다.
#"최대한 빨리? " -> 상혁이가 어떤 가장자리에 x 에 도착했다면 x +2, x + 4 ... 에 도달 가능하다
# 2차 제출 실패 - 오답 09:43
# 아 계속 도는거

from collections import deque



N, M  = map(int, input().split())
inrange = lambda r, c : bool(0<=r<N and 0<=c<M)
matrix = []
sunr, sunc, sangr, sangc = -1,-1,-1,-1
for r in range(N):
    matrix.append(input())
    for c, val in enumerate(matrix[-1]): # 안변하니까 list로 ㄴㄴ
        if val == "B": sunr, sunc = r, c
        elif val == "A": sangr, sangc = r, c

drdc = [(0,1), (1,0), (0,-1), (-1,0)]
if sunr == 0: sd = 0
elif sunr == N-1 : sd = 2
elif sunc == M-1 : sd = 1
elif sunc == 0 : sd = 3

suns = [(sunr, sunc, 0)]

cr, cc = sunr, sunc
t = 0
while True:
    dr, dc = drdc[sd]
    nr, nc = cr + dr, cc + dc
    if not inrange(nr,nc):
        sd = (sd + 1)%4
    else:
        if nr == sunr and nc == sunc: break
        else:
            t += 1
            suns.append((nr,nc,t))
            cr, cc = nr, nc

maxt = t + 1
def solve():
    q = deque()
    q.append((sangr, sangc))
    v2 = [[-1] * M for _ in range(N)]
    v2[sangr][sangc] = 0

    while q:
        for _ in range(len(q)):
            cr, cc = q.popleft()
            for dr, dc in drdc:
                nr,nc = cr + dr, cc + dc

                if not inrange(nr,nc): continue
                if v2[nr][nc] != -1 : continue
                if matrix[nr][nc] == "G": continue
                q.append((nr,nc))
                v2[nr][nc] = v2[cr][cc]+ 1
    return v2

v2 = solve()

ans = int(1e9)
for r, c, t in suns:
    sangt = v2[r][c]
    if sangt == -1 : continue

    while t < sangt: t += maxt

    if (t - sangt) % 2 == 0 :
        if ans > t: ans = t

# forp = [[0]*M for _ in range(N)]
# for r, c, t in suns:
#     forp[r][c] = t
# for row in forp:
#     for val in row:
#         print(f"{val:2d}", end=" ")
#     print()
# 
# print(f"====================")
# for row in v2:
#     for val in row:
#         print(f"{val:2d}", end = " ")
#     print()


if ans == int(1e9): print(-1)
else: print(ans)
