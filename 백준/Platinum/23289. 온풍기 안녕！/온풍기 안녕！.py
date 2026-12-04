# 냉방시스템 -> 온풍기 안녕


from collections import deque

# TODO 0.
DEBUG = False

def myprint(string, in_ma):
    if not DEBUG:
        return

    print(f"======={string}========")
    for row in in_ma:
        for val in row:
            print(f"{val:2d}", end = " ")
        print()

dxdy = [(0,-1),(-1,0), (0,1), (1,0)]

inrange = lambda x,y : bool(0<=x<N and 0<=y<M)

# TODO 1. 함수들
def check():
    for x,y in offices:
        if cool_ma[x][y] < K:
            return False
    return True


def bfs(x,y,d):

    q = deque()
    dx, dy = dxdy[d]
    nx,ny = x +dx, y + dy
    if not inrange(nx,ny): print(f"something wrong") # 에어컨이 벽 바로 옆,앞에 주어지는 경우는 없으며
        # 격자를 벗어나는 경우는 주어지지 않으며.
    q.append((nx,ny, 5))
    visited = [[0]*M for _ in range(N)]
    visited[nx][ny] = 1

    while q:
        cur_x, cur_y, cool = q.popleft()

        cool_ma[cur_x][cur_y] += cool
        if cool == 1:
            continue

        for ith, (dx, dy) in enumerate(dxdy):
            if ith == (d+2)%4:
                continue # 바로 뒤.
            if ith == (d-1)%4: # 왼쪽
                nx,ny = cur_x + dx, cur_y + dy
                if not inrange(nx,ny):
                    continue
                if wall[nx][ny][d] or wall[nx][ny][(d+1)%4]:
                    continue
                nnx,nny = nx + dxdy[d][0], ny + dxdy[d][1]
                if not inrange(nnx,nny):
                    continue

            elif ith == (d+1)%4: # 오른쪽
                nx, ny = cur_x + dx, cur_y + dy
                if not inrange(nx, ny):
                    continue
                if wall[nx][ny][d] or wall[nx][ny][(d - 1) % 4]:
                    continue
                nnx, nny = nx + dxdy[d][0], ny + dxdy[d][1]
                if not inrange(nnx, nny):
                    continue

            else: # 직진
                if wall[cur_x][cur_y][d]:
                    continue
                nnx, nny = cur_x + dx, cur_y + dy
                if not inrange(nnx, nny):
                    continue

            if visited[nnx][nny]:
                continue
            q.append((nnx, nny, cool-1))
            visited[nnx][nny] = 1

    myprint("aft diffusion", cool_ma)



def cooling():

    for x, y, d in aircon:

        if DEBUG:
            print(f"======{x,y,d} aircon start============")
        bfs(x,y,d)

def diffusion():
    add_ma = [[0]*M for _ in range(N)]
    for x in range(N):
        for y in range(M):
            for ith, (dx, dy) in enumerate(dxdy[2:]):
                if wall[x][y][ith+2]:
                    continue
                nx,ny = x + dx, y + dy
                if not inrange(nx,ny):
                    continue

                diff = abs(cool_ma[nx][ny] - cool_ma[x][y])
                if cool_ma[nx][ny] > cool_ma[x][y]:
                    add_ma[nx][ny] -= diff//4
                    add_ma[x][y] += diff//4
                else:
                    add_ma[nx][ny] += diff // 4
                    add_ma[x][y] -= diff // 4

    for x in range(N):
        for y in range(M):
            cool_ma[x][y] += add_ma[x][y]

def deduct():
    for x in range(1, N-1):
        cool_ma[x][0] -= 1 if cool_ma[x][0] >= 1 else 0
        cool_ma[x][M-1] -= 1 if cool_ma[x][M-1] >= 1 else 0
    for y in range(M):
        cool_ma[0][y] -= 1 if cool_ma[0][y] >= 1 else 0
        cool_ma[N-1][y] -= 1 if cool_ma[N-1][y] >= 1 else 0
    myprint("after deduct", cool_ma)
N, M, K = map(int, input().split())

aircon = set()
offices = set()
cool_ma = [[0]*M for _ in range(N)]
wall = [[[0,0,0,0]for _ in range(M)] for _ in range(N)]

for x in range(N):
    for y, val in enumerate(list(map(int, input().split()))):
        if 1 <= val<5:
            # 0: 왼, 1:위, 2:오, 3: 아
            trans = {1:2, 2:0, 3:1, 4:3}
            aircon.add((x,y,trans[val]))
        elif val == 5:
            offices.add((x,y))

W = int(input())
for _ in range(W):
    x, y, s= map(int, input().split())
    # 0: 왼, 1:위, 2:오, 3: 아
    if s == 0:# 위
        if inrange(x - 1, y - 1):
            wall[x-1][y-1][1] = 1
        if inrange(x-2, y-1):
            wall[x-2][y-1][3] = 1
    else: # s == 1
        if inrange(x - 1, y -1):
            wall[x-1][y-1][2] = 1
        if inrange(x-1, y):
            wall[x-1][y][0] =1

if check():
    print(0)
else:

    for turn in range(1, 101):

        cooling()

        diffusion()

        deduct()

        if check():
            print(turn)
            break

    else:
        print("101")
