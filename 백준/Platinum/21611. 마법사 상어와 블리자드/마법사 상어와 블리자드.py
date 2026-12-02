# 미로타워 디펜스 -> 마법사 상어와 블리자드 맞추기

# step 0. 기초공사

drdc = [(0,-1), (1,0),(0,1),(-1,0)]
inrange = lambda x, y : bool(0<=x<N and 0<=y<N)
trans = {1:3, 3:0, 2:1, 4:2}

DEBUG = False
def myprint(string):
    if not DEBUG:
        return
    print(f"========{string}==========")
    for row in matrix:
        print(*row)

# TODO 1.

def attack(d, p):
    dr,dc = drdc[d]
    for i in range(1, p+1):
        nx, ny = mid + dr*i, mid + dc*i
        if not inrange(nx,ny):
            break
        if matrix[nx][ny]: matrix[nx][ny] = 0

def pull():
    empty_p = 0
    for ith, (x,y) in enumerate(indexs):
        if matrix[x][y] > 0:
            if empty_p != ith:
                p_x, p_y = indexs[empty_p]
                matrix[x][y], matrix[p_x][p_y] = matrix[p_x][p_y] , matrix[x][y]
            empty_p += 1


def erase_4():
    prev = -1
    cnt = 1
    real_rm = []
    temp_set = set()
    for ith, (x,y) in enumerate(indexs):
        val = matrix[x][y]
        if val == prev:
            cnt +=1
            temp_set.add((x,y))
        else:
            if cnt >= 4:
                real_rm.append(temp_set.copy())
            temp_set.clear()
            temp_set.add((x, y))
            prev = val
            cnt = 1
    if not real_rm: return 0

    score = 0
    for one_set in real_rm:
        for x, y in one_set:
            score += matrix[x][y]
            ans[matrix[x][y] -1] += 1
            matrix[x][y] = 0
    return score

def pair():

    new_lst = []
    prev = -1
    cnt = 0

    for ith, (x, y) in enumerate(indexs, 1):
        val = matrix[x][y]
        if val == prev:
            cnt += 1
        else:
            if cnt:
                new_lst.extend([cnt, prev])
            prev = val
            cnt = 1

    for ith, (x, y) in enumerate(indexs):
        if ith > len(new_lst) -1:
            matrix[x][y] = 0
        else:
            matrix[x][y] = new_lst[ith ]

N, M = map(int, input().split()) # N은 항상 홀수

# 새로운 달팽이 써보자
mid = N>>1
cr, cc, cd = mid, mid, 0
indexs = []

while (cr, cc) != (0,0):

    dr, dc = drdc[cd]
    nr, nc = cr + dr, cc + dc
    if nc < mid:
        if (nr-1) == nc or (nr + nc) == N-1: cd = (cd + 1)%4
    else:
        if (nr + nc) == N-1 or nr == nc :  cd = (cd + 1)%4
    cr, cc = nr, nc
    indexs.append((cr, cc))

matrix = []
for _ in range(N):
    matrix.append(list(map(int, input().split())))

ans = [0,0,0]# 각 1, 2, 3번 구슬
for round in range(1, M+1):
    d, p = map(int, input().split())
    attack(trans[d],p)
    pull()
    while True:
        if not erase_4(): break
        pull()
    pair()
    
print(1*ans[0]+2*ans[1]+3*ans[2])
