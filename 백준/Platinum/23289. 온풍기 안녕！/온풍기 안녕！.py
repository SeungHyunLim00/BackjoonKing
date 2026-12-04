# 온풍기 안녕!
from collections import deque

DEBUG = False
def myprint(string):
    if not DEBUG : return
    print(f"=========={string}============")
    for row in cool_ma:
        for val in row:
            print(f"{val:2d}", end = " ")
        print()

inrange= lambda r, c : bool(0<=r<R and 0<=c<C)
drdc = [None, (0,1), (0,-1), (-1,0), (1,0)]
proceed = {#각 상 정, 하
    1: [(-1,1), (0,1), (1,1)],
    2: [(-1,-1), (0,-1), (1,-1)],
    3:[(-1,-1), (-1,0), (-1,1)],
    4:[(1,-1), (1,0), (1,1)]
}

def wind():
    q = deque()
    v = dict()
    for r, c, od in cond:
        q.clear()
        v.clear()
        dr, dc = drdc[od]
        q.append((r + dr, c + dc, 5)) # 온풍기 바람이 나오는 칸 사이에는 벽이 없다
        v[(r + dr, c + dc)] = 5

        while q:
            cr, cc, p = q.popleft()

            if p == 1 : continue

            for d, (dr, dc) in enumerate(proceed[od]):
                nr, nc = cr + dr, cc + dc
                if not inrange(nr,nc): continue
                if (nr,nc) in v : continue
                # 벽 검사
                if d == 0 : # 상 맨 위
                    if od == 1: # 오른쪽 - 상
                        if wall_ma[cr][cc][0] or wall_ma[cr-1][cc][1]: continue
                    elif od == 2: # 왼쪽
                        if wall_ma[cr][cc][0] or wall_ma[nr][nc][1]: continue
                    elif od == 3: # 위(의 왼쪽)
                        if wall_ma[cr][cc-1][1] or wall_ma[cr][cc-1][0] : continue
                    elif od == 4:
                        if wall_ma[cr][cc-1][1] or wall_ma[nr][nc][0]: continue
                elif d == 1: # 정방향
                    if od == 1: # 오른쪽
                        if wall_ma[cr][cc][1]: continue
                    elif od == 2: # 왼쪽
                        if wall_ma[cr][cc-1][1]: continue
                    elif od == 3: # 위
                        if wall_ma[cr][cc][0]: continue
                    elif od == 4:
                        if wall_ma[nr][nc][0]: continue
                else : # d == 2
                    if od == 1: # 오른쪽 - 하
                        if wall_ma[cr + 1][cc][0] or wall_ma[cr+1][cc][1]: continue
                    elif od == 2: # 왼쪽
                        if wall_ma[cr+1][cc][0] or wall_ma[nr][nc][1]: continue
                    elif od == 3: # 위 - 오른
                        if wall_ma[cr][cc][1] or wall_ma[cr][cc+1][0]: continue
                    elif od == 4:
                        if wall_ma[cr][cc][1] or wall_ma[nr][nc][0]: continue

                q.append((nr, nc, p - 1))
                v[(nr, nc)] = p-1

        for (tr, tc), p in v.items():
            cool_ma[tr][tc] += p








    pass

def diffusion():
    add_ma = [[0]*C for _ in range(R)]

    for r in range(R):
        for c in range(C):
            for dr, dc in drdc[2:4]:
                nr, nc = r + dr, c + dc
                if not inrange(nr,nc): continue
                if dc == -1:
                    if wall_ma[nr][nc][1]: continue
                else:
                    if wall_ma[r][c][0] : continue
                val1 = cool_ma[r][c]
                val2 = cool_ma[nr][nc]
                if val1 > val2:
                    diff = (val1 - val2)//4
                    if diff == 0: continue
                    add_ma[r][c] -= diff
                    add_ma[nr][nc] += diff
                else:
                    diff = (val2 - val1)//4
                    if diff == 0: continue
                    add_ma[r][c] += diff
                    add_ma[nr][nc] -= diff

    for r in range(R):
        for c in range(C):
            cool_ma[r][c] += add_ma[r][c]

    pass

def deduct():
    for r in range(1, R-1):
        cool_ma[r][0] -= 1 if cool_ma[r][0] >= 1 else 0
        cool_ma[r][C-1] -= 1 if cool_ma[r][C-1] >= 1 else 0
    for c in range(C):
        cool_ma[0][c] -= 1 if cool_ma[0][c] >= 1 else 0
        cool_ma[R-1][c] -= 1 if cool_ma[R-1][c] >= 1 else 0

def check():
    for r, c in check_pos:
        if cool_ma[r][c] < K:
            return False
    return True



R, C, K = map(int, input().split())

cond, check_pos = [], []
matrix = []
for r in range(R):
    matrix.append(list(map(int, input().split())))
    for c, val in enumerate(matrix[-1]):
        if 1<= val <= 4:
            cond.append((r, c, val))
        elif val == 5:
            check_pos.append((r,c))
cool_ma = [[0]*C for _ in range(R)]
wall_ma = [[[False, False] for _ in range(C)] for _ in range(R)]
for _ in range( int(input())): # W
    r, c, t = map(int, input().split())
    wall_ma[r-1][c-1][t] = True


###########
# 시뮬부
###########

ans = 0
while True:
    myprint("bef wind")
    wind()
    myprint("aft wind")
    diffusion()
    myprint("aft diffusion")
    deduct()
    myprint("aft deduct")
    ans += 1
    if ans > 100: break
    if check(): break

print(ans) if ans <= 100 else print(101)