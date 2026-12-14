# 테트리스 블럭안의 합 최대화하기 2차 풀이
# NxM
# 17:18 구상 시작
# 25분 내에 못할 것 같지만
# 1차때 하려고 했던 완전 백트래킹을 시도
# 시복 200x 200 x 4x4x4 ~= 4^4 x 10^4 ~= 10^7

dxdy = [(1,0), (0,1), (-1,0), (0,-1)]
def backtrack(x, y, trial_cnt:int, prev_dir:int, same_dir:int, cur_sum):
    global max_sum
    if trial_cnt == 3:
        max_sum = max(max_sum, cur_sum)
        return

    if trial_cnt == 2 and same_dir == 1:
        dx, dy = dxdy[(prev_dir+2)%4]
        mid_x, mid_y = x + dx, y + dy
        for fk_dir in [(prev_dir-1)%4, (prev_dir+1)%4]:
            dx, dy = dxdy[fk_dir]
            nx, ny = mid_x + dx, mid_y + dy
            if not (0<=nx<N and 0<=ny<M):
                continue
            backtrack(nx, ny, trial_cnt + 1, fk_dir, same_dir, cur_sum + matrix[nx][ny])

    for new_dir, (dx, dy) in enumerate(dxdy):
        if new_dir == (prev_dir+2)%4:
            continue
        nx, ny = x+dx, y + dy
        if 0<= nx<N and 0<=ny < M:
            if new_dir == prev_dir:
                backtrack(nx, ny, trial_cnt+1, new_dir, same_dir+1, cur_sum+ matrix[nx][ny])
            else:
                backtrack(nx, ny, trial_cnt + 1, new_dir, same_dir, cur_sum + matrix[nx][ny])


N, M = map(int, input().split())
matrix = []
for _ in range(N):
    matrix.append(list(map(int, input().split())))

max_sum = -1
for x in range(N):
    for y in range(M):
        backtrack(x, y, 0, -1, 0, matrix[x][y])
print(max_sum)
