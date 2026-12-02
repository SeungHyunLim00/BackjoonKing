# 마법사 상어와 복제
# 팩맨 유사자너
# 4x4
# 디버깅 : 2마링 이상 복제할 수 있는데 + 1함
# 예제 5, 6에서 실패하는데 5는 너무 크기가 커서 6 으로 디버깅
# 아놔 round + 3 => round + 2로 고치니까 맞음
from itertools import product

INF = int(1e9)
drs = [0, -1, -1, -1, 0, 1, 1, 1]
dcs = [-1, -1, 0, 1, 1, 1, 0, -1]

# 상하좌우는 2, 6, 0, 4 -> 아니다 걍 재정의 하자

drdc = [(-1,0), (0,-1), (1,0), (0,1)]

N = 4
M, S = map(int, input().split())
matrix = [[[0]*8 for _ in range(4)] for _ in range(4)]
for _ in range(M):
    r, c, d = map(lambda t: int(t)-1, input().split())
    matrix[r][c][d] += 1

sr, sc = map(lambda t: int(t) - 1, input().split())

dead_fish = [[0]*N for _ in range(N)]
for round in range(1, S+1):
    born = []
    for r in range(N):
        for c in range(N):
            for d in range(8):
                if matrix[r][c][d]:
                    born.append((r,c,d, matrix[r][c][d]))

    # 한 칸 이동
    new_ma = [[[0]*8 for _ in range(4)] for _ in range(4)]

    for r in range(N):
        for c in range(N):
            for d in range(8):
                val = matrix[r][c][d]
                if not val: continue
                for i in range(8):
                    nd = (d - i)% 8
                    dr, dc = drs[nd], dcs[nd]
                    nr, nc = r + dr, c + dc
                    if not (0<=nr<N and 0<=nc<N): continue
                    if nr == sr and nc == sc: continue
                    if dead_fish[nr][nc] >= round: continue

                    new_ma[nr][nc][nd] += val
                    break
                else:
                    new_ma[r][c][d] += val

    matrix = new_ma
    # 3. 상어가 연속 3칸 이동
    max_eat = -1
    save = None

    for poss in product([0,1,2,3], repeat = 3): # 상하좌우 순
        v = set()
        cr, cc = sr, sc
        t_eat = 0
        for d in poss:
            nr, nc = cr + drdc[d][0], cc + drdc[d][1]
            if not (0<=nr<N and 0<=nc<N): break
            cr, cc = nr, nc
            if (cr, cc) in v: continue
            else:
                v.add((cr, cc))
                t_eat += sum(matrix[cr][cc])
        else:
            if t_eat > max_eat:
                max_eat = t_eat
                save = poss

    for d in save:
        sr, sc = sr + drdc[d][0], sc + drdc[d][1]
        if sum(matrix[sr][sc]):
            dead_fish[sr][sc] = round + 2
        matrix[sr][sc] = [0]*8 # 숫자값이라 for로 안해도 괜찮곗지?

    for r, c, d, val in born:
        matrix[r][c][d] += val


print(sum(sum(sum(can) for can in row) for row in matrix))