# 통나무 옮기기
# 쉬운 문제지만 그래도 14분 구상
# 카카오에 드론 어쩌구랑 비슷함 state당 관리, v두칸
# 시작점 판단 조심
# 19:21 시작
# 중앙점으로 잡는다
# 19:41 구현 후 단위테스트(함수 두개)
# 19:42 예제 2 다맞 으아악 검증 해야겠지
# 바로 옆 케이스
# 50 x 50 케이스 시간 통과
# 흠... 내도 ㄱㅊ지 않으까 -> 한 번 읽고 19:47 제출

from collections import deque

DEBUG = False
N = int(input())

starts, ends = [], []
matrix = []
for r in range(N):
    matrix.append(list(input().strip())) # 다 str임에 주의
    for c, val in enumerate(matrix[-1]):
        if val == "B":
            starts.append((r, c))
            matrix[r][c] = 0 # 이동을 위해 맞춤
        elif val == "E":
            ends.append((r,c))
            matrix[r][c] = 0
        else:
            matrix[r][c] = int(val) # 숫자로 맞춤

if DEBUG:
    print("start", starts)
    print("end", ends)
    for row in matrix: print(*row)

drdc = [(1,0), (-1,0), (0,1), (0,-1)]
inrange = lambda r, c : bool(0<=r<N and 0<=c<N)

def move_check(cr, cc, state): # 옮겼을 때 범위 안 벗어나는지
    if state == 0 : #가로
        for rc in range(-1, 2, 1):
            nc = cc + rc
            if not inrange(cr, nc): return False
            if matrix[cr][nc] : return False
    else: # 세로
        for rr in range(-1, 2, 1):
            nr = cr + rr
            if not inrange(nr, cc): return False
            if matrix[nr][cc] : return False
    return True

VERTICAL = [(-1, -1), (-1,0), (-1, 1), (1, -1), (1,0), (1,1)]
HORIZONTAL = [(-1, -1), (0,-1), (1, -1), (-1, 1), (0,1), (1,1)]

def rot_check(cr, cc, state): # 회전 가능한지 보는
    # state(이전 상태) 기준
    if state == 0: #가로
        for rr, rc in VERTICAL:
            nr, nc = cr + rr, cc + rc
            if not inrange(nr,nc) : return False # 이거 고민 많이함
            if matrix[nr][nc] : return False
    else:
        for rr, rc in HORIZONTAL:
            nr, nc = cr + rr, cc + rc
            if not inrange(nr, nc): return False  # 이거 고민 많이함
            if matrix[nr][nc]: return False
    return True

visited = [[[False, False] for _ in range(N)] for _ in range(N)]
# [False, False]*N 해도 되남?
sr, sc = starts[1][0], starts[1][1]  # 중앙좌표(이미 정렬)
ss = 0 if starts[0][0] == starts[1][0] else 1 # r이 같으면 ㅡ 가로(0)다
visited[sr][sc][ss] = True

er, ec = ends[1][0], ends[1][1]
es = 0 if ends[0][0] == ends[1][0] else 1 # r이 같으면 ㅡ 가로(0)다

print(f"starts at {sr, sc} with {ss}")if DEBUG else 0
print(f"end at {er, ec} with {es}") if DEBUG else 0

def solve():
    q = deque()
    q.append((sr, sc, ss, 0))
    while q:
        cr, cc, state, dist = q.popleft()
        if cr == er and cc == ec and state == es:
            return dist

        for dr, dc in drdc:
            nr, nc = cr + dr, cc + dc
            if not move_check(nr, nc, state): continue # move check(범위 내, 1)
            if visited[nr][nc][state]: continue
            q.append((nr,nc,state, dist + 1))
            visited[nr][nc][state] = True

        # 회전 check
        if not rot_check(cr, cc, state): continue
        if visited[cr][cc][state^1] : continue
        q.append((cr, cc, state^1, dist + 1))
        visited[cr][cc][state^1] = True

    return 0

print(solve())