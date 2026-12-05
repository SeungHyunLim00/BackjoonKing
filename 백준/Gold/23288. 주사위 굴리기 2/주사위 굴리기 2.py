# 정육면체 한번 더 굴리기
from collections import deque

dxdy = [ (0,1),(1,0), (0,-1),(-1,0)]
inrange = lambda x, y : bool(0<=x<N and 0<=y<M)


dice = [ 6, 5, 3, 4, 2, 1]
#       밑  앞 오 왼 뒤  위
def roll(dice, d):
    d0, d1, d2, d3, d4, d5 = dice
    if d == 0:# 오른쪽
        return [d2, d1, d5, d0, d4, d3]
    elif d == 2: # 왼쪽
        return [d3, d1, d0, d5, d4, d2]
    elif d == 3:# 윗쪽
        return [d4, d0, d2, d3, d5, d1]
    elif d ==1: # 아랫쪽
        return [d1, d5, d2, d3, d0, d4]
    else:
        print("wrong d")

def bfs(x, y):
    q = deque()
    q.append((x,y))
    cri = matrix[x][y]
    visited = [[0]*M for _ in range(N)]
    visited[x][y] = 1
    score = cri
    while q:
        cur_x, cur_y = q.popleft()

        for dx, dy in dxdy:
            nx, ny = cur_x + dx, cur_y  + dy
            if inrange(nx,ny) and not visited[nx][ny] and matrix[nx][ny] == cri:
                q.append((nx,ny))
                visited[nx][ny] =  1
                score += cri
    return score


N, M, K= map(int, input().split())

matrix = []
for _ in range(N):
    matrix.append(list(map(int, input().split())))

# 각 좌표별 점수 미리 저장
score_map = [[0]*M for _ in range(N)]
for x in range(N):
    for y in range(M):
        score_map[x][y] = bfs(x,y)


cur_x, cur_y = 0,0
cur_d = 0
total_score = 0

for _ in range(K):

    dx, dy = dxdy[cur_d]
    nx, ny = cur_x + dx, cur_y + dy

    if not inrange(nx,ny):
        cur_d = (cur_d + 2)%4
        dx, dy = dxdy[cur_d]
        nx, ny = cur_x + dx, cur_y + dy
    dice = roll(dice, cur_d)

    total_score += score_map[nx][ny]

    if dice[0] > matrix[nx][ny]:
        cur_d = (cur_d + 1)%4
    elif dice[0] < matrix[nx][ny]:
        cur_d = (cur_d - 1) % 4
    cur_x, cur_y = nx,ny

print(total_score)
