# 방화벽 설치
'''
15:40~15:45 독해
15:40~15:50 구상
BFS 하면서 제일 무서운 것 -> 메모리/시간 에러
N*M 최대 64 -> 64C3 ~= 10 x 2**12 ~= 4 * 10^4 (벽 3개 뽑는 조합)
BFS 시간복잡도는 O(V+E) 그리고 E = 4V
따라서 10^7 정도, 아슬아슬 할 거라고 생각했음. 단, 이미 있는 벽이나 불 있으니까 괜찮을거라 판단
1. 조합으로 벽 3개 뽑기
2. deque에 불 넣어놓고 bfs 진행
3. 안전영역 최대 = 불 번진 영역 최소

4. N*M - (불 번진 영역) - 벽 갯수 - 뽑은 벽 3 개 = 정답

#16:00 1차 코드 완성 -> 예제 -3 나옴?? => queue 복사할 때 copy 안해서 2차 bfs때 0 이어서 그랬음
                (반성포인트 * 맨날 하는 실수임)
# 16:01 2차 디버깅 -> bfs 진행시 wall3 3 개 뽑은거에 포함 안되는 거 빼먹음
# ~16:05 : 한 번에 제출 안하고 예제 바꾸면서 검증. 8x8이랑 불 조건 최소일 때 시간 괜찮은거 확인, 제출

# 리팩토링 : 시간 줄이려고 (i, j) in wall_3 없애고, 먼저 visited 처리
'''
import itertools as it
from collections import deque

N, M = list(map(int, input().split()))

matrix = []
empty_list = []
fire_list = deque()
orig_wall = 0
for i in range(N):
    matrix.append( list(map(int, input().split())))
    for j, val in enumerate(matrix[-1]):
        if val == 0:
            empty_list.append((i,j))
        elif val == 2:
            fire_list.append((i,j))
        else: # val == 1
            orig_wall += 1


wall_choose = list(it.combinations(empty_list, 3) )

dxdy = [(1, 0), (0, 1), (-1, 0), (0, -1)]
min_fire = int(1e8)
for wall_3 in wall_choose:
    q = fire_list.copy()
    visited = [[0]*M for _ in range(N)]
    temp_fire = len(q)
    for (i, j) in q:
        visited[i][j] = 1
    for (i, j) in wall_3:
        visited[i][j] = 1
    while q:
        cur_x, cur_y = q.popleft()

        for dx, dy in dxdy:
            nx, ny = cur_x+ dx, cur_y + dy
            if 0 <= nx < N and 0 <= ny < M and not visited[nx][ny] \
                    and matrix[nx][ny] == 0 :
                visited[nx][ny] = 1
                temp_fire += 1
                q.append((nx, ny))

    min_fire = min(min_fire, temp_fire)

print(N*M - orig_wall - min_fire -3 )
