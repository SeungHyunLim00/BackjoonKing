# 으어어 에이쁠
# 구상 9분
# 구현중 디버깅
    # 비트 - 될 때
    # zomb = new 까먹음
# 구현 21분

DEBUG = False
drdc = [(0,-1), (-1,0), (0,1), (1,0)]
inrange = lambda r, c : bool(0<=r<N and 0<=c<N)
def myprint(string, state):
    if not DEBUG: return
    print(f"====={string}========")
    print(f"---zom---")
    for r, row in enumerate(zomb):
        for c, val in enumerate(row):
            if r == cr and c == cc: print("A", end = " "); continue
            if sum(val): print("Z", end = " ")
            else: print("X", end = " ")
        print()
    print(f"---light---")
    for row in state:
        for i in range(N):
            if row & 1<<i : print("O", end = " ")
            else:   print("X", end = " ")
        print()

N = int(input())

ORDERS = input()

zomb = [[[0,0,0,0]for _ in range(N)] for _ in range(N)]
swit = set()
for r in range(N):
    for c, val in enumerate(input()):
        if val == "S":
            swit.add((r, c))
        elif val == "Z":
            zomb[r][c][3] += 1 # =1로 해도 되지만...

cr, cc, cd, cs = 0,0, 3, [0]*N

print(f"swit {swit}") if DEBUG else 0
myprint("initial", cs)
fail = False
for i, ord in enumerate(ORDERS):
    print(f"==== {i}th ord {ord}======") if DEBUG else 0
    if ord == "F":
        dr, dc = drdc[cd]
        nr, nc = cr + dr, cc + dc
        if inrange(nr,nc):  # 아님 제자리
            cr, cc = nr, nc
            if (cr, cc) in swit:
                for rr in range(cr - 1, cr + 2, 1):
                    for rc in range(cc - 1, cc + 2, 1):
                        if not inrange(rr, rc): continue
                        cs[rr] |= 1<<rc
    elif ord == "L":
        cd = (cd - 1)%4
    elif ord == "R":
        cd = (cd + 1)%4

    if sum(zomb[cr][cc]) : # 여기도 해야함
        if cs[cr] & 1<<cc: continue # 불 켜져있음
        else: fail = True; break
    # 좀비 이동
    new = [[[0,0,0,0]for _ in range(N)] for _ in range(N)]
    for r in range(N):
        for c in range(N):
            for d, num in enumerate(zomb[r][c]):
                if num == 0: continue
                dr, dc = drdc[d]
                nr, nc = r + dr, c + dc
                if not inrange(nr,nc): # 벽이라면
                    new[r][c][(d+2)%4] += 1# +해주는거 까먹지 말고
                else:
                    new[nr][nc][d] += 1 # 정상 이동
    zomb = new
    myprint("after move", cs)

    if sum(zomb[cr][cc]) : # 아리 칸에 좀비 있음
        if cs[cr] & 1<<cc: continue # 불 켜져있음
        else: fail = True; break


if fail: print("Aaaaaah!")
else: print("Phew...")