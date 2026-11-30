# 15:01 독해 시작
# 구상 15분
# 구현중 디버깅
# 0 1 2 3 시계로 해놓고 관습적으로 지그재그
# lv 0 일때 continue해버려서 diffusion이 안됨
# 답이 4 차이남
# 3 때문이네
# 예제에서 3이 안나오면 ㄱㅊ. 그리고 예제 6도 0이 안나오는데 틀림
# 1.
# diffusion 때문인가? 회전은 괜찮은데...
#
DEBUG = False
N, Q = map(int, input().split())

drdc = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def myprint(string):
    if not DEBUG: return
    print(string)
    for row in matrix:
        for val in row:
            print(f"{val:2d}", end=" ")
        print()


orig_len = 2 ** N
inrange = lambda r, c: bool(0 <= r < orig_len and 0 <= c < orig_len)

matrix = []
for _ in range(orig_len):
    matrix.append(list(map(int, input().split())))


def rotate(sr, sc, small_len):
    # 해당 구역에서

    temp = [lst[sc:sc+small_len] for lst in matrix[sr:sr+small_len]]
    temp = [list(lst) for lst in zip(*temp[::-1])]



    for rr in range(small_len):
        for rc in range(small_len):
            matrix[sr + rr][sc + rc] = temp[rr][rc]


def diffusion():
    deduct = []
    for r in range(orig_len):
        for c in range(orig_len):
            if matrix[r][c] == 0: continue
            cnt = 0
            for dr, dc in drdc:
                nr, nc = r + dr, c + dc
                if not inrange(nr, nc): continue
                if matrix[nr][nc] > 0: cnt += 1
            if cnt < 3: deduct.append((r, c))

    for r, c in deduct:
        matrix[r][c] -= 1


ORDERS = list(map(int, input().split()))

cnt = 0
for ord in ORDERS:
    if ord != 0:
        for sr in range(0, orig_len, 2 ** ord):
            for sc in range(0, orig_len, 2 ** ord):
                rotate(sr, sc, 2 ** (ord ))

    myprint(f"====aft {ord} rotate ======")

    diffusion()

    myprint("aft diffusion")
    cnt += 1
from collections import deque

q = deque()
max_size = 0
tot_amount = 0
visited = [[False] * orig_len for _ in range(orig_len)]

for r in range(orig_len):
    for c in range(orig_len):
        if visited[r][c] or matrix[r][c] == 0: continue
        q.append((r, c))
        visited[r][c] = True
        temp_size = 0

        while q:
            cr, cc = q.popleft()
            temp_size += 1
            tot_amount += matrix[cr][cc]
            for dr, dc in drdc:
                nr, nc = cr + dr, cc + dc
                if not inrange(nr, nc): continue
                if visited[nr][nc]: continue
                if matrix[nr][nc] > 0:
                    q.append((nr, nc))
                    visited[nr][nc] = True
        max_size = max(max_size, temp_size)


print(tot_amount)
print(max_size)
