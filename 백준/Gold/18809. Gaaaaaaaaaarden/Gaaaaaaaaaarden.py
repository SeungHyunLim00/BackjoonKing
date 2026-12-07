# GGGGGarden
# 구상 20분
# 아니 문제 다 안읽고 2500C10 걱정하고 있었네;;;
# 처음에 distmap 단순비교로 할려다가 그러면 꽃이후 전파를 못 막음
# 2 q bfs?
# 시복계산 최대 10C5(252) x 5C2(R,G) x bfs 50x50 ㄱㅊ
# visited 를 공유해도 되는가? - ㄴㄴ 안됨. 내꺼인지 다른 색인지

# 19:47 예제 다 맞 -> 검증 시작

from collections import deque
from itertools import combinations

DEBUG = False
def myprint(string, in_ma):
    if not DEBUG: return
    print(f"======{string}========")
    for row in in_ma:
        for val in row:
            if val == INF: print(f"INF", end= " ")
            else: print(f"{val:3d}", end= " ")
        print()

INF = int(1e9)
drdc = [(1,0), (-1,0), (0,1), (0,-1)]
N, M, G, R = map(int, input().split())
inrange= lambda r, c : bool(0<=r<N and 0<=c<M)

matrix = []
cand = []
for r in range(N):
    matrix.append(list(map(int, input().split())))
    for c, val in enumerate(matrix[-1]):
        if val == 2: cand.append((r,c))


def bfs(rq, gq):

    flower = set()
    vr = [[INF]*M for _ in range(N)]
    vg = [[INF]*M for _ in range(N)]
    for r, c in rq: vr[r][c] = 0
    for r, c in gq: vg[r][c] = 0
    myprint("initial vr", vr)
    myprint("initial vg", vg)

    days = 0
    while rq or gq: # 하나가 죽어도 하나는 계속 해야함
        # print(f"at days {days}") if DEBUG else 0

        nd = days + 1
        for _ in range(len(rq)):
            rr, rc = rq.popleft()
            if (rr, rc) in flower: continue # 꽃 생김
            for dr, dc in drdc:
                nr,nc = rr + dr, rc + dc

                if not inrange(nr,nc): continue
                if matrix[nr][nc] == 0 : continue # 호수
                if vr[nr][nc] <= nd : continue # 재방문 금지
                if vg[nr][nc] <= nd: continue # 초록색이 점령해서 못감

                rq.append((nr, nc))
                vr[nr][nc] = nd

        for _ in range(len(gq)):
            gr, gc = gq.popleft()
            # if (gr, gc) in flower: continue # 갈 수 있을리가...있나?

            for dr, dc in drdc:
                nr, nc = gr + dr, gc + dc

                if not inrange(nr, nc): continue
                if matrix[nr][nc] == 0: continue  # 호수
                if vg[nr][nc] <= nd: continue  # 재방문 금지
                if vr[nr][nc] < nd : continue # R이 점령
                elif vr[nr][nc] == nd : # 꽃이다!!
                    flower.add((nr,nc))
                    continue # 어차피 그 이후에 위 조건에서 걸러짐

                gq.append((nr, nc))
                vg[nr][nc] = nd

        myprint("vr", vr)
        myprint("vg", vg)
        print(f"flower {flower}") if DEBUG else 0
        days += 1

    return len(flower)

rq, gq = deque(), deque()
max_flower = 0
for poss in combinations(cand, R+G):
    for red_start in combinations(poss, R):
        rq.clear()
        gq.clear()
        for one in poss:
            if one in red_start:
                rq.append(one)
            else:
                gq.append(one)
        print(f"==start rq{rq} gq {gq} ====") if DEBUG else 0
        max_flower = max(max_flower, bfs(rq, gq))

print(max_flower)