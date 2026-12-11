#배열돌리기 4

from itertools import permutations
N, M, TRIAL = map(int, input().split())

orig = []
for _ in range(N):
    orig.append(list(map(int, input().split())))

def rotate(r,c,s):

    for ss in range(1, s+1):
        store = matrix[r-ss][c-ss] # 1번
        sr, sc = r-ss, c-ss
        while sr != r + ss:
            nr = sr + 1
            matrix[sr][sc] = matrix[nr][sc]
            sr = nr
        while sc != c + ss:
            nc = sc + 1
            matrix[sr][sc] = matrix[sr][nc]
            sc = nc

        while sr != r - ss:
            nr = sr - 1
            matrix[sr][sc] = matrix[nr][sc]
            sr = nr

        while True:
            nc = sc - 1
            matrix[sr][sc] = matrix[sr][nc]
            if nc == c- ss: break
            else: sc = nc
        matrix[sr][sc] = store
        # print(f"========aft {r, c, s} and ss{ss}=========")
        # for row in matrix: print(*row)

def getmin():
    sums = [sum(row) for row in matrix]
    return min(sums)

orders = []
for _ in range(TRIAL):
    r, c, s = map(int, input().split())
    r, c= r-1, c-1
    orders.append((r, c, s))

min_ans = int(1e9)
for poss in permutations(orders):
    matrix = [lst[:] for lst in orig]
    for r, c, s in poss:
        rotate(r,c,s)
        # print(f"========aft {r,c,s}=========")
        # for row in matrix: print(*row)

    min_ans = min(min_ans, getmin())
print(min_ans)