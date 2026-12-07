# 인공지능 테트리스
#엄... frozenset까지 써야하나? -> 아놔 중복제거 어케해 -> 그냥 하자
# 14:14 시작 - 구상 7분
# 완탐이네 걍
# 아 맞네 거기 들어갈 수 있는지 체크를 안했구나
DEBUG = False
def myprint(string):
    if not DEBUG:return
    print(f"========{string}======")
    for row in matrix: print(*row)

origb = [
    [(0,0), (0,1), (1,0), (2,0)],
    [(0,0), (0,1), (1,1), (2,1)],
    [(0, 0), (1,0), (2,0), (3,0)],
    [(0, 0), (0, 1), (1, 0), (1, 1)],
    [(0, 0), (1, 0), (1, 1), (2, 1)],
    [(0, 0), (1, 0), (1, 1), (2, 0)],
    [(0, 0), (1, 0), (1, -1), (2, -1)]
]
BLOCKS = []
for oneb in origb:
    for rotnum in range(4):
        temp = []
        minr, minc = 4,4
        for r, c in oneb:
            for _ in range(rotnum):
                r, c = c, -r
            minr = min(minr, r)
            minc = min(minc, c)
            temp.append((r, c))
        temp = [(r - minr, c - minc) for r, c in temp] # 마이너스를 해야지 멍충아~~
        BLOCKS.append(temp)

# print(BLOCKS)
# print(len(BLOCKS)) # 28개...?

matrix = []
for _ in range(20):
    matrix.append(list(map(int, input().strip())))

def line(r):
    for c in range(10):
        if matrix[r][c] != 1 : return False
    return True
inrange= lambda r, c : bool(0<=r<20 and 0<=c<10)

ans = 0
for b in BLOCKS:
    for sc in range(10):
        sr = 0
        while True:
            can_down = True
            for rr, rc in b:
                nr, nc = sr + rr, sc + rc
                if not inrange(nr, nc): sr -= 1; can_down = False; break
                if matrix[nr][nc]: sr -= 1; can_down = False; break
            else:
                sr += 1
            if not can_down: break
        if sr <= 0 : continue
        minr, maxr, temp = sr, sr, 0
        for rr, rc in b:
            nr, nc = sr + rr, sc + rc
            minr = min(minr, nr)
            maxr = max(maxr, nr)
            matrix[nr][nc] += 1
        for chr in range(minr, maxr + 1):
            temp += line(chr)
        for rr, rc in b:
            nr, nc = sr + rr, sc + rc
            matrix[nr][nc] -= 1
        ans = max(ans, temp)

print(ans)



