# 로봇
# 11:00 ~ 11: 20 구상 20분

# 좌표변환 없이 x,y 그대로 -> 시각화만 포기
# 방향전환 bfs는 많이 해봤고, 까다로운 부분 -> 경계선 vs 네모 안 칠하기
# L자 칠하는 문제-
# 11:35 깨달음 아 칠하기만 하면 안되는구나 방향 못가는거 생각
# 도착 못함 != 방향전환 못함
from collections import deque
dxdy = [(-1,0), (0,1), (1,0), (0,-1)]

def chill(Ps):
    p1x, p1y = Ps[0], Ps[1]
    p2x, p2y = Ps[2], Ps[3]
    p3x, p3y = Ps[4], Ps[5]
    p4x, p4y = Ps[6], Ps[7]

    if p4x < p3x:
        if p4y < p3y :
            rot_num = -1
            mid1 = (p4x, p3y)
            mid2 = (p1x, p4y)
        else: # ㄴ 모양
            rot_num = 0
            mid1 = (p3x, p4y)
            mid2 = (p4x, p1y)
    else:
        if p4y < p3y:# ㄱ 모양
            rot_num = 2
            mid1 = (p3x, p4y)
            mid2 = (p4x, p1y)

        else: # | - 모양
            rot_num = 1
            mid1 = (p4x, p3y)
            mid2 = (p1x, p4y)

    # l자 기준 ㄱㄱ
    cx, cy = p1x, p1y
    stages = [3, 2, 1, 0, 1, 0]
    pt = 0
    while True:
        dirs = (stages[pt] + rot_num)%4

        dx, dy = dxdy[dirs]
        cx, cy = cx + dx, cy + dy
        #print(f"here dxdy {dx, dy}")

        if cx == p1x and cy == p1y and pt == 5: # 도착
            break
        elif cx == p2x and cy == p2y and pt == 0:
            pt += 1
        elif (cx == p3x and cy == p3y) and pt == 1:
            pt += 1
        elif (cx, cy) == mid1 and pt == 2:
            #print(f"arrive inter {p3x, p4y}")
            pt += 1
        elif cx == p4x and cy == p4y and pt == 3:
            #print(f"arrive 3 {p4x, p4y}")
            matrix[cx][cy][(3+rot_num)%4] = 1
            matrix[cx][cy][(rot_num)%4] = 1
            pt += 1
        elif (cx,cy) == mid2 and pt == 4:
            pt += 1
        else:
            matrix[cx][cy][(dirs - 1) % 4] = 1
sx, sy = map(int, input().split())
ex, ey = map(int, input().split())

matrix = [[[0,0,0,0]for _ in range(101)] for _ in range(101)] # 넉넉하게 만들자
# 각 dir별, 1이면 못가는 곳

IMPED = int(input())

for _ in range(IMPED):
    chill(list(map(int, input().split())))

# print(sx, sy, "to", ex, ey)
# temp = [lst[:15] for lst in matrix[:15]]
# temp = [list(lst) for lst in zip(*temp)][::-1]
# for row in temp:
#     for val in row:
#         print(f"{sum(val):2d}", end = " ")
#     print()

INF = int(1e9)
answer = INF

def bfs():
    global answer
    q = deque()
    q.append((sx,sy, -1))
    # 나가는 방향
    visited = [[[INF, INF, INF, INF]for _ in range(101)] for _ in range(101)]
    visited[sx][sy] = [0,0,0,0]

    while q:
        for _ in range(len(q)):
            cx, cy, cd = q.popleft()

            if cx == ex and cy == ey:
                continue

            for d, (dx,dy) in enumerate(dxdy):
                if matrix[cx][cy][d]:
                    continue
                nx,ny = cx + dx, cy + dy
                if not (0<=nx<101 and 0<=ny<101):
                    continue
                if d != cd and cd != -1:
                    nxt = visited[cx][cy][cd] + 1
                else:
                    nxt = visited[cx][cy][cd]
                if visited[nx][ny][d] <= nxt:
                    continue
                q.append((nx, ny, d))
                visited[nx][ny][d] = nxt

    return visited[ex][ey]

print(min(bfs()))

